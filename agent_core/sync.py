from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import sys
import uuid
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from typing import Sequence

from agent_core import apply
from agent_core.devin_manifest import (
    DEVIN_MANIFEST_FILENAME,
    DevinManifestError,
    load_devin_names,
)
from agent_core.manifest import MANIFEST_FILENAME
from agent_core.pi_manifest import PI_MANIFEST_FILENAME, PiManifestError, load_pi_names

from agent_core.targets import DEFAULT_HARNESS, HARNESSES, SKILL_ROOTS

STATE_VERSION = 7
STATE_DIRECTORY = ".agent-core-state"
STATE_FILENAME = "ownership.json"
SHARED_SKILL_BASE = SKILL_ROOTS["pi"]
OPENCODE_SKILL_BASE = SKILL_ROOTS["opencode"]
DEVIN_DIRECTORY = "devin"
LEGACY_SKILL_BASE = SKILL_ROOTS["codex"]
CLAUDE_SKILL_BASE = SKILL_ROOTS["claude"]
PI_BASES = {"agents": Path(".pi/agent/agents"), "prompts": Path(".pi/agent/prompts")}
LEGACY_PI_BASES = {"agents": Path(".agents/agents"), "prompts": Path(".agents/prompts")}
RETIRED_PI_RESOURCES = {"prompts": {"commit-with-subagent"}}
PYTHON_SKILL_REPLACEMENT = "run-and-manage-python"
RETIRED_PYTHON_SKILLS = ("manage-python-agent-envs", "manage-python-uv")
AGENT_BUILDER_REPLACEMENT = "agent-builder-sync"
# Exact known predecessor identities only; never scan or prune other skills.
RETIRED_AGENT_BUILDER_SKILLS = (
    "agent-builder",
    "manage-project-tasks", "maintain-project-docs", "maintain-knowledge-base",
    "improve-agent-workflows", "project-scripts", "run-and-manage-python",
    "workspace-setup", "project-tasks", "project-docs", "knowledge-base",
    "agent-lessons", "manage-python-env", *RETIRED_PYTHON_SKILLS,
)
LEGACY_GUIDANCE_DESTINATIONS = {
    "pi": Path(".pi/agent/AGENTS.md"),
    "codex": Path(".codex/AGENTS.md"),
    "opencode": Path(".config/opencode/AGENTS.md"),
    "claude": Path(".claude/CLAUDE.md"),
}
HEX_FINGERPRINT = apply.HEX_FINGERPRINT


class SyncError(RuntimeError):
    pass


@dataclass(frozen=True)
class SkillPlan:
    source: apply.SourceSkill
    target: Path
    classification: str
    installed: str | None = None
    replacement_notice: str | None = None


@dataclass(frozen=True)
class PiSource:
    category: str
    name: str
    path: Path
    fingerprint: str


@dataclass(frozen=True)
class PiPlan:
    source: PiSource
    target: Path
    classification: str
    installed: str | None = None


@dataclass(frozen=True)
class DevinSource:
    name: str
    path: Path
    fingerprint: str


@dataclass(frozen=True)
class DevinPlan:
    source: DevinSource
    target: Path
    classification: str
    installed: str | None = None


@dataclass(frozen=True)
class LegacyPlan:
    path: Path
    category: str
    name: str
    kind: str


@dataclass(frozen=True)
class SyncResult:
    harness: str
    checkout: Path
    commit: str
    manifest: Path
    state_path: Path
    shared_base: Path
    skills: list[SkillPlan]
    pi_resources: list[PiPlan]
    devin_resources: list[DevinPlan]
    legacy: list[LegacyPlan]
    removed: list[LegacyPlan] = field(default_factory=list)
    cleared: list[LegacyPlan] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def global_state_path(home: Path) -> Path:
    return home / STATE_DIRECTORY / STATE_FILENAME


def _path_text(path: Path) -> str:
    return str(path.resolve(strict=False))


def _empty_state() -> dict[str, object]:
    return {
        "version": STATE_VERSION,
        "skills": {},
        "aliases": {},
        "guidance": {},
        "pi_agents": {},
        "pi_prompts": {},
        "devin_skills": {},
        "devin_agents": {},
        "opencode_skills": {},
        "codex_skills": {},
        "claude_skills": {},
    }


def _expect_record(record: object, fields: set[str], context: str) -> dict[str, str]:
    if not isinstance(record, dict) or set(record) != fields:
        raise SyncError(f"Ownership state has an invalid {context} record")
    if any(not isinstance(value, str) for value in record.values()):
        raise SyncError(f"Ownership state has a non-string value in {context}")
    return record


def _unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise SyncError(f"Duplicate ownership JSON key: {key!r}")
        result[key] = value
    return result


def load_global_state(
    path: Path, home: Path, devin_base: Path | None = None
) -> dict[str, object]:
    if not apply._lexists(path):
        return _empty_state()
    if apply._entry_kind(path) != "file":
        raise SyncError(f"Global ownership state is not a regular file: {path}")
    try:
        payload = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique_json_object)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SyncError(f"Global ownership state is malformed: {path}: {exc}") from exc
    legacy_fields = {"version", "skills", "aliases", "guidance"}
    pi_fields = legacy_fields | {"pi_agents", "pi_prompts"}
    version_six = pi_fields | {"devin_skills", "devin_agents", "opencode_skills"}
    current_fields = version_six | {"codex_skills", "claude_skills"}
    if not isinstance(payload, dict) or type(payload.get("version")) is not int:
        raise SyncError(f"Global ownership state has an invalid shape: {path}")
    if payload.get("version") == 2 and set(payload) == legacy_fields:
        payload = {
            **payload,
            "version": STATE_VERSION,
            "pi_agents": {},
            "pi_prompts": {},
            "devin_skills": {},
            "devin_agents": {},
            "opencode_skills": {},
        }
    elif payload.get("version") in {3, 4} and set(payload) == pi_fields:
        payload = {
            **payload,
            "version": STATE_VERSION,
            "devin_skills": {},
            "devin_agents": {},
            "opencode_skills": {},
        }
    elif payload.get("version") == 5 and set(payload) == pi_fields | {"devin_skills", "devin_agents"}:
        payload = {**payload, "version": STATE_VERSION, "opencode_skills": {}}
    elif payload.get("version") == 6 and set(payload) == version_six:
        payload = {**payload, "version": STATE_VERSION}
    elif payload.get("version") == STATE_VERSION and set(payload) == current_fields:
        pass
    else:
        raise SyncError(f"Global ownership state has an unsupported version or shape: {path}")
    if set(payload) == version_six:
        payload.update({"codex_skills": {}, "claude_skills": {}})
    if not all(isinstance(payload[key], dict) for key in current_fields - {"version"}):
        raise SyncError(f"Global ownership state has invalid record collections: {path}")

    for key in current_fields - {"version", "guidance"}:
        names = payload[key]
        if any(not apply._safe_skill_name(name) for name in names):
            raise SyncError(f"Invalid ownership name in {key}")
        if len({name.casefold() for name in names}) != len(names):
            raise SyncError(f"Case-colliding ownership names in {key}")

    for name, raw in payload["skills"].items():
        if not apply._safe_skill_name(name):
            raise SyncError(f"Global ownership state has an invalid skill name: {name!r}")
        record = _expect_record(
            raw, {"destination", "source_commit", "fingerprint"}, f"skill {name!r}"
        )
        expected = {home / SHARED_SKILL_BASE / name, home / LEGACY_SKILL_BASE / name}
        if (
            Path(record["destination"])
            not in expected
            or not apply.HEX_SHA.fullmatch(record["source_commit"])
            or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
        ):
            raise SyncError(f"Global ownership state has an invalid skill record for {name!r}")

    for name, raw in payload["aliases"].items():
        if not apply._safe_skill_name(name):
            raise SyncError(f"Global ownership state has an invalid alias name: {name!r}")
        record = _expect_record(raw, {"destination", "target"}, f"alias {name!r}")
        expected_alias = home / CLAUDE_SKILL_BASE / name
        expected_target = home / LEGACY_SKILL_BASE / name
        if (
            Path(record["destination"]) != expected_alias
            or Path(record["target"]) != expected_target
        ):
            raise SyncError(f"Global ownership state has an invalid alias record for {name!r}")

    for harness, raw in payload["guidance"].items():
        if harness not in LEGACY_GUIDANCE_DESTINATIONS:
            raise SyncError(f"Global ownership state has an unknown guidance target: {harness!r}")
        record = _expect_record(
            raw, {"destination", "source_commit", "fingerprint"}, f"guidance {harness!r}"
        )
        expected = home / LEGACY_GUIDANCE_DESTINATIONS[harness]
        if (
            Path(record["destination"]) != expected
            or not apply.HEX_SHA.fullmatch(record["source_commit"])
            or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
        ):
            raise SyncError(f"Global ownership state has an invalid guidance record for {harness!r}")
    for category, base in PI_BASES.items():
        for name, raw in payload[f"pi_{category}"].items():
            if not apply._safe_skill_name(name):
                raise SyncError(f"Invalid managed Pi {category} name: {name!r}")
            record = _expect_record(
                raw, {"destination", "source_commit", "fingerprint"}, f"Pi {category} {name!r}"
            )
            expected = {
                home / base / f"{name}.md",
                home / LEGACY_PI_BASES[category] / f"{name}.md",
            }
            if (
                Path(record["destination"])
                not in expected
                or not apply.HEX_SHA.fullmatch(record["source_commit"])
                or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
            ):
                raise SyncError(f"Invalid Pi {category} ownership record for {name!r}")

    for harness in ("opencode", "codex", "claude"):
        for name, raw in payload[f"{harness}_skills"].items():
            record = _expect_record(
                raw, {"destination", "source_commit", "fingerprint"}, f"{harness} skill {name!r}"
            )
            expected = home / SKILL_ROOTS[harness] / name
            if (
                Path(record["destination"]) != expected
                or not apply.HEX_SHA.fullmatch(record["source_commit"])
                or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
            ):
                raise SyncError(f"Invalid {harness} skill ownership record for {name!r}")
    old_shared = {
        name.casefold() for name, record in payload["skills"].items()
        if Path(record["destination"]) == home / LEGACY_SKILL_BASE / name
    }
    if old_shared & {name.casefold() for name in payload["codex_skills"]}:
        raise SyncError("Ambiguous shared/Codex ownership; refusing duplicate authority")
    if {name.casefold() for name in payload["aliases"]} & {name.casefold() for name in payload["claude_skills"]}:
        raise SyncError("Ambiguous alias/Claude ownership; refusing duplicate authority")

    devin_records = [payload["devin_skills"], payload["devin_agents"]]
    if any(devin_records) and devin_base is None:
        raise SyncError("APPDATA is required to validate managed Devin ownership")
    if devin_base is not None:
        for name, raw in payload["devin_skills"].items():
            if not apply._safe_skill_name(name):
                raise SyncError(f"Invalid managed Devin skill name: {name!r}")
            record = _expect_record(
                raw, {"destination", "source_commit", "fingerprint"}, f"Devin skill {name!r}"
            )
            expected = devin_base / "skills" / name
            if (
                Path(record["destination"]) != expected
                or not apply.HEX_SHA.fullmatch(record["source_commit"])
                or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
            ):
                raise SyncError(f"Invalid Devin skill ownership record for {name!r}")
        for name, raw in payload["devin_agents"].items():
            if not apply._safe_skill_name(name):
                raise SyncError(f"Invalid managed Devin agent name: {name!r}")
            record = _expect_record(
                raw, {"destination", "source_commit", "fingerprint"}, f"Devin agent {name!r}"
            )
            expected = devin_base / "agents" / f"{name}.md"
            if (
                Path(record["destination"]) != expected
                or not apply.HEX_SHA.fullmatch(record["source_commit"])
                or not HEX_FINGERPRINT.fullmatch(record["fingerprint"])
            ):
                raise SyncError(f"Invalid Devin agent ownership record for {name!r}")
    return payload


def _ensure_real_parents(home: Path, destinations: list[Path]) -> None:
    errors: list[str] = []
    home_resolved = home.resolve(strict=False)
    if apply._lexists(home) and apply._entry_kind(home) != "directory":
        raise SyncError(f"Managed root is not a real directory: {home}")
    for destination in destinations:
        current = destination.parent
        chain: list[Path] = []
        while current != home and current != current.parent:
            chain.append(current)
            current = current.parent
        if current.resolve(strict=False) != home_resolved:
            errors.append(f"destination is outside the selected home: {destination}")
            continue
        for parent in reversed(chain):
            if not apply._lexists(parent):
                continue
            try:
                kind = apply._entry_kind(parent)
            except apply.ApplyError as exc:
                errors.append(str(exc))
                continue
            if kind != "directory":
                errors.append(f"managed destination parent is not a real directory: {parent} ({kind})")
    if errors:
        raise SyncError("Preflight refused global changes:\n- " + "\n- ".join(errors))


def _is_legacy_record(record: dict[str, str] | None, path: Path) -> bool:
    return record is not None and Path(record["destination"]) == path


def _alias_matches(alias: Path, old_skill: Path) -> bool:
    try:
        metadata = alias.stat(follow_symlinks=False)
        is_link = stat.S_ISLNK(metadata.st_mode) or apply._is_reparse(metadata)
        return is_link and alias.is_dir() and old_skill.is_dir() and os.path.samefile(alias, old_skill)
    except OSError:
        return False


def _build_skill_plans(
    home: Path, sources: list[apply.SourceSkill], state: dict[str, object]
) -> tuple[list[SkillPlan], list[LegacyPlan]]:
    records = state["skills"]
    aliases = state["aliases"]
    assert isinstance(records, dict) and isinstance(aliases, dict)
    plans: list[SkillPlan] = []
    retired: list[LegacyPlan] = []
    errors: list[str] = []

    for source in sources:
        target = home / SHARED_SKILL_BASE / source.name
        old_target = home / LEGACY_SKILL_BASE / source.name
        record = records.get(source.name)
        legacy = _is_legacy_record(record, old_target)
        installed = None
        _ensure_real_parents(home, [target] + ([old_target] if legacy else []))

        if legacy and apply._lexists(old_target):
            try:
                installed = apply.fingerprint_directory(old_target)
            except apply.ApplyError as exc:
                errors.append(f"Legacy skill {old_target} is unsafe: {exc}")
                continue
            if installed != record["fingerprint"]:
                errors.append(f"Legacy skill {old_target} was locally modified; refusing migration")
                continue
            retired.append(LegacyPlan(old_target, "skills", source.name, "directory"))
        installed = None

        if legacy and source.name in aliases:
            alias = home / CLAUDE_SKILL_BASE / source.name
            _ensure_real_parents(home, [alias])
            if apply._lexists(alias) and not _alias_matches(alias, old_target):
                errors.append(f"Legacy Claude alias {alias} differs or cannot be verified; resolve manually")
                continue
            # Include missing historical aliases so their ownership is cleared.
            retired.append(LegacyPlan(alias, "aliases", source.name, "link"))

        if not apply._lexists(target):
            classification = "migrated" if legacy else ("added" if record is None else "recreated")
        else:
            try:
                installed = apply.fingerprint_directory(target)
            except apply.ApplyError as exc:
                errors.append(f"Pi skill {target} is not a regular directory: {exc}")
                continue
            if installed == source.fingerprint:
                classification = "unchanged" if record is not None and not legacy else "adopted"
            else:
                # The declared canonical resource is authoritative, even if
                # the installed directory was manually created or edited.
                classification = "updated" if record is not None and not legacy else "replaced"
        notice = _replacement_notice(classification, installed, record)
        plans.append(SkillPlan(source, target, classification, installed, notice))

    if errors:
        raise SyncError("Preflight refused skill changes:\n- " + "\n- ".join(errors))
    return plans, retired


def _file_fingerprint(path: Path) -> str:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError as exc:
        raise SyncError(f"Cannot read managed resource {path}: {exc}") from exc


def _resolve_devin_base(app_data: Path | None = None) -> Path:
    if app_data is None:
        raw = os.environ.get("APPDATA", "").strip()
        if not raw:
            raise SyncError("APPDATA is required for --harness devin")
        app_data = Path(raw)
    return app_data.resolve(strict=False) / DEVIN_DIRECTORY


def _ambient_devin_base() -> Path | None:
    raw = os.environ.get("APPDATA", "").strip()
    return _resolve_devin_base(Path(raw)) if raw else None


def _load_devin_sources(checkout: Path) -> list[DevinSource]:
    manifest = checkout / DEVIN_MANIFEST_FILENAME
    if not apply._lexists(manifest):
        raise SyncError(f"Required Devin manifest is missing: {manifest}")
    if apply._entry_kind(manifest) != "file":
        raise SyncError(f"Devin manifest is not a regular file: {manifest}")
    try:
        names = load_devin_names(manifest)
    except DevinManifestError as exc:
        raise SyncError(str(exc)) from exc

    if len(set(name.casefold() for name in names)) != len(names):
        raise SyncError(f"Duplicate Devin agent names in {DEVIN_MANIFEST_FILENAME}")
    for name in names:
        if not apply._safe_skill_name(name):
            raise SyncError(f"Unsafe Devin agent name: {name!r}")

    paths = [manifest] + [checkout / "devin" / "agents" / f"{name}.md" for name in names]
    for path in paths:
        if not apply._lexists(path) or apply._entry_kind(path) != "file":
            raise SyncError(f"Configured Devin source is not a regular file: {path}")
        relative = path.relative_to(checkout).as_posix()
        if relative not in apply._tracked_paths(checkout, relative):
            raise SyncError(f"Configured Devin source is not Git-tracked: {relative}")
        diff = apply._run_git(checkout, "diff", "--quiet", "HEAD", "--", relative)
        if diff.returncode != 0:
            raise SyncError(f"Configured Devin source must match the canonical commit: {relative}")

    return [
        DevinSource(
            name,
            checkout / "devin" / "agents" / f"{name}.md",
            _file_fingerprint(checkout / "devin" / "agents" / f"{name}.md"),
        )
        for name in names
    ]


def _load_pi_sources(checkout: Path) -> list[PiSource]:
    manifest = checkout / PI_MANIFEST_FILENAME
    if not apply._lexists(manifest):
        raise SyncError(f"Required Pi manifest is missing: {manifest}")
    if apply._entry_kind(manifest) != "file":
        raise SyncError(f"Pi manifest is not a regular file: {manifest}")
    try:
        configured = load_pi_names(manifest)
    except PiManifestError as exc:
        raise SyncError(str(exc)) from exc

    for category, names in configured.items():
        if len(set(name.casefold() for name in names)) != len(names):
            raise SyncError(f"Duplicate Pi {category} names in {PI_MANIFEST_FILENAME}")
        for name in names:
            if not apply._safe_skill_name(name):
                raise SyncError(f"Unsafe Pi {category} name: {name!r}")
    for path in [manifest] + [
        checkout / "pi" / category / f"{name}.md"
        for category, names in configured.items()
        for name in names
    ]:
        if not apply._lexists(path) or apply._entry_kind(path) != "file":
            raise SyncError(f"Configured Pi source is not a regular file: {path}")
        relative = path.relative_to(checkout).as_posix()
        if relative not in apply._tracked_paths(checkout, relative):
            raise SyncError(f"Configured Pi source is not Git-tracked: {relative}")
        diff = apply._run_git(checkout, "diff", "--quiet", "HEAD", "--", relative)
        if diff.returncode != 0:
            raise SyncError(f"Configured Pi source must match the canonical commit: {relative}")

    sources: list[PiSource] = []
    for category, names in configured.items():
        for name in names:
            path = checkout / "pi" / category / f"{name}.md"
            sources.append(PiSource(category, name, path, _file_fingerprint(path)))
    return sources


def _build_pi_plans(
    home: Path, sources: list[PiSource], state: dict[str, object]
) -> tuple[list[PiPlan], list[LegacyPlan]]:
    errors: list[str] = []
    plans: list[PiPlan] = []
    retired: list[LegacyPlan] = []

    for source in sources:
        target = home / PI_BASES[source.category] / f"{source.name}.md"
        old_target = home / LEGACY_PI_BASES[source.category] / f"{source.name}.md"
        records = state[f"pi_{source.category}"]
        assert isinstance(records, dict)
        record = records.get(source.name)
        legacy = _is_legacy_record(record, old_target)
        installed = None
        _ensure_real_parents(home, [target] + ([old_target] if legacy else []))

        if legacy and apply._lexists(old_target):
            if apply._entry_kind(old_target) != "file":
                errors.append(f"Legacy Pi resource {old_target} is not a regular file")
                continue
            if _file_fingerprint(old_target) != record["fingerprint"]:
                errors.append(f"Legacy Pi resource {old_target} was locally modified; refusing migration")
                continue
            retired.append(LegacyPlan(old_target, source.category, source.name, "file"))

        if not apply._lexists(target):
            classification = "migrated" if legacy else ("added" if record is None else "recreated")
        else:
            try:
                kind = apply._entry_kind(target)
                installed = _file_fingerprint(target) if kind == "file" else None
            except (apply.ApplyError, SyncError) as exc:
                errors.append(str(exc))
                continue
            if installed is None:
                errors.append(f"{target} is not a regular file")
                continue
            if installed == source.fingerprint:
                classification = "unchanged" if record is not None and not legacy else "adopted"
            else:
                classification = "updated" if record is not None and not legacy else "replaced"
        plans.append(PiPlan(source, target, classification, installed))

    if errors:
        raise SyncError("Preflight refused Pi changes:\n- " + "\n- ".join(errors))
    return plans, retired


def _build_retired_pi_plans(
    home: Path, selected: list[PiSource], state: dict[str, object]
) -> list[LegacyPlan]:
    selected_keys = {(source.category, source.name) for source in selected}
    plans: list[LegacyPlan] = []
    errors: list[str] = []

    for category, names in RETIRED_PI_RESOURCES.items():
        records = state[f"pi_{category}"]
        assert isinstance(records, dict)
        for name in names:
            if (category, name) in selected_keys:
                continue
            record = records.get(name)
            if record is None:
                continue
            target = Path(record["destination"])
            _ensure_real_parents(home, [target])
            if apply._lexists(target):
                if apply._entry_kind(target) != "file":
                    errors.append(f"Retired Pi resource {target} is not a regular file")
                    continue
                if _file_fingerprint(target) != record["fingerprint"]:
                    errors.append(f"Retired Pi resource {target} was locally modified; refusing removal")
                    continue
            plans.append(LegacyPlan(target, f"pi_{category}", name, "file"))

    if errors:
        raise SyncError("Preflight refused retired Pi resource changes:\n- " + "\n- ".join(errors))
    return plans


def _build_retired_workflow_plans(
    home: Path,
    sources: list[apply.SourceSkill],
    state: dict[str, object],
    devin_base: Path | None = None,
    *,
    harness: str | None = None,
) -> list[LegacyPlan]:
    """Named migration only; never general pruning of removed manifest entries."""
    selected = {source.name for source in sources}
    if AGENT_BUILDER_REPLACEMENT in selected:
        replacement = AGENT_BUILDER_REPLACEMENT
        predecessors = RETIRED_AGENT_BUILDER_SKILLS
        label = "Agent Builder"
    elif PYTHON_SKILL_REPLACEMENT in selected:
        replacement = PYTHON_SKILL_REPLACEMENT
        predecessors = RETIRED_PYTHON_SKILLS
        label = "Python"
    else:
        return []
    if harness is None:
        harness = "devin" if devin_base is not None else "pi"
    if harness == "pi":
        record_key = "skills"
        candidate_bases = (home / SHARED_SKILL_BASE, home / LEGACY_SKILL_BASE)
        parent_root = home
    elif harness == "devin" and devin_base is not None:
        record_key = "devin_skills"
        candidate_bases = (devin_base / "skills",)
        parent_root = devin_base
    elif harness == "opencode":
        record_key = "opencode_skills"
        candidate_bases = (home / OPENCODE_SKILL_BASE,)
        parent_root = home
    else:
        raise SyncError(f"Unsupported harness for {label} skill retirement: {harness}")
    records = state[record_key]
    plans: list[LegacyPlan] = []
    errors: list[str] = []
    for name in predecessors:
        if name in selected:
            raise SyncError(f"Conflicting {label} skills selected: {replacement}, {name}")
        candidates = [base / name for base in candidate_bases]
        record = records.get(name)
        _ensure_real_parents(parent_root, [target for target in candidates if target.parent != home / LEGACY_SKILL_BASE or _is_legacy_record(record, target)])
        for target in candidates:
            owned = _is_legacy_record(record, target)
            if harness == "pi" and target.parent == home / LEGACY_SKILL_BASE and not owned:
                continue  # shared root now belongs to Codex unless explicitly historical
            if apply._lexists(target):
                if not owned:
                    errors.append(f"Obsolete {label} skill is unowned; preserve and resolve manually: {target}")
                    continue
                try:
                    fingerprint = apply.fingerprint_directory(target)
                except apply.ApplyError as exc:
                    errors.append(f"Unsafe obsolete {label} skill {target}: {exc}")
                    continue
                if fingerprint != record["fingerprint"]:
                    errors.append(f"Obsolete {label} skill was locally modified; refusing removal: {target}")
                    continue
            if owned:
                category = "retired_skills" if harness == "pi" else record_key
                plans.append(LegacyPlan(target, category, name, "directory"))
        if harness == "pi" and name in state["aliases"] and _is_legacy_record(record, home / LEGACY_SKILL_BASE / name):
            alias = home / CLAUDE_SKILL_BASE / name
            _ensure_real_parents(home, [alias])
            registered = True
            if registered and apply._lexists(alias) and not _alias_matches(alias, home / LEGACY_SKILL_BASE / name):
                errors.append(f"Obsolete {label} alias is unowned or changed; preserve and resolve manually: {alias}")
            elif registered:
                plans.append(LegacyPlan(alias, "aliases", name, "link"))
    if errors:
        raise SyncError(f"Preflight refused {label} skill retirement:\n- " + "\n- ".join(errors))
    return plans


def _replacement_notice(classification: str, installed: str | None, record: dict[str, str] | None) -> str | None:
    if classification == "replaced":
        return "unmanaged selected copy overwritten"
    if classification == "updated" and record and installed != record["fingerprint"]:
        return "locally modified selected copy overwritten"
    return None


def _build_native_skill_plans(
    skill_base: Path,
    sources: list[apply.SourceSkill],
    state: dict[str, object],
    records_key: str,
    harness_name: str,
    home: Path,
) -> list[SkillPlan]:
    records = state[records_key]
    plans: list[SkillPlan] = []
    errors: list[str] = []
    for source in sources:
        target = skill_base / source.name
        record = records.get(source.name)
        installed = None
        notice = None
        if records_key == "claude_skills" and source.name in state["aliases"] and apply._lexists(target):
            old = home / LEGACY_SKILL_BASE / source.name
            if not _alias_matches(target, old):
                errors.append(f"Registered Claude alias differs or cannot be verified: {target}")
                continue
            classification = "replaced"
            installed = "verified-alias"
            notice = "verified historical Claude alias replaced with native copy"
        elif not apply._lexists(target):
            classification = "added" if record is None else "recreated"
        else:
            try:
                installed = apply.fingerprint_directory(target)
            except apply.ApplyError as exc:
                errors.append(f"{harness_name} skill {target} is not a regular directory: {exc}")
                continue
            if installed == source.fingerprint:
                classification = "unchanged" if record is not None else "adopted"
            else:
                classification = "updated" if record is not None else "replaced"
        notice = notice or _replacement_notice(classification, installed, record)
        plans.append(SkillPlan(source, target, classification, installed, notice))
    if errors:
        raise SyncError(f"Preflight refused {harness_name} skill changes:\n- " + "\n- ".join(errors))
    return plans


def _build_devin_agent_plans(
    devin_base: Path, sources: list[DevinSource], state: dict[str, object]
) -> list[DevinPlan]:
    records = state["devin_agents"]
    assert isinstance(records, dict)
    plans: list[DevinPlan] = []
    errors: list[str] = []

    for source in sources:
        target = devin_base / "agents" / f"{source.name}.md"
        record = records.get(source.name)
        installed = None
        _ensure_real_parents(devin_base, [target])
        if not apply._lexists(target):
            classification = "added" if record is None else "recreated"
        else:
            try:
                kind = apply._entry_kind(target)
                installed = _file_fingerprint(target) if kind == "file" else None
            except (apply.ApplyError, SyncError) as exc:
                errors.append(str(exc))
                continue
            if installed is None:
                errors.append(f"{target} is not a regular file")
                continue
            if installed == source.fingerprint:
                classification = "unchanged" if record is not None else "adopted"
            else:
                classification = "updated" if record is not None else "replaced"
        plans.append(DevinPlan(source, target, classification, installed))

    if errors:
        raise SyncError("Preflight refused Devin agent changes:\n- " + "\n- ".join(errors))
    return plans


def _remove_path(path: Path) -> None:
    metadata = path.stat(follow_symlinks=False)
    if stat.S_ISLNK(metadata.st_mode):
        path.unlink()
    elif apply._is_reparse(metadata):
        if path.is_dir():
            os.rmdir(path)
        else:
            path.unlink()
    elif stat.S_ISDIR(metadata.st_mode):
        shutil.rmtree(path)
    else:
        path.unlink()


def _render_state(state: dict[str, object]) -> str:
    ordered = {
        "version": STATE_VERSION,
        "skills": dict(sorted(state["skills"].items())),
        "aliases": dict(sorted(state["aliases"].items())),
        "guidance": dict(sorted(state["guidance"].items())),
        "pi_agents": dict(sorted(state["pi_agents"].items())),
        "pi_prompts": dict(sorted(state["pi_prompts"].items())),
        "devin_skills": dict(sorted(state["devin_skills"].items())),
        "devin_agents": dict(sorted(state["devin_agents"].items())),
        "opencode_skills": dict(sorted(state["opencode_skills"].items())),
        "codex_skills": dict(sorted(state["codex_skills"].items())),
        "claude_skills": dict(sorted(state["claude_skills"].items())),
    }
    return json.dumps(ordered, indent=2) + "\n"


@contextmanager
def _sync_lock(home: Path):
    state_dir = global_state_path(home).parent
    _ensure_real_parents(home, [state_dir / STATE_FILENAME])
    state_dir.mkdir(parents=True, exist_ok=True)
    lock = state_dir / "sync.lock"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise SyncError(
            f"Another sync is active or was interrupted: {lock}. "
            "If no sync is running, inspect any transaction recovery data before removing the stale lock."
        ) from exc
    try:
        for transaction in sorted(state_dir.glob("transaction-*")):
            # A completed cleanup can leave only the empty directory behind.
            # Under the sync lock, remove only real, empty transaction roots.
            # Never recurse or discard a journal, backup, link or other evidence.
            if (re.fullmatch(r"transaction-[0-9a-f]{32}", transaction.name)
                    and apply._entry_kind(transaction) == "directory"):
                try:
                    transaction.rmdir()
                except OSError:
                    pass  # Non-empty or inaccessible: retain the recovery gate.
                else:
                    print(f"agent-core: removed empty transaction directory: {transaction}")
                    continue
            raise SyncError(f"Unresolved sync transaction; inspect recovery.json and backups: {transaction}")
        yield
    finally:
        try:
            lock.rmdir()
        except OSError as exc:
            print(f"agent-core: warning: could not release sync lock {lock}: {exc}", file=sys.stderr)


def _check_head(checkout: Path, commit: str) -> None:
    current = apply._git_output(checkout, "rev-parse", "HEAD", context="Check sync source commit")
    if current != commit:
        raise SyncError("Canonical HEAD changed during sync; rerun with a stable checkout")


def _general_retirements(
    home: Path, root: Path, parent: Path, key: str, state: dict[str, object],
    sources: list[apply.SourceSkill], legacy: list[LegacyPlan],
) -> tuple[list[LegacyPlan], list[str]]:
    selected = {source.name.casefold() for source in sources}
    excluded = {plan.path for plan in legacy}
    plans: list[LegacyPlan] = []
    warnings: list[str] = []
    for name, record in sorted(state[key].items()):
        path = root / name
        if name.casefold() in selected or path in excluded or not _is_legacy_record(record, path):
            continue
        try:
            _ensure_real_parents(parent, [path])
            # A historical shared directory may still back a registered Claude
            # link. Do not silently orphan the other harness.
            if key == "codex_skills" and any(alias.casefold() == name.casefold() for alias in state["aliases"]) and apply._lexists(path):
                warnings.append(f"Preserved retired skill backing a historical Claude alias: {path}")
                continue
            if apply._lexists(path) and apply.fingerprint_directory(path) != record["fingerprint"]:
                warnings.append(f"Preserved locally modified retired skill: {path}")
                continue
        except (SyncError, apply.ApplyError, OSError) as exc:
            warnings.append(f"Preserved unsafe retired skill: {path} ({exc})")
            continue
        plans.append(LegacyPlan(path, "retired_skills" if key == "skills" else key, name, "directory"))
    return plans, warnings


def _removal_record(state: dict[str, object], plan: LegacyPlan) -> dict[str, str]:
    key = {"retired_skills": "skills", "agents": "pi_agents", "prompts": "pi_prompts"}.get(plan.category, plan.category)
    record = state[key].get(plan.name)
    if not _is_legacy_record(record, plan.path):
        raise SyncError(f"Retirement no longer has exact ownership: {plan.path}")
    return record


def _check_removal(home: Path, parent: Path, state: dict[str, object], plan: LegacyPlan, present: bool) -> None:
    _ensure_real_parents(parent, [plan.path])
    record = _removal_record(state, plan)
    if apply._lexists(plan.path) != present:
        raise SyncError(f"Retirement destination changed during sync: {plan.path}")
    if not present:
        return
    if plan.kind == "link":
        if not _alias_matches(plan.path, home / LEGACY_SKILL_BASE / plan.name):
            raise SyncError(f"Historical alias changed during sync: {plan.path}")
    else:
        fingerprint = apply.fingerprint_directory(plan.path) if plan.kind == "directory" else (
            _file_fingerprint(plan.path) if apply._entry_kind(plan.path) == "file" else None
        )
        if fingerprint != record["fingerprint"]:
            raise SyncError(f"Retirement destination locally modified during sync: {plan.path}")


def _check_install(home: Path, parent: Path, plan: SkillPlan | PiPlan | DevinPlan) -> None:
    _ensure_real_parents(parent, [plan.target])
    if not apply._lexists(plan.target):
        actual = None
    elif isinstance(plan, SkillPlan):
        if plan.installed == "verified-alias":
            actual = "verified-alias" if _alias_matches(plan.target, home / LEGACY_SKILL_BASE / plan.source.name) else "changed"
        else:
            actual = apply.fingerprint_directory(plan.target)
    else:
        actual = _file_fingerprint(plan.target) if apply._entry_kind(plan.target) == "file" else "unsafe"
    if actual != plan.installed:
        raise SyncError(f"Selected destination changed during sync: {plan.target}")


def _record(plan: SkillPlan | PiPlan | DevinPlan, commit: str) -> dict[str, str]:
    return {"destination": str(plan.target), "source_commit": commit, "fingerprint": plan.source.fingerprint}


def _sync_selected(checkout: Path, home: Path, harness: str, app_data: Path | None) -> SyncResult:
    devin_base = _resolve_devin_base(app_data) if harness == "devin" else (
        _resolve_devin_base(app_data) if app_data is not None else _ambient_devin_base()
    )
    parent = devin_base if harness == "devin" else home
    root = devin_base / "skills" if harness == "devin" else home / SKILL_ROOTS[harness]
    key = "skills" if harness == "pi" else f"{harness}_skills"
    sources, commit = apply.load_sources(checkout)
    for source in sources:
        if len(source.name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", source.name):
            raise SyncError(f"Shared skill name is not portable across supported harnesses: {source.name}")
    pi_sources = _load_pi_sources(checkout) if harness == "pi" else []
    agent_sources = _load_devin_sources(checkout) if harness == "devin" else []
    ownership_path = global_state_path(home)
    state_before = ownership_path.read_bytes() if apply._lexists(ownership_path) and apply._entry_kind(ownership_path) == "file" else None
    original = load_global_state(ownership_path, home, devin_base)
    state = json.loads(json.dumps(original))
    warnings: list[str] = []
    if harness == "codex":
        # An explicit Codex invocation claims the old shared root. Move the
        # existing exact ownership record, not the directory. A later Pi sync
        # then cannot retire it as an old Pi predecessor.
        for name, record in list(state["skills"].items()):
            if _is_legacy_record(record, root / name):
                state["codex_skills"][name] = state["skills"].pop(name)
                warnings.append(f"Transferred historical shared ownership to Codex: {root / name}")
    selected = {source.name.casefold(): source.name for source in sources}
    for name in state[key]:
        if name.casefold() in selected and selected[name.casefold()] != name:
            raise SyncError(f"Selected skill differs in case from existing ownership: {name}")
    if harness == "claude":
        for name in state["aliases"]:
            if name.casefold() in selected and selected[name.casefold()] != name:
                raise SyncError(f"Selected skill differs in case from registered alias: {name}")

    def build():
        _ensure_real_parents(parent, [root / source.name for source in sources] + [root / ".check"])
        legacy: list[LegacyPlan] = []
        pi_plans: list[PiPlan] = []
        agent_plans: list[DevinPlan] = []
        if harness == "pi":
            skills, old = _build_skill_plans(home, sources, state)
            pi_plans, old_pi = _build_pi_plans(home, pi_sources, state)
            legacy = old + old_pi + _build_retired_pi_plans(home, pi_sources, state)
        else:
            skills = _build_native_skill_plans(root, sources, state, key, harness, home)
            if harness == "devin":
                agent_plans = _build_devin_agent_plans(devin_base, agent_sources, state)
        # Existing named migration safety continues for the three existing
        # harnesses. New native targets use exact ownership reconciliation.
        if harness in {"pi", "devin", "opencode"}:
            legacy += _build_retired_workflow_plans(home, sources, state, devin_base, harness=harness)
        general, preserved = _general_retirements(home, root, parent, key, state, sources, legacy)
        all_removals = sorted(legacy + general, key=lambda p: p.kind != "link")
        if len({plan.path for plan in all_removals}) != len(all_removals):
            raise SyncError("Overlapping retirement plans")
        _ensure_real_parents(parent, [p.path for p in all_removals])
        presence = {p.path: apply._lexists(p.path) for p in all_removals}
        return skills, pi_plans, agent_plans, legacy, general, preserved, all_removals, presence

    plan = build()
    skill_plans, pi_plans, agent_plans, legacy, general, preserved, removals, present = plan
    warnings.extend(preserved)
    if harness == "claude":
        for name in state["aliases"]:
            if name not in {source.name for source in sources}:
                warnings.append(f"Preserved unselected historical Claude alias: {home / CLAUDE_SKILL_BASE / name}")
    prospective = json.loads(json.dumps(state))
    for item in skill_plans:
        prospective[key][item.source.name] = _record(item, commit)
        if harness == "claude":
            prospective["aliases"].pop(item.source.name, None)
    for item in pi_plans:
        prospective[f"pi_{item.source.category}"][item.source.name] = _record(item, commit)
    for item in agent_plans:
        prospective["devin_agents"][item.source.name] = _record(item, commit)
    for item in removals:
        if item.category == "skills":  # selected historical Pi copy; record now points to native
            continue
        collection = "skills" if item.category == "retired_skills" else item.category
        if collection in prospective:
            prospective[collection].pop(item.name, None)
    if harness != "devin":
        prospective["guidance"] = {}

    # One transaction for all harnesses, including named migrations and native
    # agents/prompts. Never stage unchanged/adopted content.
    transaction = ownership_path.parent / f"transaction-{uuid.uuid4().hex}"
    stage = transaction / "stage"
    backup = transaction / "backup"
    installs = []
    for item in [*skill_plans, *pi_plans, *agent_plans]:
        if item.classification not in {"unchanged", "adopted"}:
            relative = Path("skills") / item.source.name if isinstance(item, SkillPlan) else (
                Path("pi") / item.source.category / f"{item.source.name}.md" if isinstance(item, PiPlan)
                else Path("agents") / f"{item.source.name}.md"
            )
            installs.append((item, relative))
    removal_backups = [
        (item, Path("retired") / str(index) / item.path.name)
        for index, item in enumerate(removals) if present[item.path]
    ]
    desired = _render_state(prospective)
    def current_bytes():
        if not apply._lexists(ownership_path):
            return None
        if apply._entry_kind(ownership_path) != "file":
            raise SyncError(f"Ownership state changed to an unsafe type: {ownership_path}")
        return ownership_path.read_bytes()

    if not installs and not removals and state_before == desired.encode("utf-8"):
        # Preflight already fingerprinted selected content. With no mutation,
        # there is no need to stage, traverse again or rewrite ownership.
        _check_head(checkout, commit)
        if current_bytes() != state_before:
            raise SyncError(f"Global ownership state changed after preflight: {ownership_path}")
        return SyncResult(harness, checkout, commit, checkout / MANIFEST_FILENAME, ownership_path,
                          root, skill_plans, pi_plans, agent_plans, legacy, warnings=warnings)

    completed: list[tuple[Path, Path | None, str | None, bool]] = []
    keep_recovery = False
    state_write_attempted = False
    try:
        if installs or removal_backups or state_before != desired.encode("utf-8"):
            stage.mkdir(parents=True)
            backup.mkdir()
            if state_before is not None:
                (transaction / "ownership-before.json").write_bytes(state_before)
            journal = {
                "harness": harness,
                "source_commit": commit,
                "ownership": str(ownership_path),
                "installs": [{"target": str(item.target), "backup": str(backup / relative),
                              "stage": str(stage / relative), "existed": item.installed is not None}
                             for item, relative in installs],
                "removals": [{"target": str(item.path), "backup": str(backup / relative)}
                             for item, relative in removal_backups],
            }
            (transaction / "recovery.json").write_text(json.dumps(journal, indent=2), encoding="utf-8")
            for item, relative in installs:
                staged = stage / relative
                staged.parent.mkdir(parents=True, exist_ok=True)
                if isinstance(item, SkillPlan):
                    shutil.copytree(item.source.path, staged, symlinks=True)
                    fingerprint = apply.fingerprint_directory(staged)
                else:
                    shutil.copy2(item.source.path, staged)
                    fingerprint = _file_fingerprint(staged)
                if fingerprint != item.source.fingerprint:
                    raise SyncError(f"Staged resource fingerprint mismatch: {item.source.name}")

        _check_head(checkout, commit)
        if current_bytes() != state_before or load_global_state(ownership_path, home, devin_base) != original:
            raise SyncError(f"Global ownership state changed after preflight: {ownership_path}")
        if build() != plan:
            raise SyncError("Skill/resource targets changed during preflight")
        for item, relative in installs:
            _check_install(home, parent, item)
            item.target.parent.mkdir(parents=True, exist_ok=True)
            saved = None
            if item.installed is not None:
                saved = backup / relative
                saved.parent.mkdir(parents=True, exist_ok=True)
                os.replace(item.target, saved)
            completed.append((item.target, saved, item.source.fingerprint, isinstance(item, SkillPlan)))
            os.replace(stage / relative, item.target)
        for item, relative in removal_backups:
            _check_removal(home, parent, state, item, True)
            saved = backup / relative
            saved.parent.mkdir(parents=True, exist_ok=True)
            os.replace(item.path, saved)
            completed.append((item.path, saved, None, item.kind == "directory"))
        for item in removals:
            _ensure_real_parents(parent, [item.path])
            if apply._lexists(item.path):
                raise SyncError(f"Retirement destination reappeared during sync: {item.path}")
        for item in [*skill_plans, *pi_plans, *agent_plans]:
            _ensure_real_parents(parent, [item.target])
            fingerprint = apply.fingerprint_directory(item.target) if isinstance(item, SkillPlan) else (
                _file_fingerprint(item.target) if apply._entry_kind(item.target) == "file" else None
            )
            if fingerprint != item.source.fingerprint:
                raise SyncError(f"Published resource fingerprint mismatch: {item.target}")
        _check_head(checkout, commit)
        if current_bytes() != state_before:
            raise SyncError(f"Global ownership state changed during publication: {ownership_path}")
        if state_before != desired.encode("utf-8"):
            state_write_attempted = True
            apply._atomic_write(ownership_path, desired)
    except BaseException as exc:
        # KeyboardInterrupt also needs rollback. If rollback is itself
        # interrupted, retain all recovery data for explicit reconciliation.
        keep_recovery = True
        rollback_errors = []
        for target, saved, installed_fingerprint, directory in reversed(completed):
            try:
                _ensure_real_parents(parent, [target])
                if saved is not None and not apply._lexists(saved):
                    raise SyncError(f"Transaction backup is missing: {saved}")
                if apply._lexists(target):
                    # Do not delete an independently changed destination.
                    if installed_fingerprint is None:
                        raise SyncError(f"Retired destination reappeared: {target}")
                    actual = apply.fingerprint_directory(target) if directory else (
                        _file_fingerprint(target) if apply._entry_kind(target) == "file" else None
                    )
                    if actual != installed_fingerprint:
                        raise SyncError(f"Published destination changed before rollback: {target}")
                    _remove_path(target)
                if saved is not None:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    os.replace(saved, target)
            except Exception as rollback_exc:
                rollback_errors.append(f"{target}: {rollback_exc}")
        if state_write_attempted:
            try:
                actual_state = current_bytes()
                if actual_state != state_before:
                    if actual_state != desired.encode("utf-8"):
                        raise SyncError("Ownership was independently modified; refusing overwrite")
                    if state_before is None:
                        ownership_path.unlink()
                    else:
                        os.replace(transaction / "ownership-before.json", ownership_path)
            except Exception as rollback_exc:
                rollback_errors.append(f"{ownership_path}: {rollback_exc}")
        # A process interruption can happen after a rename succeeds but
        # before its completion is appended in memory. Never erase an
        # original that is still in a journaled backup location.
        for item, relative in [*installs, *removal_backups]:
            if apply._lexists(backup / relative):
                rollback_errors.append(f"Original remains in recovery backup: {backup / relative}")
        if rollback_errors:
            keep_recovery = True
            raise SyncError(f"Sync failed ({exc}); rollback incomplete. Recovery retained at {transaction}:\n- " + "\n- ".join(rollback_errors)) from exc
        keep_recovery = False
        if not isinstance(exc, Exception):
            raise
        if isinstance(exc, (SyncError, apply.ApplyError)):
            raise SyncError(str(exc)) from exc
        raise SyncError(f"Sync failed before completion: {exc}") from exc
    finally:
        if not keep_recovery and transaction.exists():
            try:
                shutil.rmtree(transaction)
            except OSError as cleanup_exc:
                print(f"agent-core: warning: transaction cleanup failed; inspect {transaction}: {cleanup_exc}", file=sys.stderr)

    return SyncResult(harness, checkout, commit, checkout / MANIFEST_FILENAME, ownership_path,
                      root, skill_plans, pi_plans, agent_plans, legacy,
                      [p for p in removals if present[p.path]], [p for p in removals if not present[p.path]], warnings)


def sync_checkout(
    checkout: Path,
    home: Path,
    harness: str = DEFAULT_HARNESS,
    *,
    app_data: Path | None = None,
) -> SyncResult:
    if harness not in HARNESSES:
        raise SyncError(f"Unsupported harness: {harness}; choose {', '.join(HARNESSES)}")
    checkout, home = checkout.resolve(), home.resolve()
    with _sync_lock(home):
        return _sync_selected(checkout, home, harness, app_data)


def print_result(result: SyncResult) -> None:
    print(f"agent-core sync: OK ({result.commit[:12]})")
    print(f"Source commit: {result.commit}")
    print(f"Harness: {result.harness}" + (" (default)" if result.harness == DEFAULT_HARNESS else ""))
    print(f"Skills ({len(result.skills)}): " + (", ".join(p.source.name for p in result.skills) or "none"))
    for label, classifications in (
        ("Installed", {"added", "recreated", "migrated"}),
        ("Updated", {"updated", "replaced"}),
        ("Adopted", {"adopted"}),
        ("Unchanged", {"unchanged"}),
    ):
        names = [p.source.name for p in result.skills if p.classification in classifications]
        print(f"{label} ({len(names)})" + (": " + ", ".join(names) if names and label != "Unchanged" else ""))
    for item in result.skills:
        if item.replacement_notice:
            print(f"Notice: {item.replacement_notice}: {item.target}")
    for warning in result.warnings:
        print(f"Warning: {warning}")
    print(f"Retired ({len(result.removed)})" + (": " + ", ".join(str(p.path) for p in result.removed) if result.removed else ""))
    if result.cleared:
        print(f"Cleared missing ownership ({len(result.cleared)}): " + ", ".join(str(p.path) for p in result.cleared))
    if result.harness == "pi":
        for category in ("agents", "prompts"):
            names = [p.source.name for p in result.pi_resources if p.source.category == category]
            print(f"{category.capitalize()} ({len(names)}): " + (", ".join(names) or "none"))
        print("Verified: ~/.pi/agent/{skills,agents,prompts} (global guidance untouched)")
    elif result.harness == "devin":
        print(f"Agents ({len(result.devin_resources)}): " + (", ".join(p.source.name for p in result.devin_resources) or "none"))
        print(r"Verified: %APPDATA%\devin\{skills,agents} (global guidance untouched)")
    else:
        print(f"Verified: ~/{SKILL_ROOTS[result.harness].as_posix()} (global guidance untouched)")
    print(f"Native destination: {result.shared_base}")
    print("No other harness synced; historical Pi migrations only when Pi is selected.")
    print("Supported harnesses: " + ", ".join(HARNESSES) + f" (default: {DEFAULT_HARNESS}); use --harness <name>")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Internal post-refresh Agent Core global sync implementation.")
    parser.add_argument("--checkout", required=True)
    parser.add_argument("--home", required=True)
    parser.add_argument("--harness", choices=HARNESSES, default=DEFAULT_HARNESS)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = sync_checkout(Path(args.checkout), Path(args.home), args.harness)
    except (SyncError, apply.ApplyError, OSError) as exc:
        print(f"agent-core: error: {exc}", file=sys.stderr)
        return 1
    print_result(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

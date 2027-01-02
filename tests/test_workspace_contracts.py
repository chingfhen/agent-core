"""Static consistency checks, not proof of model/harness compliance."""
from pathlib import Path
import re
import unittest

from agent_core.manifest import load_skill_names


ROOT = Path(__file__).resolve().parents[1]


class WorkspaceContractTests(unittest.TestCase):
    def test_declared_skills_have_matching_names(self):
        for name in load_skill_names(ROOT / "personal-skills.toml"):
            with self.subTest(skill=name):
                text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
                self.assertRegex(text, rf"(?m)^name: {re.escape(name)}$")
        for old in ("manage-python-agent-envs", "manage-python-uv"):
            self.assertFalse((ROOT / "skills" / old).exists())

    def test_publication_decision_matches_existing_catalogue(self):
        # The catalogue already documents selected, intentionally retained,
        # and superseded sources. Reuse it rather than a second retire list.
        catalogue = (ROOT / "docs/skills-catalog.md").read_text(encoding="utf-8")
        sections = {}
        for heading in ("Selected", "Retained", "Superseded"):
            match = re.search(rf"(?ms)^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", catalogue)
            self.assertIsNotNone(match, f"Missing publication decision section: {heading}")
            sections[heading] = match.group(1)
        def links(section):
            return set(re.findall(r"\.\./skills/([a-z0-9-]+)/SKILL\.md\)", section))
        selected = load_skill_names(ROOT / "personal-skills.toml")
        self.assertEqual(len(selected), len({name.casefold() for name in selected}))
        self.assertEqual(set(selected), links(sections["Selected"]),
                         "Update the shared manifest and selected catalogue together")
        intentionally_unpublished = links(sections["Retained"]) | set(
            re.findall(r"`([a-z0-9-]+)`", sections["Superseded"])
        )
        self.assertFalse(set(selected) & intentionally_unpublished,
                         "A retired/retained skill is still selected")
        actual = {source.parent.name for source in (ROOT / "skills").glob("*/SKILL.md")}
        self.assertFalse(actual - set(selected) - intentionally_unpublished,
                         "Explicitly select or document the retained status of each production skill: "
                         + ", ".join(sorted(actual - set(selected) - intentionally_unpublished)))

    def test_selected_skill_local_references_exist(self):
        for name in load_skill_names(ROOT / "personal-skills.toml"):
            for source in (ROOT / "skills" / name).rglob("*.md"):
                text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "",
                              source.read_text(encoding="utf-8"))
                for link in re.findall(r"\]\(((?:\.\.?/|references/)[^)#]+\.md)(?:#[^)]+)?\)", text):
                    with self.subTest(skill=name, source=str(source.relative_to(ROOT)), link=link):
                        self.assertTrue((source.parent / link).is_file(), "Broken active skill reference")

    def test_agent_builder_replaces_predecessors_in_manifest(self):
        from agent_core.sync import RETIRED_AGENT_BUILDER_SKILLS
        selected = set(load_skill_names(ROOT / "personal-skills.toml"))
        self.assertEqual({"agent-builder-retrieve", "agent-builder-sync"},
                         {name for name in selected if name.startswith("agent-builder")})
        self.assertFalse(selected.intersection(RETIRED_AGENT_BUILDER_SKILLS))
        self.assertFalse((ROOT / "skills" / "agent-builder").exists())
        sync_root = ROOT / "skills" / "agent-builder-sync"
        self.assertTrue((sync_root / "references" / "tasks.md").is_file())
        self.assertTrue((sync_root / "references" / "python.md").is_file())
        self.assertNotIn("../agent-builder/SKILL.md", (sync_root / "SKILL.md").read_text(encoding="utf-8"))

    def test_maintenance_activation_does_not_reintroduce_execution_or_handoff(self):
        root = ROOT / "skills/agent-builder-sync"
        source = (root / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotRegex(source.split("---", 2)[1], r"task handoff or execution")
        for path in (root / "SKILL.md", root / "references/tasks.md",
                     root / "references/workspace.md", ROOT / "AGENTS.md",
                     ROOT / "docs/workspace-configuration.md"):
            with self.subTest(source=path):
                self.assertNotRegex(path.read_text(encoding="utf-8"),
                                    r"(?i)execution ordinarily includes|handoff .*as a context maintenance cue"
                                    r"|for requested maintenance or saved-task execution"
                                    r"|pause/handoff/closeout authorizes")
        for name in ("workspace-skills", "tasks", "lessons", "behaviors", "operations",
                     "python", "docs", "knowledge-base", "scripts", "migration", "todo"):
            self.assertIn(f"(references/{name}.md)", source)

    def test_canonical_skills_allow_model_discovery(self):
        for source in (ROOT / "skills").glob("*/SKILL.md"):
            frontmatter = source.read_text(encoding="utf-8").split("---", 2)[1]
            with self.subTest(skill=source.parent.name):
                self.assertNotRegex(frontmatter, r"(?m)^disable-model-invocation:\s*true\s*$")
                self.assertNotRegex(frontmatter, r"opencode/autoinvoke:\s*false\b")
                triggers = re.search(r"(?m)^triggers:[^\n]*(?:\n[ \t]+[^\n]*)*", frontmatter)
                if triggers:
                    self.assertRegex(triggers.group(), r"\bmodel\b")

    def test_ambitious_execution_is_request_only_and_replaces_both_predecessors(self):
        name = "ambitious-execution"
        selected = set(load_skill_names(ROOT / "personal-skills.toml"))
        self.assertIn(name, selected)
        text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        _, frontmatter, body = text.split("---", 2)
        self.assertIn("Use only when the human explicitly requests Ambitious Execution", frontmatter)
        self.assertIn("Ordinary implementation and collaborative design do not trigger it", frontmatter)
        self.assertIn("Apply only on an explicit human request", body)
        for predecessor in ("adaptive-delegation", "resource-aware-execution"):
            with self.subTest(predecessor=predecessor):
                self.assertNotIn(predecessor, selected)
                self.assertFalse((ROOT / "skills" / predecessor / "SKILL.md").exists())
                self.assertTrue((ROOT / "archive/skills" / f"2026-12-22--{predecessor}" / "SKILL.md").is_file())

    def test_workflow_references_resolve(self):
        files = [
            ROOT / "AGENTS.md",
            ROOT / "README.md",
            ROOT / "docs/workspace-configuration.md",
            ROOT / "docs/agent-builder-design.md",
            ROOT / "docs/skills-catalog.md",
            ROOT / "docs/skill-design-guide.md",
            ROOT / "docs/resource-aware-execution-framework.md",
            ROOT / "docs/ambitious-execution-design.md",
            ROOT / "docs/git-workflow-design.md",
            ROOT / "docs/git-workflow-framework.md",
            ROOT / "docs/agent-core-operating-manual.md",
            ROOT / "tests/workspace-workflow-scenarios.md",
            ROOT / "tests/knowledge-base-scenarios.md",
            ROOT / "tests/git-workflow-scenarios.md",
            ROOT / "tasks/INDEX.md",
            ROOT / "tasks/2026-10/2026-10-29__skill-owned-agents-sections.md",
        ]
        for skill in ("agent-builder-retrieve", "agent-builder-sync", "manage-project-tasks", "maintain-project-docs", "maintain-knowledge-base",
                       "run-and-manage-python", "improve-agent-workflows", "workspace-setup",
                       "git-workflow", "learning-notebook",
                       "blind-comparison", "ambitious-execution"):
            files.extend((ROOT / "skills" / skill).rglob("*.md"))
        for source in files:
            # Fenced examples contain deliberately fictional workspace paths.
            text = re.sub(r"(?ms)^```[^\n]*\n.*?^```[ \t]*$", "",
                          source.read_text(encoding="utf-8"))
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in link or link.startswith("#"):
                    continue
                with self.subTest(source=str(source.relative_to(ROOT)), link=link):
                    target, _, anchor = link.partition("#")
                    destination = source.parent / target
                    self.assertTrue(destination.exists())
                    if anchor and destination.suffix == ".md":
                        headings = re.findall(r"(?m)^#{1,6} (.+)$",
                                              destination.read_text(encoding="utf-8"))
                        slugs = [re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-")
                                 for h in headings]
                        self.assertIn(anchor, slugs)

    def test_git_workflow_consolidation(self):
        selected = set(load_skill_names(ROOT / "personal-skills.toml"))
        self.assertIn("git-workflow", selected)
        self.assertNotIn("git-stewardship", selected)
        self.assertFalse((ROOT / "skills/git-stewardship").exists())
        self.assertTrue((ROOT / "archive/skills/2027-01-02--git-stewardship/SKILL.md").is_file())
        root = ROOT / "skills/git-workflow"
        source = (root / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Do not create new worktrees", source)
        for name in ("branch-lifecycle", "reconcile-and-recover", "review-and-integration",
                     "providers/github", "providers/gitlab", "providers/bitbucket"):
            self.assertIn(f"(references/{name}.md)", source)
            self.assertTrue((root / "references" / f"{name}.md").is_file())
        self.assertTrue((root / "scripts/verify-git-delivery.py").is_file())

    def test_owner_templates_have_one_balanced_section(self):
        owners = {
            "manage-project-tasks/references/routing.md": "PROJECT TASKS",
            "maintain-project-docs/references/routing.md": "PROJECT DOCS",
            "maintain-knowledge-base/references/routing.md": "KNOWLEDGE BASE",
            "run-and-manage-python/references/routing.md": "PYTHON ENVIRONMENTS",
            "improve-agent-workflows/SKILL.md": "AGENT LESSONS",
            "learning-notebook/SKILL.md": "LEARNING NOTEBOOKS",
        }
        for relative, marker in owners.items():
            text = (ROOT / "skills" / relative).read_text(encoding="utf-8")
            markers = re.findall(r"(?m)^<!-- (BEGIN|END) ([A-Z ]+) -->$", text)
            with self.subTest(owner=relative):
                self.assertEqual(markers, [("BEGIN", marker), ("END", marker)])

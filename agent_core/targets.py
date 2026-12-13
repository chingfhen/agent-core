"""Native Agent Core publication targets; no discovery or installation side effects."""
from pathlib import Path

DEFAULT_HARNESS = "opencode"
# Devin is resolved from APPDATA by the sync engine.
SKILL_ROOTS = {
    "opencode": Path(".config/opencode/skills"),
    "codex": Path(".agents/skills"),
    "claude": Path(".claude/skills"),
    "devin": None,
    "pi": Path(".pi/agent/skills"),
}
HARNESSES = tuple(SKILL_ROOTS)

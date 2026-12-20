# Optional guarded local checkpoint

Use only on explicit maintenance within scope. Native Markdown editing is sufficient when it can protect working content. Verify trusted helper and interpreter policy first, including for probes. Check `agent-core memory capabilities` for the required fields, or run the approved Python 3.10+ interpreter with `-I -B -S` and the absolute fixed home `.agent-core/agent_core/bootstrap.py memory capabilities`. No implicit upgrade, alternate interpreter, install or publication. If missing or incompatible, use a safe native path or report the gap.

Send one UTF-8 JSON object on stdin per operation, never sensitive shell arguments. Example for `memory read --no-write`:

```json
{"workspace":"/work/team","project":"reports","roots":{"tasks":"/work/team/projects/reports/tasks"},"sources":["tasks/draft.md","tasks/INDEX.md"]}
```

Use actual absolute approved roots, including separate roots for linked docs. Check originals, whole-task constraints, material links and current authority. Keep **each** observed whole-file `revision` and exact text. `memory validate` accepts the same scope with `paths` instead of `sources` and an optional task `index` locator. Check warnings, unsupported content and unresolved evidence yourself.

For `memory checkpoint`, after verifying supporting material:

```json
{
  "workspace":"/work/team","project":"reports",
  "roots":{"tasks":"/work/team/projects/reports/tasks"},
  "maintenance":true,"path":"tasks/draft.md","revision":"TASK_DIGEST",
  "edits":[{"old":"Compare both examples.","new":"Compared: totals differ. Await Finance."}],
  "index":{"path":"tasks/INDEX.md","revision":"INDEX_DIGEST","group":"Now",
    "old":"- [Draft](draft.md) — Active · compare",
    "new":"- [Draft](draft.md) — Active · await Finance"}
}
```

Select unique, nonoverlapping spans against the same original. Preserve unknown text. Omit `index` only when navigation isn't affected. Supply exact old/new entry lines without terminators; `old:null` means expected absence, `new:null` with no group means removal for a closed task. Use Now, Next or Later headings and a single-line entry with one task link followed by status. Status/priority changes require matching navigation. No creation, deletion or inferred closure. No-write bars checkpoint. The flag confirms intent to the tool, never human authority.

Inspect JSON even on failure. Recheck resulting meaning and unresolved links. The helper coordinates cooperating local writers and verifies individual replacements, not an atomic pair or protection from a racing independent editor. On partial, conflict or unknown outcome inspect **both** destinations before any further write. If only navigation is missing, derive it from the latest task and supply fresh revisions with `edits:[]`. Preserve independent changes. No blind replay, rollback, automatic Git actions or cache refresh.

# Optional local reads

Verify applicable interpreter policy and trust **before** probing. Use a verified `agent-core memory capabilities` or approved Python 3.10+ with `-I -B -S` and the absolute `~/.agent-core/agent_core/bootstrap.py memory capabilities` (expand the home path). For strict no-write use bytecode-disabled startup. Check operation and field support; an installed skill, PATH name or startup doesn't establish it. No install, PATH edit, alternate interpreter, checkout refresh or `sync` as a probe. Use the native route if uncertain.

Pass one UTF-8 JSON object on stdin, never sensitive arguments. Example for `memory resume --no-write`:

```json
{"workspace":"/work/team","project":"reports","roots":{"tasks":"/work/team/projects/reports/tasks","docs":"/work/team/projects/reports/docs"},"path":"tasks/2026-12/reports/2026-12-19--draft.md"}
```

Use actual absolute, distinct approved local resource directories. Keys name resource types; supply only relevant roots, including external ones separately. `project` identifies the selected scope; the caller verifies ownership, current checkout and permissions. Optional `ref` labels working files; it doesn't select a Git snapshot.

- `resume`: exact `path`, or `query` and confirmed `index` locator. On alternatives choose by subject; expand partial extracts, especially later restrictions.
- `search`: replace `path` with `query`; optional `type` (root key), `status`, `date_field` (updated/created/event), inclusive ISO `since`/`until`, `limit`. Results are discovery only. A miss or bounded list doesn't establish absence.
- `read`: replace `path` with `sources`, e.g. `["docs/policy.md#review",{"path":"tasks/old.md","section":"Execution Gate"}]`. Optional `max_chars` per object. Simple ATX headings and inline local Markdown links only. Check unsupported syntax, deferred pointers and missing evidence in the original. No recursive reads.

Inspect JSON even on nonzero exit. `revision` identifies whole working bytes, not authority. Reconcile scope, coverage, truncation, unresolved items, additional sections and changes before use. Read original lines for separate uses of the same pointer (`also_at`), or Required material outside the extract. A keyword warning is never a complete list of restrictions. No-write does not prevent the calling harness or shell from recording its own history.

Only with approved private, excluded storage for this workspace and all selected roots, supply `runtime` as the absolute existing workspace `.agent-builder` directory. This opts into disposable lazy FTS5 discovery and bounded local diagnostics. Exact reads skip FTS. Check route, refresh and fallback; metadata can miss rare replacements. On weak evidence expand selectively against live files without `runtime`. No runtime by default; explicit `--no-write` bypasses it even if supplied. Never use persistent state for bare handoff. No automatic initialization, Git changes, exports or grant decisions.

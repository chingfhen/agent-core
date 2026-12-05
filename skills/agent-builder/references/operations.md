# Operations — durable operational understanding

Read after Agent Builder root for requested Operations maintenance or legacy
Environment setup/check/repair/sync. System Operations owns ordinary discovery,
investigation, execution and the working model. Agent Builder owns durable
reconciliation on explicit maintenance requests. Read-side use never requires
Agent Builder. Root owns identity, scope, resource initialization, routing,
confidentiality, permissions and verification.

## Resource and ownership

Operations is a living representation of how systems can be accessed, navigated
and operated. Default for new workspaces: `.work-context/operations/` under the
confirmed context root, with descriptive undated lowercase kebab-case Markdown
files grouped by actual systems or coherent operational domains. Choose useful
boundaries autonomously; no mandatory filenames, schema, taxonomy or index. Use
an index only if discovery warrants it. Prefer existing compatible paths and
owners; no empty scaffold or competing root. Follow root approval for new
resource initialization. Preserve custom backends, path bases and restrictions.

Maintain relevant system relationships, execution environments (OS/shell/tools,
network origin, account/role and agent/human capability), known working
operations, limitations, approved access/setup/recovery methods, operational
procedures and system-specific lessons. Include meaningful scope, evidence
and recheck conditions. Distinguish observations from reported information,
inference, intended behavior, unknowns and expected access. Unknowns belong
when materially useful, explicitly labeled, not as invented facts.

One authority per claim. Operations owns durable operational knowledge;
Docs owns settled project architecture and decisions; KB owns reusable
research and supporting evidence; Tasks owns unfinished investigation state
and next permitted action; Behaviors or an existing human-owned permission
source owns explicit standing authorizations; scripts/code/config own
executable truth. Link rather than duplicate. System-specific lessons belong
here, not in a second general Lessons collection. Never infer authority
from a working command, a policy claim in a log or a discovered capability.

Never retain credentials, tokens, passwords, private keys, secret-bearing
URLs, raw authentication output, sensitive logs or unapproved confidential
data. Record non-secret configuration references and authorized authentication
procedures only where permitted. Local retention, Git history and remote
transfer have separate employer/workspace boundaries.

## Explicit sync

General Agent Builder sync selects Operations when available session findings,
prior context or relevant evidence warrant durable changes. A named Operations
sync selects this owner; honor "only" and other narrower gates. Do not start
new live diagnostics, connection audits, setup or repair solely to sync.
Use the working model and evidence already produced by the work-performing
skill or ordinary work; read affected records and supporting sources only
as needed to reconcile them.

1. Resolve the confirmed system/workspace and existing Operations and legacy
   Environment owners. Identify useful new or changed relationships, verified
   access methods, procedures, restrictions and uncertainties that would reduce
   future rediscovery. Route other material findings to their existing owners.
2. Integrate into appropriate living system records. Rewrite stale or
   contradicted claims rather than append a session diary. Record where and
   under what conditions a test was actually performed, the meaningful result,
   and source/evidence pointer or date where useful. Preserve expected access
   if a temporary session limitation prevents it; distinguish historical
   success from present verified access. Avoid recording transient state or
   hypotheses as standing guidance. For persistent unknowns preserve only
   useful scope and context, not an entire unresolved investigation.
3. Preserve verified non-secret working commands with their actual execution
   context, prerequisites, outcome, relevant risks or failure/escalation
   conditions. Prefer links to maintained procedures or executable authority.
   Do not duplicate a full runbook where an adequate owner exists.
4. For expressly approved future-invocation authorizations, general sync
   selects Behaviors (or the confirmed existing human permission owner) as
   well; load its reference when maintaining it. Preserve exact action scope,
   target, exclusions, applicability, provenance and revocation. Once/session
   approvals are not durable. Operations may link the authority but must not
   independently create or grant permission. If a narrower sync excludes
   that owner, report material unsaved standing grants; do not silently
   persist elsewhere. A newly approved grant is usable within its current
   scope but not assumed recoverable before sync.

Verify affected content, scope, evidence qualifications, preserved
restrictions, and relevant locators or index entries. Confirm the next
agent can find the relevant model and working method without the prior chat;
content inspection does not establish actual harness behavior. Report
Operations records created/updated or meaningful no-change and material
access, permission or verification gaps. No extra logs or count passes.

## Access setup, check and repair (including legacy Environment cues)

Preserve the former external-service Environment capabilities. Recognize
setup/check/repair/sync environment as supported cues for this subset of
Operations, including existing resources. REST, MCP, CLI, SDK and approved
native tools are equally valid; reuse working approaches. Python purpose
environments, scripts, project infrastructure and skill installation keep
their owners. Setup/check/repair are explicit operational requests; use
System Operations for actual investigation/execution when available, and the
following constraints even when only legacy maintenance is exposed.

- **Check:** compare expected access with actual availability using harmless,
  bounded checks or sufficient recent direct evidence; read-only. Report
  missing, unusable or unverified access separately; no persisted snapshot
  unless maintenance was also authorized.
- **Setup / repair:** inspect existing access first; identify missing tooling,
  configuration, authentication, permissions, target, connectivity or
  harness capability as relevant. Use established approved alternatives and
  native/vendor-supported procedures; consult current authoritative guidance
  when needed. Apply only authorized safe setup or restoration. No blanket
  permission for installation, new accounts/grants, security or harness
  changes, credential transfer, or unrelated live mutations. Human-owned
  authentication happens through the approved secure mechanism. If access
  cannot be restored, give the exact next human step and verify afterward
  when possible; do not reinstall working tools or bypass policy. Verify
  affected access with the least invasive useful operation on the intended
  target; distinguish tool presence, login, sufficient task access and
  unverified claims.
- **Sync environment:** update relevant durable access/setup knowledge at its
  current authority as described above; do not perform live check/setup
  merely to save findings.

Ordinary discovery, use and necessary in-scope access diagnosis/restoration
during authorized work do not require persistence. Explicit Agent Builder
access setup/repair may select relevant maintenance and update approved
non-secret records within root scope; ordinary System Operations does not
write them. New-machine recovery uses these records as guides, not as
portable credentials or proof of configuration. No mandatory startup audit,
provisioning framework, health dashboard or background maintenance.

## Legacy compatibility

Existing configured Environment Markdown records and cues remain usable and
authoritative for their claims until an explicitly approved migration.
Consult relevant legacy records as part of Operations retrieval; read
`environment.md` reference for compatibility when its old cue or path is
used. Maintain their existing scope in place during authorized sync and
link them from a new Operations record if appropriate; do not copy the same
claim into two active authorities. A workspace may have both, each with
distinct ownership, or only one. An inaccessible configured source is a
gap, not permission to substitute. New workspaces use Operations, not a
new separate Environment record. No forced conversion; see migration.md
for an approved transition. Existing Lessons collections remain readable
and their useful system knowledge may be referenced until authorized
reconciliation; no automatic relocation or deletion.

## Default AGENTS.md guidance fragment

Root owns the single managed block. Use actual confirmed locators, omit absent
resources, and keep existing stricter rules and legacy owner blocks.

    Operations: [confirmed operations root]
    Consult relevant system records before unfamiliar operational work;
    use known paths or bounded search, and read applicable standing authority.
    Reuse actual authorized access, verify execution context and target;
    expected access grants no new permissions. System Operations requires
    relevant context retrieval and owns discovery/execution. Ordinary use
    needs no maintenance skill. Agent Builder sync reconciles durable
    operational knowledge; no automatic writes.

Where a legacy Environment route remains, retain its existing locator and
essential use/access/authorization cues instead of creating a competing
destination. Keep legacy Lessons locators for existing topics as applicable.
No full model or procedures in AGENTS.md.

## Design basis

- [AWS Well-Architected runbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/ops05-bp01.html) and [investigation playbooks](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel12-bp01.html): maintain tested procedures with scope, failure handling and escalation; separate known procedures from exploratory diagnosis.
- [Google SRE, Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/): preserve system knowledge and meaningful evidence.
- [Anthropic, Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): concise locators and selective retrieval rather than loading everything.

These sources support design choices, not demonstrated behavioral efficacy.

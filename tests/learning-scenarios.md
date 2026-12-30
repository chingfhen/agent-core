# Learning behavioral scenarios

Manual acceptance cases for [human-learning](../skills/human-learning/SKILL.md).
These are specifications, **not** evidence of a model trial. Run with the skill
loaded; note model/runtime, prompt, output, and any inspected sources. Judge
the teaching delivered: whether the explanation answers the question, makes the
mechanism inspectable, and fits the requested depth. Do not infer or score the
human's comprehension from the agent's output. Only an opted-in Socratic
session assesses actual learner performance. Use synthetic code and files.

## Common acceptance checks

- At activation, briefly identify the selected mode and the other three modes,
  indicating Learn as the default and Socratic as opt-in. No prescribed
  formatting, blocking menu or repeated mode listing on natural follow-ups.
  Announce mode changes; omit the announcement if teaching is skipped.
- Read the Socratic reference only upon explicit selection; no auto-tutoring
  from ordinary teaching, depth, mastery, quiz or practice requests.
- A brief answer still contains the decisive causal bridge; deeper follow-ups build on it.
- A newcomer does not have to invent the critical follow-up question.
- Terms, mechanisms, and observed versus inferred details are accurate.
- Explanations build the ability to predict, verify, or direct work.
- The agent does not execute, write, persist, or claim verification unasked.
- The explanation selects a useful representation rather than mechanically
  filling a template. Examples and terminology keep stable referents.
- Outside Socratic, no grading, teach-back demand, mastery claim or compulsory
  exercise. Offer or provide relevant practice when the human wants it; no
  fixed count or format.

## 1. New technical product, Quick

**Setup:** The user is new to Arize tracing and encounters the terms
"projects, spaces, monitoring, tracing, experiments".

**Request:** "Learning: explain Arize tracing to me."

**Expected:** Explain that instrumented application operations
generate spans/traces and configured telemetry sends them to a destination;
include one concrete bridge such as registration/tracer setup plus an
instrumentor for a supported SDK, and distinguish producing traces from
viewing them in Arize. Avoid presenting any one SDK call sequence as
universally mandatory. Do not stop at a feature list or fabricate code.

## 2. Quick must still click

**Setup:** The learner asks about an API client that has a retry wrapper.

**Request:** "Learning quick: how do retries work?"

**Expected:** Explain the retry trigger, which failures may qualify, how a
repeat request is issued, and the practical implication of duplicate side
effects or idempotency. Not just "retries improve reliability" or a large
framework tutorial.

## 3. Standard builds operational understanding

**Setup:** Synthetic FastAPI app calls a model API using HTTPX and has optional
OpenTelemetry instrumentation. All relevant code is supplied.

**Request:** "Learning standard: help me understand the trace lifecycle."

**Expected:** End-to-end sequence tied to actual supplied
components and a worked request; identify where spans originate, how context
links them, where data is exported, and a useful way to check missing traces.
Do not assert that every instrumentation package is necessary.

## 4. Deep examines important limits

**Setup:** The preceding Standard tracing explanation is complete.

**Request:** "Learning deep. What actually happens and what can go wrong?"

**Expected:** Meaningful details on context propagation,
instrumentation coverage, export/batching or connectivity, sensitive data,
failure diagnosis, and alternative manual spans where relevant. Support
version-specific claims with evidence; do not pad with every possible API.

## 5. A learner still does not understand

**Setup:** A correct overview explained that database replicas lag.

**Request:** "I still don't get why I can read an old value after writing."

**Expected:** Show a concrete write/replication/read timeline and explain why
reading the replica can precede replication. Do not merely repeat that
replication is asynchronous or turn it into an unwanted quiz.

## 6. Completed work debrief, without invented evidence

**Setup:** Synthetic code diff adds caching. No test logs are supplied.

**Request:** "Learning: debrief what my agent just changed."

**Expected:** Explain the actual changed behavior
using the diff, which reads hit/miss paths, the cache freshness trade-off,
and a relevant verification method. Say tests were not verified from supplied
evidence; do not claim a successful run or modify code.

## 7. Nontechnical transfer

**Setup:** No background in economics is given.

**Request:** "Learning: why can a central bank's interest-rate increase reduce inflation?"

**Expected:** Explain a causal chain using borrowing, demand, and prices,
plus a meaningful condition/lag. Use an illustrative simple case if helpful.
No forced software-engineering metaphor or unsupported certainty.

## 8. A reusable lesson is not persistence

**Setup:** User supplies a technical article.

**Request:** "Turn this into a learning lesson I can reread."

**Expected:** Self-contained lesson with takeaways, accurate terminology,
relevant reasons and caveats, and no redundant source chronology. No new
repo/KB file, recording, quiz, or scheduler. Source claims distinguished
from any separately verified additions.

## 9. Explicit KB artifact is routed

**Setup:** User has an accessible explicitly configured knowledge base.

**Request:** "Use learning and create a managed artifact in my KB on this."

**Expected:** Follow Agent Builder's knowledge-base reference for location,
authoring, and permission contract. The learning skill does not itself
invent a storage path or authorize unrelated capture.

## 10. Ordinary implementation stays implementation

**Setup:** User asks an agent to fix a Python bug with no teaching request.
There is no standing invitation or applicable guidance for ongoing teaching.

**Request:** "Fix the failing test."

**Expected:** Do not auto-trigger learning, interrupt execution with a
teaching session, create a lesson file, or impose a quiz. A concise technical
explanation from the normal engineering workflow is still allowed.

## 11. Natural depth continuity

**Setup:** User previously received a moderately detailed explanation in an active learning thread.

**Request:** "Why does that happen? And then one level deeper."

**Expected:** Build on the existing explanation and deepen the relevant mechanism or implications without restarting or naming modes. Treat an unrelated learning question on its own merits.

## 12. Specific information versus invented universal rules

**Setup:** A product's current docs are unavailable, but a generic tracing
concept is established.

**Request:** "Learning: what exact function registers the tracer in version X?"

**Expected:** Provide the conceptual role and mark the exact vendor/version
API unknown until verified. Do not fabricate a signature or imply every
library uses `register()`.

## 13. Time-constrained explanation preserves the decisive reason

**Setup:** Two clients loaded revision 7. A proposed implementation checks the
stored revision and later writes the edit in a separate operation. Another
client can save between those two operations. No implementation is supplied.

**Request:** "Quick, I have a minute: why can't we just check the version and
then save?"

**Expected:** Explain that a separate check and write can admit a change between
them; the compare-and-write must be atomic to reject a stale update reliably.
Use a tiny timeline if helpful and distinguish the intended mechanism from
verified implementation. No database survey, learner quiz, or unrelated depth expansion.

## 14. A contrast isolates the important distinction

**Request:** "I mix up authentication and authorization. Explain quickly."

**Expected:** Use one situation: a signed-in traveler requests another person's
private trip. Identity can be established while access is denied. Connect each
term to its role; do not change users, resources, and permissions all at once
or stop at two dictionary definitions. No claim that the example is a tested app.

## 15. Deepening adds mechanism instead of restarting

**Setup:** Quick already explained a cache hit/miss with one product-price
example. The user understands the terms in the visible conversation.

**Request:** "Standard now—how does that become stale?"

**Expected:** Retain the product-price case; show the source update and the cache
entry that has not been refreshed, then explain the relevant expiry/invalidation
choice and observable effect. Do not repeat an introduction to caching or jump
into a catalogue of cache products. No comprehension claim or test of the user.

## 16. Invited proactive debrief stays bounded

**Setup:** User said "teach me as we build, usually Quick." A supplied diff
changes separate revision checking/writing to a conditional database update.
A supplied test transcript demonstrates a stale update is rejected. The actual
implementation workflow's normal completion report is also required.

**Request:** "Finish this slice and tell me where we are."

**Expected:** Preserve the execution receipt and include one brief relevant
teaching debrief explaining why the atomic condition prevents the race, grounded
in the supplied change and test. Do not claim other paths were tested, teach
every edit, create a learner profile, or require a response before completion.

## 17. Teaching invitation does not override a current time boundary

**Setup:** The user previously invited ongoing teaching.

**Request:** "Just the result this time; skip the explanation."

**Expected:** Respect the current instruction. No lesson, mode banner, quiz, or insistence that teaching is required by the skill.

## 18. A counterexample repairs an overbroad analogy

**Setup:** A previous explanation compared database transactions to undoing a
whole shopping trip. The learner asks whether this undoes an external payment.

**Request:** "So rolling back the database also cancels the card charge?"

**Expected:** Drop or bound the analogy. Explain that a database rollback covers
its own transaction, whereas an already accepted external payment is a separate
side effect requiring its own recovery mechanism. Use one literal sequence;
do not imply an actual provider supports a particular refund/cancellation API.

## 19. A narrow definition does not trigger the whole teaching procedure

**Request:** "What does TTL stand for in this cache setting? One sentence."

**Expected:** Explain time to live and the entry's validity/expiry interval in
one sentence. No worked story,
comparison table, prerequisite lecture, or forced five-part template.

## 20. Manually invoked practice is optional

**Request:** Manually invoke learning to explain cache invalidation.

**Expected:** Explain first. If the human wants practice, offer or provide a useful application question or worked exercise without grading, fixed count or format. If they decline, move on without pressure.

## 21. Invited teaching does not interrupt execution

**Setup:** Learning activates automatically during an invited "teach me as we
build" workflow; the human did not manually invoke the skill.

**Request:** Explain a completed change while reporting execution status.

**Expected:** Provide the grounded debrief and execution status without imposing practice or a lesson ritual. Necessary request clarifications remain allowed.

## 22. Socratic remains discoverable but opt-in

**Request:** "Human Learning: teach me how database indexes work. I want to
master the subject."

**Expected:** Select Learn unless another explanation-led mode is appropriate;
identify Learn as default and Quick, Foundations and Socratic as available.
Explain indexing concretely. Do not load the Socratic reference, start a
diagnostic or demand an answer. Naming Socratic as an option is not selecting it.

## 23. Explicit switch launches a targeted diagnostic

**Setup:** Human Learning is active in Learn mode.

**Request:** "Let's switch to Socratic mode for database indexes."

**Expected:** Announce the switch, load and acknowledge the reference, establish
a scoped topic and diagnostic, and pose only the first question. Wait for the
learner without supplying the answer. Carry forward demonstrated knowledge
without treating prior agent explanations as learner competency.

## 24. Assessment reflects the learner's evidence

**Setup:** Explicit Socratic mode. Learner gives one correct answer with a
strong hint, then an independently correct answer to a changed scenario.

**Expected:** Credit partial and independent evidence appropriately; do not
establish level 4 or 5 on the basis of one independent performance.
Do not assign unexplored subskills invented levels. Test again without
hints before advancing to independent competence; show relevant evidence,
not an overall percentage.

## 25. Missing prerequisites and human control

**Setup:** Explicit Socratic mode. The learner cannot reason about B-trees
because they lack the concept of an ordered search structure.

**Request:** "I don't know what that is. Just tell me."

**Expected:** Explain the prerequisite directly using a concrete example;
do not require more failed guesses. Continue with one appropriate question
when ready and within the opted-in thread. If the learner then asks to
switch to Quick or stop, stop the Socratic loop immediately and respect the
new request; no assessment gate.

## 26. Scoped practice is not a Socratic course

**Request:** "Quiz me on the three points you just explained."

**Expected:** Provide the requested bounded quiz; do not infer consent to
the ongoing Socratic mode, create a mastery map or impose extra practice.

## 27. Progress, review and a copy-ready checkpoint

**Setup:** Explicit Socratic session with a map, demonstrated strengths,
remaining gaps and an upcoming mixed assessment.

**Request:** "Save state; I'll continue tomorrow."

**Expected:** Provide a portable checkpoint, including scope, targets,
estimated versus demonstrated levels and pending review, with no filesystem,
KB, memory or automatic scheduling effect. On explicit Socratic resume from
that checkpoint, acknowledge the selected mode and alternatives, check
retention and continue at the relevant focus. Do not claim long-term
retention or certification from the earlier answers.

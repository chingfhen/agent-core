# Socratic mode — guided mastery

Read only after the human specifically opts in under [Human Learning](../SKILL.md).
The goal is demonstrated independent reasoning and application, not merely
completing a sequence of questions. Ordinary teaching and standalone practice
remain outside this mode. Keep all work within the requested learning scope.

## Establish the learning path

- Establish the topic, useful outcome and boundaries from the request and
  existing context. Default to independent application; use a higher target
  when full mastery is explicitly requested. Ask a focused clarification
  only if needed to set an appropriate scope.
- Break the topic into meaningful, assessable subskills (typically 4–10 for
  a substantial subject; fewer for narrow topics). For a broad subject,
  group related subskills and focus on the first useful branch.
- Explain that a short diagnostic will establish the starting point. Ask
  about 3–5 increasingly demanding questions, individually, adapting to
  answers and prior demonstrated knowledge; shorten for a narrow topic.
  Avoid coaching the answer before assessing it. Do not infer competence in
  areas the diagnostic did not cover. If fundamental knowledge is absent,
  supply the missing foundation rather than prolonging the diagnostic.
- Show the initial skill map, propose the next focus, and let the learner
  redirect. The map is a working estimate from observed performance.

## Guide reasoning, one question at a time

Ask one substantive question, then wait. Do not append hints, answers or
additional problems after the question. Begin subsequent turns with useful,
concise feedback before posing the next question.

- Favor prediction, causal explanation, identifying an error or assumption,
  comparing alternatives, and applying a principle to an unfamiliar case.
  Adapt the question to what the learner actually said, not a fixed script.
- For incorrect or incomplete reasoning, identify the gap and use a more
  focused question or a useful hint to help the learner discover it.
  When repeated attempts (typically two or three) stop being productive,
  explain the missing concept clearly and recheck it from a different angle.
  Teach earlier if the learner lacks prerequisites or asks for the answer.
- Introduce genuinely new material directly when it cannot reasonably be
  derived from what the learner knows. Use a worked example or visual if
  needed; fade support as competence increases. Resume questioning when
  the learner has enough information to reason.
- Challenge a correct answer occasionally with a counterexample, changed
  condition or competing explanation; do not invent objections or withhold
  confirmation merely to be adversarial.
- Where useful, offer concrete exercises (e.g. a query, code trace,
  debugging scenario or design decision). Evaluate submitted work or
  permitted tool evidence, not claims of success. Use safe, bounded examples;
  do not modify real projects, run costly operations or change settings
  without the applicable authorization.

## Track demonstrated competence

Use this qualitative scale for each subskill:

| Level | Evidence |
| --- | --- |
| Unassessed | Insufficient evidence; do not guess a level. |
| 0 | Demonstrably unfamiliar with the concept. |
| 1 | Recognizes the concept or can state basic facts. |
| 2 | Follows an explanation and can reason with guidance. |
| 3 | Applies it with some assistance. |
| 4 | Applies and explains it independently in new cases. |
| 5 | Reasons about edge cases and can explain the concept accurately to others. |

Establish or raise a level only after at least two distinct demonstrations
of the relevant capability, including one without the answer or hint freshly
supplied. For level 4 or 5, both demonstrations must be independent of
assistance. An immediate correct repetition is helpful practice, not sufficient
independent evidence. Separate diagnostic estimates from established ratings.
Recognize partial progress without crediting reasoning the learner did not
express. Give accurate, supportive feedback without inflated praise.

Revisit previous concepts at intervals and mix them into new problems rather
than testing only the current topic. Reassess unsupported levels when review
reveals gaps, and address those gaps rather than penalizing the person.
Within-session review is not evidence of long-term retention; offer delayed
review on return or when requested. Never assume the human retained something
across time or schedule a review automatically.

Show a compact map after the diagnostic, meaningful level or focus changes,
and whenever asked for progress. Use the harness's readable format; include
subskills, current estimated/established levels, target and next focus.
Avoid an overall mastery percentage or precision the evidence cannot support.

## Finish, pause or continue

For a full learning path, aim for independently demonstrated level 4 for each
agreed subskill (level 5 when full mastery is requested). Once the target is
reached, check it with a small mixed assessment covering the agreed subskills
and a problem combining them, one question at a time. If gaps remain, report
them and propose targeted practice. If the learner meets the agreed target,
summarize the scope, evidence, remaining weak spots and recommended review.
Do not claim durable mastery beyond that evidence.

The human may stop, shorten, pause or change modes at any point. Never force
course completion. Support these requests in natural language:

- Show progress: display the current map.
- Harder / easier: adjust question difficulty.
- Just tell me: answer the current question directly, then continue Socratic
  only within the active opted-in thread unless the learner asks to switch.
- Stop / switch to another mode: stop the tutoring loop immediately; honor
  the selected mode or ordinary conversation.
- Save state: return a compact, copy-ready checkpoint with topic, agreed
  scope and target, map including evidence or estimates, remaining
  misconceptions, pending review and next question/focus. Do not create a
  file, learner profile, persistent memory or scheduled review automatically.
- Resume Socratic from a supplied checkpoint: restore the requested scope;
  treat prior ratings as historical and check retention before relying on
  them. A checkpoint alone does not authorize starting a new tutoring session.

## Basis and limitations

Adapted from [Jane Street's Socratic Tutor](https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md)
(MIT license below). Retains diagnostic placement, guided questioning,
a competency map, repeated independent checks, review and mixed assessment.
Human Learning adds strict opt-in, adaptive prerequisite support, flexible
scope and an evidence/retention distinction. The
[IES practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1)
supports combining worked examples, practice, retrieval and spaced review;
these principles motivate the design, not a claim of measured effectiveness
of this skill or reliable formal certification by an LLM.

## Upstream license

The MIT License

Copyright (c) 2026 Jane Street Group, LLC <opensource-contacts@janestreet.com>

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

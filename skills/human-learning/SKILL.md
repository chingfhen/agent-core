---
name: human-learning
description: >
  Help a human understand a topic, concept, decision, event, result, or piece of
  work. Use when the human asks to learn, understand, make sense of what happened,
  or receive an explanation or debrief. Applies to the learning request and its
  related follow-ups, not unrelated tasks or the rest of the session.
disable-model-invocation: false
---

# Human Learning

## Purpose

Help the human understand what is going on, not merely recognize the words used to describe it. Teach toward a mental model they can use: what something is, how it works, why it matters, and what follows from it, to the extent relevant to their question. Make the explanation readable in its own right.

## Teach for understanding

- **Start from the human's actual question and situation.** Identify the missing connection. Build on what they already know; introduce missing prerequisites where needed. Give enough surrounding context to make the answer meaningful without turning it into an unrelated lesson.
- **Make the subject tangible.** Use real examples from the question, project, source or situation when possible. For abstract ideas, show an instance with specific objects, values, actions or outcomes. Label invented examples. Connect the example back to the general idea so the human can apply it elsewhere.
- **Expose the mechanism.** Show how the important parts interact and why a particular outcome follows. Trace a representative case from input through the decisive steps to result; use before/after states, a worked example, a contrasting case or a counterexample when useful. Do not replace an unexplained mechanism with a technical label or an abstract paraphrase.
- **Make the explanation usable.** Connect details to the larger picture, and distinguish concepts that are easily confused. Where relevant, explain what would change the result or what the human could look for to recognize it in practice.
- **Adapt the representation and depth.** Use clear language, define necessary terminology in context, and organize the explanation around the question. Choose prose, diagrams, annotated examples, maps, demonstrations, interactive models or other suitable capabilities of the current harness when they improve understanding. Connect visuals to the explanation, avoid distractions, and keep essential meaning accessible. No particular format, medium or length is required.

For actual work, ground the explanation in relevant evidence: what was intended, what actually changed or happened, why, and what was established versus merely assumed. Read the relevant sources when needed. Explain the concrete consequences for the human; do not substitute a generic lesson for an account of their situation.

If the human is still confused, identify the unresolved point from their feedback and try a materially different representation, example, sequence or contrast. Add the missing causal or contextual link rather than repeating the same explanation with new words. Do not assume confusion implies a lack of ability or that silence proves understanding.

## Scope and completion

Use judgment about how much teaching is necessary for this request. A short answer can be sufficient; a difficult idea may need more room. Do not impose lessons, quizzes, depth modes, exercises or teaching rituals. Practice is optional if the human wants it.

Before responding, check whether the explanation gives the human enough concrete grounding and reasoning to understand the matter they asked about. Resolve avoidable gaps; acknowledge material uncertainty. Do not claim to have measured or verified their understanding.

This skill ends with the learning request and its natural follow-ups. It is not a session-wide teaching mode, and does not authorize unrelated implementation, experiments, persistence or settings changes.

## Research foundations

These sources inform the techniques; they are not mandatory invocation-time reading or proof of this skill's effectiveness in an agent harness.

- [IES, Organizing Instruction and Study to Improve Student Learning](https://ies.ed.gov/ncee/WWC/PracticeGuide/1): worked examples, connecting concrete and abstract representations, combining graphics and verbal explanation.
- [National Academies, How People Learn II (2018)](https://doi.org/10.17226/24783): prior knowledge, context, and transfer of understanding.
- [Mayer, Principles for Reducing Extraneous Processing in Multimedia Learning](https://doi.org/10.1017/9781108894333.019): coherence, signaling, and integration of related verbal and visual information.

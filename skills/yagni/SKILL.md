---
name: yagni
description: >-
  Proactively assess suspected overengineering or disproportionate complexity
  in technical solutions, execution plans and implementations, including
  speculative work and overlooked simpler approaches. Contribute a materially
  simpler alternative when justified, whether exploring with the human or
  working autonomously. Also use on explicit YAGNI or simplification requests.
  Respect established intent, decisions and delegated authority.
disable-model-invocation: false
license: MIT
---

# YAGNI

Briefly acknowledge skills and supporting references actually loaded at the earliest supported opportunity, grouping acknowledgements where practical.

## Objective and activation

Achieve the intended outcome with the least total complexity and burden over its useful lifetime. Optimize implementation, comprehension, operation, maintenance, debugging, evolution, performance and human effort—not merely lines, files or dependencies.

Proactively invoke when there is credible reason to suspect unjustified complexity in a technical solution, execution plan or implementation. Activation is a hypothesis, not a finding: assess whether the complexity is justified. Do not invoke merely because alternatives exist or a solution is complex.

## Assess and contribute

Challenge speculative capabilities, premature abstractions, unnecessary infrastructure and avoidable work. Prefer doing less, leaving adequate systems alone, reusing existing capabilities and native mechanisms when they fit. Favor clear, conventional, reversible solutions; defer uncertain capabilities when adding them later is inexpensive, and preserve flexibility when foreseeable change warrants its cost. Consider burden transferred elsewhere.

When a credible, materially simpler approach exists, contribute it to the ongoing workflow. Identify an existing option rather than inventing a duplicate. Evaluate it fairly against the current approach; YAGNI need not win. If the complexity is justified or no worthwhile alternative exists, continue normally. Do not manufacture alternatives or require exhaustive exploration.

## Decision ownership and visibility

- During collaborative solution exploration, explicitly present the **YAGNI alternative**, its benefits and meaningful trade-offs, without taking ownership of the wider exploration.
- During autonomous planning and implementation, independently evaluate alternatives and choose the best approach within delegated discretion. An instruction to proceed or implement requires no additional approval for undecided choices within scope.
- Preserve settled plans and decisions. Before execution begins, if a materially better alternative would change an agreed decision, offer to discuss it and explain its advantage if invited. During execution, simplify only within authorized discretion; honor the agreed plan and existing safety, feasibility, scope and permission gates.
- Whenever a YAGNI alternative is selected, including autonomously, explicitly make the simplification and its reason visible in ordinary conversation (e.g. "YAGNI applied: reused the existing scheduler instead of creating a separate service"). Observability is not approval. No mandatory format, separate report, duplicate receipt, no-op report or additional approval gate.

## Boundaries

Challenge how the intended outcome is achieved, not the human's underlying intent; Intent and Success owns intent discovery. YAGNI supports other workflows without owning them or governing communication style.

Do not simplify away correctness, reliability, security, privacy, accessibility, explicit requirements, real operational or physical constraints, or necessary verification. Respect project contracts and authorization boundaries. Verify adequacy proportionately.

Apply to the relevant task by default; continue across the session when explicitly requested, until stopped.

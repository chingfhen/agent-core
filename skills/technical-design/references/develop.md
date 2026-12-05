# Develop

Turn a selected technical direction into a coherent, proportionate design.
Develop the solution with the human, rather than treating the initial
candidate as a fixed architecture or prematurely turning it into an
implementation plan. Apply these principles selectively and iteratively.

- **Work from consequential requirements.** Reuse the agreed outcome,
  constraints and prior exploration. Trace representative use, failure and
  change scenarios. Identify the technical decisions that affect them,
  including relevant state, ownership, contracts, trust, data and control
  flow. Distinguish established requirements from proposed details. Decompose
  bundled choices into separable decisions; focus on those whose resolution
  materially changes the design.
- **Construct and refine.** Select mechanisms for the actual requirements,
  not fashionable patterns. Develop alternatives for consequential subdecisions,
  synthesize compatible strengths and check interactions between components.
  A hybrid must earn its complexity. Prefer the smallest coherent arrangement,
  including existing capabilities or no change. Explain how the design behaves,
  who owns the work and why the arrangement solves the problem. For consequential
  structural choices, trace a real caller or change scenario to expose hidden
  coordination, duplicated rules or leaked representations; compare with leaving
  the code alone. For public contracts, clarify ownership, authorization, side
  effects, failure/conflict behavior and compatibility. Keep routine code
  organization with the implementing agent; design claims do not establish
  runtime correctness.
- **Consider the economics of evolution.** Account for development, operations,
  maintenance, debugging, coordination, migration and opportunity costs.
  Distinguish cheap reversible choices from costly commitments. Where a
  credible future change matters, preserve flexibility only when its value
  justifies its present cost. Prefer incremental change and inexpensive
  replacement over speculative extension points or infrastructure. Identify
  a useful trigger for deferring a decision when relevant.
- **Challenge and learn.** Apply realistic scenarios to the developing design
  and serious rivals; test assumptions against project evidence and current
  authoritative capabilities. Explain likely failure modes, competing qualities,
  the strongest counterargument and conditions under which another approach
  wins. Distinguish observed behavior from predicted behavior. Propose the
  smallest experiment that resolves a decisive unknown and check authorization
  before acting. If new evidence undermines the direction, surface it and
  revisit Explore as appropriate rather than protecting sunk effort.
- **Develop preferences and converge when ready.** Lead with useful findings
  and recommendations. Explain unfamiliar mechanisms through practical
  consequences; ask focused questions when human priorities affect a choice.
  Make clear what is agreed, provisional, deferred or requires evidence.
  Recommend a coherent direction with its decisive rationale, important
  trade-offs and reversal conditions. Open-ended exploration or a deliberate
  pause is valid; stop when the design is sufficiently clear for the requested
  purpose, not when every hypothetical detail is decided. Planning,
  implementation, verification and persistence are separate work.

For example, a chosen synchronous processing design may keep processing logic
independent of the HTTP handler where useful. Introduce a queue and worker
only if durability, latency or workload evidence justifies the extra machinery.
That preserves an inexpensive evolution path without building for speculation.

Research basis: [Attribute-Driven Design](https://sei.cmu.edu/library/attribute-driven-design-add-version-20/)
informs constructing designs from quality requirements;
[ATAM](https://sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/)
informs scenario-driven refinement; [the real-options view of software
modularity](https://doi.org/10.1145/503209.503224) informs the value and cost of
flexibility; [YAGNI](https://martinfowler.com/bliki/Yagni.html) distinguishes
speculative capability from enabling change. Use the useful principles, not
formal methods or recurring research requirements. Agent effectiveness remains
unvalidated.

# Explore

Find the promising ways to achieve the outcome before spending substantial
effort designing any of them. These principles are selective and iterative,
not a checklist or prescribed report.

- **Frame what matters.** Establish the outcome, real constraints, prior
  commitments, decision owner and the few criteria that distinguish approaches.
  Distinguish requirements from suggested mechanisms. Challenge whether the
  capability, architectural change or abstraction is necessary. Establish
  criteria before ranking; if evidence changes them, explain and apply the
  change consistently.
- **Discover mechanisms, not just products.** Look beyond the human's initial
  candidates using relevant code, platform capabilities, established patterns
  and evidence. Separate bundled choices when it reveals a meaningful design
  dimension (such as state ownership, timing, persistence, computation,
  coupling or trust). Combine compatible mechanisms where that offers a
  substantially better direction. Include the existing arrangement, doing
  less or deferring when viable. No fixed number of options, straw men or
  exhaustive combinations; explain when constraints leave only one credible
  path.
- **Compare at the cheapest useful depth.** Make serious candidates concrete
  enough to understand their flow, ownership, prerequisites, costs and where
  each wins. Compare the same representative workload or user flow, failure
  and change scenario where relevant. Consider operational and maintenance
  burden, switching costs and costs shifted to others, not just initial code.
  Treat favored approaches fairly; identify the strongest case against the
  provisional leader and when a rival wins. Avoid invented scores.
- **Investigate discriminators.** Seek evidence that could reveal a better
  approach, rule one out or change the recommendation. Do not fully architect
  every candidate or research questions whose answers would not matter.
  If a bounded experiment is the smallest useful next step, state what it
  would distinguish; obtain authorization before execution. Explain
  consequential trade-offs in terms the human can use to form preferences.
- **Recommend where to go next.** Offer a leading direction and its decisive
  reasons, accepted trade-off if chosen, and what would reverse it. If evidence
  genuinely leaves competing leaders, retain them and identify the smallest
  useful discriminator. An ongoing exploration, deferral, or no-change
  conclusion is valid; do not force convergence or leave an unranked menu
  when judgment is possible. Stop at the requested depth. Develop a promising
  direction only when invited or already authorized.

For example, “Redis or PostgreSQL for a queue?” may be better answered by
first checking whether durable asynchronous execution is needed, whether the
existing platform supplies it, and what failure/retry behavior matters.
Compare the credible directions, not detailed schemas for each.

Research basis: [set-based design](https://www.lean.org/the-lean-post/articles/front-load-your-design-process-by-using-set-based-design/)
supports retaining credible possibilities until evidence warrants narrowing;
[morphological analysis](https://swemorph.com/ma.html) motivates separating
meaningful design dimensions; [ATAM](https://sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/)
motivates scenario-based trade-off analysis. Adopt the techniques selectively,
not the full methodologies. These are foundations, not proof of agent
effectiveness or a requirement to repeat this research on invocation.

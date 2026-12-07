# UBMF ontology

**Candidate version: 0.2-pilot.1 — 2026-12-08. Original synthesis.**

## Objects and metric contracts

Objects: organization, product, market side, customer, user, account, contract, order, transaction, resource, event, state, process, goal, question, metric, dimension, source, segment and decision.

A metric has a stable ID and definition version. Its context-specific roles may include outcome, driver, leading, lagging, diagnostic, guardrail, quality, efficiency, risk and data quality. Strategic, business-outcome, driver, operational and diagnostic presentation levels are optional views; use only the depth needed by the task.

A substantive metric definition identifies entity, population, event/state, calculation, unit, grain, window and material exclusions. A schema-valid object does not by itself establish an adequate definition.

## Typed relationships

| Edge type | Meaning and condition |
|---|---|
| Calculation | An exact formula under stated units, windows and other conditions. The calculation subgraph is acyclic. |
| Partition | Mutually exclusive and exhaustive parts of the declared whole; demonstrate those conditions before adding parts. |
| Hypothesis | Possible influence; not established by an arrow or correlation. |
| Evidence | Supported influence with study design, scope, assumptions and limitations recorded. |
| Diagnostic | A useful investigation path; not necessarily an exact decomposition or causal relationship. |
| Guardrail | A balancing measure or constraint relevant to the decision. |
| Slice | A dimension used to compare or filter; it is not automatically a child metric. |
| Proxy | An indirect signal; state the construct, assumed connection and validation limits. |

Record the direction, type, formula or rationale, relevant lag, conditions and evidence for each material edge. Process and hypothesis graphs may have feedback cycles; this does not permit circular exact calculations. A tree is a view of the graph, not a duplicate set of definitions.

## Analytical principles

- Question before metric; business definition before SQL; unit and grain before aggregation.
- Distinguish activity, implementation outcomes and business impact. Correlation and before/after change do not by themselves establish causation.
- Do not impose a single North Star or a fixed KPI count. Include required diagnostics and relevant balancing measures according to the task.
- Do not invent targets, fields, norms or source claims. Record material exclusions, time zones, eligibility, late events and definition changes.
- Distinct counts can be added only across verified disjoint populations under compatible definitions and periods. Otherwise deduplicate the union. Summing daily unique-user counts is not a valid monthly unique-user count unless cross-day disjointness is established.
- Recompute a pooled ratio from compatible component totals. Combine means with correct weights when the intended aggregate permits it; do not use an unweighted mean of group means unless that is the specified estimand. Percentiles generally require the underlying distribution, not an average of percentiles.
- Distinguish stocks from flows and overlapping groups from partitions. Compare compatible, sufficiently observed cohorts and separate mix effects from within-segment changes.


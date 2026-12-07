# Generation protocol
Input: business description, goals (if known), existing metrics, data sources, mode. Output: business profile, question register, catalog of metric specifications, graph, coverage and calculation readiness matrix, diagnostic paths.
1. Identify the parties (payer, user, beneficiary), exchange of value, products, entities, events, processes and states. Mark confirmed facts and assumptions.
2. Classify independent characteristics: B2B/B2C/B2B2C/B2G, sales-led/self-service/partner-led, recurring/transaction/usage/commission/ads/license/project, single-/multi-sided market, physical/digital, usage frequency, stage.
3. Derive questions using GQM. In the absence of goals, propose goal hypotheses rather than assertions. Check BSC/Prism/Logic Model and applicable domains.
4. Select frameworks and explain why each applies or does not. Do not force every approach to generate new KPIs.
5. Apply patterns to entities and processes. Generate outcomes, drivers, constraints and diagnostic metrics. Link each measure to a question and a methodological source.
6. Deduplicate by entity, event, formula, window and population. Retain different definitions when the distinction is substantive. Do not replace an existing system without explanation.
7. Construct formula-based trees and a separate hypothesis graph. Validate units, additivity, partitions and the absence of calculation cycles.
8. Apply data rules. Check fields, join keys, grain, event time, history, duplicates, completeness, permissions and SLA. Do not calculate values without data.
9. Describe how to read metrics: what a change means, what to compare it with, where to drill down, alternative explanations and possible decisions.
10. Verify coverage of questions and processes; classify essential/diagnostic/optional metrics with justification. Provide a separate list of uncertainties. Do not create a dashboard unless requested.
## Coverage questions
Scale, trends, composition, demand, acquisition, conversion, value, retention, monetization, profitability, liquidity, resources, throughput, quality, constraints, concentration, risks, causal impact, forecast, trust in data. For every applicable question, provide a metric or a justified gap.

## Metric design refinement
Before steps 3–5, use frameworks/METRIC_DESIGN.md: define the decision and observable signal, check relevance and fitness for purpose, select denominators, intervals and comparisons, and assess gaming risks; identify missing data. Do not apply the full set of adoption KPIs to every product. After step 10, only if the user requests a dashboard, proceed to dashboard-design/METHODS.md and RUBRIC.md; first the semantic map, then visual design. Do not conflate metric-map validation with visual presentation validation.

# Visual selection — task and data first

Candidate 0.4-dashboard-methods. Source roles: Brehmer & Munzner (2013), Munzner (2015 copyright), ONS guidance, graphical perception, IBCS. The decision mapping below is UBMF's practical adaptation, not a verbatim source taxonomy or experimentally validated ranking of all charts. See [source registry](METHODS.md).

## 1. Abstract the question

Do not choose a chart from the metric name alone. Record the user operation, data input and output needed. Identify quantitative, ordered, nominal, temporal or spatial attributes, entity, grain, population, comparison and intended precision. Distinguish finding a known value, finding an unknown item, comparing several values and summarizing a set. For complex questions sequence simpler operations; distinguish the analytical goal from clicking or filtering (a means). This applies Brehmer & Munzner's why/how/what distinction.

## 2. Route to candidates

Choose the simplest candidate that directly expresses the primary relationship; use a secondary view if combining relationships reduces clarity. ONS distinguishes magnitude, deviation, ranking, time, distribution, geography, composition and correlation. Additional rows below are task-specific UBMF applications.

| Operation / expected answer | Prefer / consider | Prerequisite or rejection condition |
|---|---|---|
| Lookup current value | labeled number or compact table; add comparison/sparkline if status matters | exact unit, scope and date; sparkline not sufficient for exact historical lookup |
| Compare magnitudes or rank categories | sorted horizontal bars or common-scale dots; grouped bars for few series | meaningful ordering, common units; bars start at zero; too many categories use searchable table or relevant subset with exclusions |
| Time trend / change | line for continuous/ordered time series or stock; columns for discrete interval flows | meaningful time spacing, missing periods visible; do not connect unrelated categories or hide incomplete periods |
| Plan, baseline or prior deviation | deviation bars, paired dots, bullet chart for defined target; numeric delta | comparable periods/populations and genuine benchmark; distinguish percentage points and relative change |
| Composition / share | stacked bars when whole and components matter; 100% stack for shares; simple bars for precise comparison | mutually exclusive exhaustive parts, common denominator; do not stack overlapping distinct counts; pie only for simple meaningful whole with low precision need |
| Distribution / variability | histogram for continuous values, box plot or quantiles, individual dots for small samples | actual distribution or valid summary; bins, sample size and outlier semantics clear; cannot infer distribution from mean alone |
| Relationship | scatterplot with appropriate axes; small multiples by segment | paired observations at compatible grain; correlation is not causality; disclose confounding and sample limitations |
| Cohort retention / maturity | cohort matrix or aligned age-based curves | consistent cohort definition, observation window and mature denominator; distinguish unavailable future cells from zeros |
| Ordered progression / conversion | ordered bars with stage counts and conditional conversion, funnel when genuinely sequential | compatible cohort and observation window; unordered feature usage is not a funnel |
| Exact decomposition / contribution | waterfall or diverging bars; labeled parent-child details | verified additive relationship, compatible units; hypothesis edges cannot be shown as exact contributions |
| Geographic variation | map if spatial pattern is the question; bars for exact ranking | valid geographic join, appropriate normalization (rates for choropleth where relevant); no map merely because geography exists |
| Multivariate lookup / audit | sorted table, heatmap matrix for pattern plus labeled values | explain row/column meaning, scale and missingness; provide exact values where needed |

## 3. Resolve encoding and alternatives

Use perceptual accuracy appropriate to the task: position on a common scale and length for precise magnitude; hue for categorical identity, ordered luminance for ordered magnitude where justified. Prefer common units/scales for comparisons; if separate scales are needed, label clearly and do not invite misleading comparison. For distributions, make bin or quantile definitions available. Use consistent period and scenario notation for business comparisons; explicit uncertainty/coverage where material. Color must not be the only signal. Avoid unnecessary visual decoration, 3D distortion and unrelated dual axes. Apply [common methods](METHODS.md) for accessibility and context.

For each chosen view record a visual contract: ID, question IDs, metric IDs, operation, chart type or table/text, required fields/dimensions and grain, encodings (axes, marks, scales, color/ordering), comparison, units, label/tooltip, aggregation, missing/partial states, material alternative and why it is less suitable. Define expected answer, not a guessed factual takeaway; use conditional scenarios in TARGET. If none of the candidates expresses the question honestly, return to the map or record a permitted gap rather than rendering an attractive but meaningless chart.

## 4. Verify

Ask a reviewer to answer the question using the rendered view. Check correctness and findability against the appropriate fixture/source. Test edge cases that affect interpretation: no denominator, one category, missing time, partial cohort, different segment sizes, and filter changes where applicable. A chart may be correct but unhelpful for the actual question. See [acceptance](RUBRIC.md).

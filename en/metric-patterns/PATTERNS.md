# Generative patterns
Parameterize each pattern by entity, population, event, time, grain, unit, exclusions and analytical question.
- Count/Distinct: number of events/unique objects; deduplication; distinct counts are non-additive over time.
- Sum: sum of comparable quantities; currency, revenue recognition, returns.
- Stock/Flow: balance as of a date; inflows/outflows during a period; closing balance = opening balance + inflows − outflows ± adjustments.
- Ratio/proportion: A/B; null when B is zero; a proportion requires nested populations; aggregate ratios using the sums of their components.
- Transition: proportion of objects entering A and reaching B within window T; do not divide events from different cohorts.
- Frequency: number of repeat operations per object-time; exposure denominator.
- Duration: time between A and B; median/quantiles, censoring, business/calendar time.
- Retention: share of a mature starting cohort performing a return event in a specified interval; distinguish exact-day, rolling, bounded and survival measures.
- Growth: current/prior−1; undefined if prior is zero; seasonality, currency, comparability.
- Unit economics: revenue − relevant variable costs per unit; CAC for an aligned cohort and allocation; payback based on cumulative margin.
- Quality: successful/acceptable outcomes; define success in the domain context.
- Distribution: median, P10/P90/P95, histogram, dispersion; do not average percentiles.
- Deviation: actual − plan/forecast/baseline; percentages relative to an explicit denominator.
- Concentration: top-k share or HHI; comparable units.
- Incrementality: observed − estimated counterfactual; design, uncertainty, assumptions; before/after does not establish impact.
- Composite: normalization, direction, weights, missing-data policy, sensitivity, validation; do not declare a score objective truth.
- Forecast: horizon, baseline, backtest, interval, leakage checks.
## Process generator
For every process and stage: arrivals, completions, conversion, throughput, backlog/WIP, elapsed/active time, wait, cost per completion, success, failure reasons, rework, capacity/utilization, repeat, variance, SLA. Generate only applicable metrics. Map each stage's input, output, unit, resource and quality.

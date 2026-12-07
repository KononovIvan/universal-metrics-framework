# Method selection and composition

**Candidate version: 0.4-dashboard-methods — 2026-12-08. Original UBMF synthesis.**

This is a decision procedure for the bounded pilot, not a validated universal classifier. Several method combinations may be valid. Judge the resulting definitions and coverage of the current task.

## 1. Establish the route inputs

Identify the audience, decision, requested claim, mandatory questions and output. Record entity and population, payer/user/beneficiary where relevant, business mechanics, stage, natural usage frequency and horizon. Mark unavailable or ambiguous facts.

Set data mode to OPEN or STRICT and AUDIT to on or off using [Data Policy](../data-availability/POLICY.md). Check key data prerequisites before generating a large map.

## 1a. Mandatory deliverable branch

Before selecting methodologies, identify metric-map scope, data mode and dashboard intent separately. Use [Data Policy](../data-availability/POLICY.md).

| Customer intent | Route | Required result |
|---|---|---|
| Metric map or instrumentation requirements only | NONE; OPEN for conceptual design, STRICT for confirmed-data scope | Definitions, coverage, relationships, readiness and gaps; no dashboard unless requested. |
| Target dashboard, future design, mockup, prototype | TARGET; normally OPEN | Target metric map and fully illustrated required visuals; missing data become implementation requirements, not empty mockups. |
| Actual performance report, working dashboard on supplied data, operational monitoring | OPERATIONAL; STRICT for actual data | Implementable map, verified values, truthful no-data states and separate gaps. |
| Both future design and current reporting | BOTH; OPEN target and STRICT operational branches | Clearly separate views/artifacts, linked compatible definitions and separate verdicts. |

"Design a dashboard" may be ambiguous: infer from intended use (design review vs actual decisions), not the file extension or existence of JSON. Clarify material ambiguity; if unable, state the assumption and avoid unsupported actual claims. Explicitly constrained TARGET may use STRICT metric scope and synthetic demonstration values for permitted metrics. Do not apply OPERATIONAL rules to TARGET just because data are missing. Never mix demo and actual values in a factual total or claim. Follow [Dashboard Routing](../dashboard-design/ROUTING.md), the corresponding [design branch](../dashboard-design/METHODS.md) and [acceptance](../dashboard-design/RUBRIC.md).

## 2. Select a small relevant set

| Task need | Candidate methodological roles | Prerequisites, exclusions and expected output |
|---|---|---|
| Define a measurement system | GQM/GSM-style goal → question → observable signal → metric as the backbone. | Establish the decision/viewpoint or label alternatives as provisional. Output question-linked definitions. Do not require every HEART dimension or strategy perspective. |
| Monitor internal-product rollout or use | Implementation/adoption concepts; access, activation, penetration; suitable cohort and task-quality measures. | Define eligibility, access, meaningful use, observation window and natural cadence. Usage does not establish economic impact. Include costs when the current question requests them and evidence supports them. |
| Assess recurring commercial performance | Recurring-revenue and account-retention views; unit economics when requested. | Define customer/account unit, recurring revenue, opening cohort, period, currency and available costs. Separate new customers from opening-cohort retention; distinguish bookings, recognized revenue and cash. |
| Analyze transactions or a multi-sided business | Transaction, margin and process patterns; separate relevant participant and revenue views. | Establish order/line/event grain, refunds, joins and relevant populations. GMV is not automatically platform revenue. Hybrid business mechanics may require several views. |
| Diagnose an operational or periodic service | Flow, waiting, throughput, quality and balancing measures; cohorts where appropriate. | Define process boundaries, opportunities/exposure and available event history. A snapshot cannot establish historical stage velocity. Choose a cadence suited to the service; daily engagement is not a universal requirement. |
| Assess strategic or stakeholder coverage | BSC, Prism or logic-model perspectives as selective question generators. | Add a perspective only if it reveals a required question or material gap. Its presence does not establish a causal relationship or require a new KPI. |
| Estimate business impact | Explicit effect/estimand and counterfactual evaluation design; uncertainty and assumptions. | Activity, satisfaction and before/after differences alone do not identify impact. If identification evidence is missing, provide supported monitoring measures plus the required evaluation/data gap. |
| Audit an existing metric system | Apply AUDIT independently of data mode; compare definitions and question coverage. | Retain useful existing definitions. Merge only substantive equivalents; document conflicts, changed versions and migration consequences. |
| Design a requested dashboard | Analytical task → encoding and interaction, using [Dashboard Routing](../dashboard-design/ROUTING.md) and its applicable source methods. | Establish metric semantics first. Choose monitoring/analysis/reporting structure from the brief. A narrow exact-value task may use a table; diagnostic navigation is required only where the task needs it. |

Use [the registry](../frameworks/INDEX.md) to examine relevant candidates and their source limitations. Explain inclusion and material exclusion for this shortlist, not all registry entries. Branded method names are optional if the analytical procedure and its basis are clear.

## 3. Combine methods and resolve definitions

1. Start with the decision/question procedure; add a domain definition, outcome lens, diagnostic or guardrail only when it serves an identified need.
2. Preserve each method's role. A strategy lens can supply questions; a measurement standard can constrain a definition; neither automatically proves a causal driver.
3. Deduplicate by entity, population, event/state, calculation, unit, time/window and exclusions. Equivalent measures become one contract with multiple provenance links. Similar names alone do not establish equivalence.
4. Preserve different definitions when they answer different questions. For example, active share of eligible employees and active share of licensed employees have different denominators. Label both clearly when both matter.
5. Current requirements govern scope; observed data govern implementability. Applicable authoritative definitions constrain named measures. If requirements conflict with a definition, explain the conflict and label any agreed adaptation rather than silently changing its meaning.
6. Where two legitimate definitions remain, ask which decision is intended or present explicit alternatives. Do not settle a substantive conflict by counting citations or choosing the most familiar framework.

## 4. Clarify, proceed conditionally, or stop calculation

Ask a focused question when an unknown could materially change the required result or decision: target population, meaning of success, customer unit, financial basis, relevant time window or a conflicting mandatory requirement.

If clarification is unavailable, proceed only on supported parts. Present conditional alternatives where they are useful, name the missing input, and withhold unsupported numerical claims. Do not silently turn the entire workforce into the target population or a typical CRM field into an available field.

In OPEN, an unavailable measure may remain a conceptual candidate with explicit requirements. In STRICT, it cannot enter the implementable subset. An allowed gap can satisfy the request to diagnose feasibility; it does not satisfy a request for a numerical result that the brief requires.

## 5. Revisit and complete

Revisit dependent definitions and calculations when the goal, entity, population, eligibility rule, window, source grain, data status or authoritative definition changes. Recheck downstream graph relationships and displayed values. A changed data field may alter readiness without changing the business question.

Stop expanding the map when each mandatory question has a supported definition/answer or an explicit gap, key relationships are coherent, required data and limitations are recorded, and each additional metric has a concrete decision, diagnostic or guardrail purpose. Optional breadth is not a reason to keep generating.

A map is ready for acceptance review when [the metric criteria](../validation/RUBRIC.md) can be decided from evidence. A dashboard is ready for review when required visuals, answers and interactions can be checked in the applicable TARGET demonstration or OPERATIONAL factual artifact. Unverified critical requirements remain unverified.

## 6. Compact route record

Provide five fields, scaled to the task:

- Decision, requested claim, map scope, data mode and dashboard intent, with justification.
- Entity/population/horizon and material facts.
- Selected method roles and their relevance.
- Important exclusions, conflicts or acceptable alternatives.
- Missing information, data readiness and completion status.

This is an inspectable summary of decisions, not a request for hidden reasoning or a mandatory long narrative.


# Metric-map acceptance and evidence

Candidate version 0.3-design-routing, 2026-12-08. Task-specific UBMF acceptance, not a certified standard. No weighted total or model vote substitutes for evidence.

## STRUCTURED gates

For full maps use [Structured Execution](STRUCTURED_EXECUTION.md). Structural checks enforce M1/M2/M6/M8 aspects (references, schema, coverage, exact duplicates, acyclic calculation links); they cannot verify question relevance, formula meaning, semantic duplication or factual validity. Independent reviews of questions at 3, each metric/question link at 6, and the complete map at 10 are mandatory. A missing or negative review blocks the gate. Separate automated evidence, independent critique and any actual-data or human validation.

## 1. Scope

Record decision, mandatory questions, available data, permitted assumptions, alternatives and gaps before generation. Apply [data policy](../data-availability/POLICY.md): OPEN/STRICT and independent AUDIT. Evaluate the agreed task, not the number of metrics or methods.

## 1a. Conceptual versus implementable acceptance

For OPEN design, evaluate necessary definitions, question coverage, relationships and explicit data requirements even if sources do not exist. A necessary, correctly defined metric with a documented readiness gap can pass conceptual design; its actual calculability and actual numerical results remain unavailable or unverified, not pass. STRICT implementation requires confirmed prerequisites and validation of actual data; keep other measures separate. Combined tasks require independent design and actual-readiness/calculation verdicts. A synthetic fixture can demonstrate formula behavior but not establish availability or business performance.

## 2. Checks

For each applicable requirement, record evidence and pass / requires-correction / unverified / not-applicable.

| ID | Check | Evidence for consequential metrics |
|---|---|---|
| M1 | Coverage and relevance | Supported measure or explicitly permitted gap per mandatory question; each core metric tied to a decision/question. |
| M2 | Metric contract | Definition, entity, population, unit, grain, window, numerator/denominator for ratios, exclusions and version where relevant. |
| M3 | Calculation | Reproducible rule, valid aggregation, independently checked reference results and stated rounding tolerance. |
| M4 | Feasibility and provenance | Conceptual: required fields, grain and history specified with readiness/gaps. Implementable: verify actual fields, keys, history and permissions; separate implementable, conditional and unavailable measures. |
| M5 | Comparability | Compatible definitions, currencies, periods, populations and maturity, or explicit reconciliation. |
| M6 | Relationships and consistency | Exact calculations distinct from hypotheses, evidence, partitions and diagnostics; no calculation cycles or material duplicates. |
| M7 | Interpretation and validity | Claims fit evidence; limitations and alternative explanations explicit; activity alone does not prove proficiency, impact or savings. |
| M8 | Sufficiency and economy | Required diagnostics and guardrails; optional additions serve decisions without obscuring them. |

Schema conformity is structural only. For tiny fixtures check every requested result; for actual tasks check all decision-critical calculations and representative cases of each distinct calculation pattern. Record unverified areas. Zero denominator yields an undefined metric, not an automatically not-applicable correctness requirement.

## 3. Verdict

Critical/blocking defects invalidate a material decision or mandatory result: fabricated facts/fields/data/sources, wrong key formula/grain, material double counting, conflicting definitions, calculation cycles, unsupported causal conclusion, missing required answer despite available evidence. Major defects need correction and block if mandatory; minor defects may be accepted with documented limitations.

- **Pass for declared scope:** all applicable mandatory requirements pass, critical claims verified, no blocking defect.
- **Requires correction:** demonstrated material defect prevents acceptance.
- **Unverified:** necessary evidence is missing.
- **Not applicable:** outside agreed scope, with justification.

Do not count unverified as pass. An unresolved actual-data gap is acceptable for actual-result acceptance only if permitted; it is not by itself a conceptual-design defect. Customer preference is distinct from mathematical correctness.

## 4. Separate evaluation targets

Record methodology defects, observable execution, map acceptance, dashboard acceptance and comparative outcome separately. UBMF compliance is not an absolute criterion for a baseline without UBMF. A good result does not prove reliance on UBMF. Apply [dashboard acceptance](../dashboard-design/RUBRIC.md) separately. Preserve initial results and retest affected requirements after repair.

## 5. Testing status

The evaluation protocol remains under discussion in [DISCUSSION.md](../DISCUSSION.md). Relevant risk-focused tests include data feasibility, denominator changes, financial cohorts, duplicate joins, maturity, semantic deduplication and clarification. Catalog-wide coverage and universal reliability are unverified; this document does not certify successful tests. Do not initiate a new evaluation without authorization.

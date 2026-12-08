# Dashboard acceptance and evidence

Candidate version 0.4-dashboard-methods, 2026-12-08. UBMF synthesis based on [METHODS.md](METHODS.md) and [Metric Design](../frameworks/METRIC_DESIGN.md). Practical acceptance, not a published standard. Requirement-level evidence replaces weighted scores.

## Mandatory structured execution

Use [Structured Execution](../validation/STRUCTURED_EXECUTION.md) for all dashboard deliverables. Its gates 11–16 implement this branch; record dashboard-plan, views, layout, interactions, view coverage and canonical visual data. Render map/dashboard from the same records. Structural gates verify references and generated-output integrity, not visual meaning; stage 16 requires a fresh independent reviewer with rendered states and necessary evidence. Do not treat an HTML file or a structural pass as design acceptance.

## 1. Applicability

Record audience, decisions, deliverables, data mode, period, display constraints, mandatory questions and permitted gaps. Choose monitoring, analysis or reporting. An overview is mandatory only for rapid-status tasks; diagnostics only for agreed diagnostic needs. A narrow table may pass without drill-down or fixed KPI count. Historical requirements do not apply automatically.

Evidence levels: E0 description/thumbnail; E1 partial visible state; E2 complete relevant visible report; E3 rendered report with relevant data and interaction checks. These are evidence descriptions, not grades. A screenshot proves only its visible state.

## 1a. Branch-specific acceptance

Record TARGET or OPERATIONAL (separate verdicts for BOTH) and data mode before review. Apply these checks in addition to D1–D9.

| ID | TARGET | OPERATIONAL |
|---|---|---|
| B1 | Required questions have suitable visuals or presentations, including necessary uninstrumented metrics unless scope is explicitly restricted. | Required actual answers are supported by verified data or an explicitly permitted gap. |
| B2 | Required visualizations are populated in representative states using verified examples or labeled synthetic fixtures; empty placeholders alone fail the required prototype deliverable. | No synthetic observations in factual views; distinguish zero, missing, undefined and partial data. |
| B3 | Demo provenance is prominent; coherent values obey formulas, units, time, partitions and filters; no actual business claims or readiness upgrade. | Actual values reconcile with verified sources, definitions, filters, windows and aggregation; provenance and freshness checked. |
| B4 | Check design and interactions on representative demo scenarios; document data and instrumentation gaps. Missing real data alone is not a design defect. | Check actual-data states and functionality; report gaps; a mockup cannot establish readiness. |

For TARGET use independent reference answers from the declared demo fixture, not claims about real business performance. Report target-design acceptance and actual-data readiness separately. For OPERATIONAL use actual-source reference answers. If synthetic data are prohibited and real examples are insufficient, honor the restriction and mark affected required checks unverified or requires-correction. Unlabeled demo data, factual claims based on demo data, mixed factual/demo totals and missing required populated target visualizations without an agreed exception block the relevant acceptance.

## 2. Requirement checks

Freeze applicable checks and alternatives before comparative assessment; record status and specific evidence.

| ID | Check | Observable evidence |
|---|---|---|
| D1 | Answers | TARGET: correct demonstrable answer on declared fixture; OPERATIONAL: correct actual answer or permitted gap for each mandatory question. |
| D2 | Reconciliation | Values, definitions, units, populations, windows and comparisons match the checked map and calculations. |
| D3 | Context | Scope, comparisons, labels and filters clear; partial periods and undefined results distinguished. |
| D4 | Encoding | Scales, marks, ordering and labels fit comparisons; exact values available where needed; no material distortion. |
| D5 | Structure | Organization supports required tasks; overview and diagnostic paths when required. |
| D6 | Functionality | Required filters, navigation, drill-through/export work and preserve context; check changed and no-data states when applicable. |
| D7 | Accessibility | Evidence of applicable keyboard, focus, text alternatives, color independence and contrast requirements. |
| D8 | Interpretation | Conclusions remain within evidence; no unsupported causation or economic impact. |
| D9 | Economy | Irrelevant additions, duplication and unnecessary interactions do not obstruct decisions. |

Visual preference is separate. Record formula/data defects against [metric-map acceptance](../validation/RUBRIC.md) too.

## 2a. Design-route evidence

Use [Dashboard Routing](ROUTING.md), [Visual Selection](VISUAL_SELECTION.md) and [Composition](COMPOSITION.md). Inspect a trace from each mandatory question to its visual(s) or explicitly permitted gap, and from each substantive visual to its question or supporting purpose. Check selected chart against operation/data and material alternatives; verify placement, adjacency, prominence and reading order against the section purpose. For each required diagnostic path or interaction inspect the next question, scope, recalculation and recovery. Mark missing trace or unsupported required design decisions separately from arithmetic defects. A visual with no question/supporting purpose fails D9 if it obstructs the task; an inaccessible mandatory answer fails D1/D5. If a required choice cannot be inspected, mark it unverified, not pass. Keep review proportional to the deliverable; do not force all patterns, interactions or a fixed number of charts.

## 3. Task-based inspection

1. Establish expected answers independently from the declared demo fixture (TARGET) or verified actual data (OPERATIONAL), using agreed definitions.
2. Give a reader the rendered report and tasks without the key. Record answers, locations, interactions and missing answers.
3. Freeze responses, then compare to key; do not credit outside knowledge.
4. Inspect required rendered states and reconcile values; source code alone cannot establish behavior.
5. If the actual customer participates, record observed success, confusion and preference; measure time only if actually observed and apply time gates only if agreed beforehand.

Model reader checks do not constitute human usability tests. If the reader has seen the key, use a fresh reader or leave findability unverified. Choose questions from current task; do not impose adoption questions on financial or operational reports.

## 4. Defects and acceptance

Blocking defects include incorrect critical values/denominators, fabrication, double counting, unsupported causality, missing required answers, misleading encoding or failed required functionality. Missing evidence is unverified, not a proven defect. An actual-data gap is acceptable for operational acceptance only when permitted; missing real data alone is not a target design defect. Apply B1–B4.

- **Pass for declared scope:** all applicable mandatory requirements pass, critical claims verified, no blocking defect.
- **Requires correction:** demonstrated material defect prevents acceptance.
- **Unverified:** mandatory evidence is missing.
- **Not applicable:** outside scope, with reason.

Unavailable inspection is not a reason to mark a required check not-applicable. Map and dashboard verdicts are separate; one cannot compensate for blocking defects in the other.

## 5. Audit record

Record artifact version/path, requirement ID, applicability, evidence, status, severity, correction and limits. Preserve initial output, distinguish initial from corrected acceptance, retest affected requirements. No aggregate quality score or claim of full usability, WCAG conformance or universal reliability from limited inspection. See [DISCUSSION.md](../DISCUSSION.md) for evaluation proposals; do not start an experiment by ordinary use.

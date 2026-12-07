# Dashboard acceptance and evidence

Candidate version 0.2-integrated, 2026-12-08. UBMF synthesis based on [METHODS.md](METHODS.md) and [Metric Design](../frameworks/METRIC_DESIGN.md). Practical acceptance, not a published standard. Requirement-level evidence replaces weighted scores.

## 1. Applicability

Record audience, decisions, deliverables, data mode, period, display constraints, mandatory questions and permitted gaps. Choose monitoring, analysis or reporting. An overview is mandatory only for rapid-status tasks; diagnostics only for agreed diagnostic needs. A narrow table may pass without drill-down or fixed KPI count. Historical requirements do not apply automatically.

Evidence levels: E0 description/thumbnail; E1 partial visible state; E2 complete relevant visible report; E3 rendered report with relevant data and interaction checks. These are evidence descriptions, not grades. A screenshot proves only its visible state.

## 2. Requirement checks

Freeze applicable checks and alternatives before comparative assessment; record status and specific evidence.

| ID | Check | Observable evidence |
|---|---|---|
| D1 | Answers | Correct retrievable answer or explicitly permitted gap for every mandatory question. |
| D2 | Reconciliation | Values, definitions, units, populations, windows and comparisons match the checked map and calculations. |
| D3 | Context | Scope, comparisons, labels and filters clear; partial periods and undefined results distinguished. |
| D4 | Encoding | Scales, marks, ordering and labels fit comparisons; exact values available where needed; no material distortion. |
| D5 | Structure | Organization supports required tasks; overview and diagnostic paths when required. |
| D6 | Functionality | Required filters, navigation, drill-through/export work and preserve context; check changed and no-data states when applicable. |
| D7 | Accessibility | Evidence of applicable keyboard, focus, text alternatives, color independence and contrast requirements. |
| D8 | Interpretation | Conclusions remain within evidence; no unsupported causation or economic impact. |
| D9 | Economy | Irrelevant additions, duplication and unnecessary interactions do not obstruct decisions. |

Visual preference is separate. Record formula/data defects against [metric-map acceptance](../validation/RUBRIC.md) too.

## 3. Task-based inspection

1. Establish expected answers independently from source data and agreed definitions.
2. Give a reader the rendered report and tasks without the key. Record answers, locations, interactions and missing answers.
3. Freeze responses, then compare to key; do not credit outside knowledge.
4. Inspect required rendered states and reconcile values; source code alone cannot establish behavior.
5. If the actual customer participates, record observed success, confusion and preference; measure time only if actually observed and apply time gates only if agreed beforehand.

Model reader checks do not constitute human usability tests. If the reader has seen the key, use a fresh reader or leave findability unverified. Choose questions from current task; do not impose adoption questions on financial or operational reports.

## 4. Defects and acceptance

Blocking defects include incorrect critical values/denominators, fabrication, double counting, unsupported causality, missing required answers, misleading encoding or failed required functionality. Missing evidence is unverified, not a proven defect. A data gap is acceptable only when permitted.

- **Pass for declared scope:** all applicable mandatory requirements pass, critical claims verified, no blocking defect.
- **Requires correction:** demonstrated material defect prevents acceptance.
- **Unverified:** mandatory evidence is missing.
- **Not applicable:** outside scope, with reason.

Unavailable inspection is not a reason to mark a required check not-applicable. Map and dashboard verdicts are separate; one cannot compensate for blocking defects in the other.

## 5. Audit record

Record artifact version/path, requirement ID, applicability, evidence, status, severity, correction and limits. Preserve initial output, distinguish initial from corrected acceptance, retest affected requirements. No aggregate quality score or claim of full usability, WCAG conformance or universal reliability from limited inspection. See [DISCUSSION.md](../DISCUSSION.md) for evaluation proposals; do not start an experiment by ordinary use.

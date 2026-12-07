# Dashboard quality audit — v0.1, 2026-12-07
UBMF working methodology based on METHODS.md and METRIC_DESIGN.md. The weights, thresholds and tasks below are researcher-defined decisions, NOT a published standard or expert certification. Calibration and independent testing are required.

## 1. Classification before assessment
Purpose: monitoring / analysis / reporting; role and decisions; object, stage, available population and natural usage period. Example profiles for internal digital products: A — rollout; B — mature usage/engagement; C — feature rollout or retention (a narrow profile, not a substitute for A). For other products derive questions from the metric map; do not impose profiles A–C.
Evidence: E0 description/thumbnail, E1 visible partial screen, E2 complete relevant report and its visible labels, E3 report + interactive/data audit. Record exact URL/path, date, page, visible evidence and unknowns. Do not assign full scores at E0/E1. Independent assessment is separate.

## 2. Blocking criteria
- The complete report for the stated profile is unavailable for inspection → pending, audit incomplete.
- Material false comparisons, inconsistent definitions, misleading charts or incorrect denominators → reject/repair; unknown data → unverified, do not assert defects without evidence.
- The dashboard does not answer the main profile question (A — rollout progress and penetration; B — current usage and retention) → fails the profile audit. For adoption/usage, do not substitute a technical/financial/ROI report for usage analysis.
- No quick overview with meaningful context, or no logical path to the required diagnostics → fails the whole-report audit; an individual component may still be useful.
- Do not present a concept or static screenshot as a verified working report; data, implementation and interactivity are checked separately.

## 3. Six quality dimensions
Score each dimension: 0=does not satisfy, 1=weak, 2=partial, 3=good, 4=strong. NA=not applicable (justify), U=unverified (do not replace with zero). Assign scores of 3/4 only with observable evidence. Evaluate the complete relevant dashboard, not a promotional card.
- Q1 Diagnostic value, 25: 0 no answers to profile questions; 2 status partly readable, limited localization; 4 status, change, segment/stage and path to hypotheses/actions are clear. A dashboard need not prove causation.
- Q2 Overview, 20: 0 no overview; 2 key numbers visible but incomplete context; 4 principal states, deviations and context accessible without scrolling/clicks. Test with target users, not subjective beauty.
- Q3 Metric system, 20: 0 disconnected vanity counts; 2 some required questions covered; 4 necessary profile coverage, metric roles, correct definitions/denominators and no duplication. Verify that metrics correspond to actual behavior.
- Q4 Context/comparability, 15: 0 absolute numbers without base/period; 2 some trends/comparisons; 4 aligned windows, denominators, baseline/target when available, relevant groups/cohorts, visible freshness and caveats.
- Q5 Information architecture, 10: 0 arbitrary layout; 2 grouping without coherent navigation; 4 overview→decomposition→diagnosis, navigation/filters and relationships between sections. For a static mockup check visible structure; interactivity is U.
- Q6 Visual encoding, 10: 0 misleading/unreadable; 2 mostly correct charts with noticeable noise; 4 charts suited to tasks, clear scales, labels, ordering, colors, density and contrast. Check at the target display size.

Formula when all applicable dimensions have been verified: sum(weight × score/4) / sum(applicable weights) × 100. Do not rank if any important Q1–Q4 dimension is U or a gate has failed. Preliminary acceptance rule (not validated): all gates, Q1–Q4 ≥3, Q5–Q6 ≥2, total ≥80. A static screenshot yields only a heuristic result, not demonstrated usability. U in other dimensions means provisional, not a final score.

## 4. Reproducible task-based test (separate from heuristics)
Before showing the dashboard, determine correct answers from source data/documentation, audience and scenarios; if the report does not contain an answer, record the gap rather than inventing one. Tasks for profile A:
1) where is rollout now: reached/target population, distinction from access;
2) speed/direction of change over comparable periods, new activations;
3) do new users become regular users: mature cohort/repeat usage and frequency;
4) which team is lagging, accounting for population, stage and composition;
5) at which transition does the loss occur, and which segment should be checked next.
For B, replace rollout with questions about active base, lifecycle/growth accounting, retention, frequency, feature/task quality. For C, test only the stated narrow profile.
Record accuracy, time, incorrect conclusions, unnecessary interactions, confidence/comments. Working hypothesis: overview in 5–10 seconds; not an ISO/Few norm, do not use without measurement and context. Agree on time and accuracy thresholds in advance and calibrate with users. Do not simulate actual user tests.
Data control cases: changing denominator, small N, incomplete period, different intervals, overlapping distinct counts, different team sizes, cohort censoring. Do not present correlations as causes. Accessibility checks: applicable WCAG criteria, keyboard/focus/color/contrast/text alternatives; some are U for screenshots.

## 5. Separate assessment axes and result
- Fit: profile, audience, stage and domain applicability.
- Reproducibility: data provenance, versions of definitions and source report, confirmed execution, correspondence between visualization and data.
- Evidence: completeness of inspection, calculation checks, task test results and independent assessment where available.
- Verdict: fails / requires corrections / partially verified / passes working criteria. Acceptance requires review of the complete report, blocking criteria and scoring. Do not promise a quality guarantee.
- Audit record: report version, profile, observable evidence for Q1–Q6, blocking criteria, unknowns, verdict, artifacts and next step. Repeat the audit after corrections.

## 6. Calibration
The scale is original and has not undergone independent validation. Calibrate on practically designed reports and user tasks, record evidence and unknowns; do not declare user tests completed without actual testing.

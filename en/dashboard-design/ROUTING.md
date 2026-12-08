# Dashboard method routing

Candidate 0.4-dashboard-methods — 2026-12-08. Source-based integration; the routing procedure is UBMF's orchestration of existing methods, not a newly validated visualization theory.

## Mandatory structured execution

Use [Structured Execution](../validation/STRUCTURED_EXECUTION.md) for all dashboard deliverables. Its gates 11–16 implement this branch; record dashboard-plan, views, layout, interactions, view coverage and canonical visual data. Render map/dashboard from the same records. Structural gates verify references and generated-output integrity, not visual meaning; stage 16 requires a fresh independent reviewer with rendered states and necessary evidence. Do not treat an HTML file or a structural pass as design acceptance.

## Entry and exit

Use only when a dashboard is requested. Begin with the reviewed metric map, mandatory question IDs, decision/audience, usage cadence, device/display, available dimensions, data mode and TARGET/OPERATIONAL/BOTH. Preserve the [data rules and design branch](METHODS.md). The dashboard route does not replace metric selection; if a visual needs an undefined metric or incompatible grain, return to the metric map and revalidate affected definitions.

## Select methods by their role

| Route | When needed | Existing method and expected output |
|---|---|---|
| V1 Task and data abstraction | Every substantive visual | Brehmer & Munzner task typology; Munzner What/Why/How and Nested Model (DD02, DD12, DD13): analytical operation, data structure, input and expected answer. |
| V2 Visual encoding | Every substantive visual | ONS chart guidance (DD07), graphical perception (DD06), Munzner (DD13): justified encoding and alternative. Use [visual selection](VISUAL_SELECTION.md). |
| V3 Dashboard composition | Multiple related views or pages | Bach et al. Dashboard Design Patterns (DD04): layout, screen space, page structure and grouping. Use [composition](COMPOSITION.md). |
| V4 Monitoring and salience | Rapid operational situation assessment | Few (DD01): prominent decision-critical status, comparisons, timely overview and path to response. Do not impose screenfit on all analytical reports. |
| V5 Business comparison and notation | Plan/actual, variance, period or comparable segment presentation | IBCS (DD05): semantic notation, integrity, consistent scales, economical structure. Apply appropriate guidance; do not assert IBCS certification. |
| V6 Guided exploration | Diagnostic, filtering, exploration, multi-step inquiry | Setlur et al. (DD14), Shneiderman (DD03), Bach et al. (DD04): entry, context, refinement, recovery and return to overview. Use [composition](COMPOSITION.md). |
| V7 Evaluation and accessibility | Every deliverable; scope according to actual requirements | Nested Model (DD02), WCAG (DD09), usability (DD08), task evaluation (DD11): [acceptance](RUBRIC.md) with evidence. |

Sources and review limits: [METHODS.md](METHODS.md). These roles are complementary, not a voting system; select only the applicable routes. Monitoring, analysis and reporting are purpose profiles, independent of TARGET/OPERATIONAL. Resolve conflicts by the user's actual task and semantic integrity (e.g., use a detailed diagnostic page rather than compressing it into an unreadable monitoring screen). If a comparison is not defined, revisit the metric map rather than inventing it.

## Executable design sequence (UBMF integration)

1. Frame: establish required questions, audience decisions, purpose profile, scope and data branch. Output a question register with priority and intended answer.
2. Abstract: for each question specify operation (lookup, compare, rank, trend, distribution, relation, composition, transition, etc.), data type/grain, population, comparison and expected answer. Split complex questions into dependent operations when needed.
3. Specify visuals: use [visual selection](VISUAL_SELECTION.md) to choose and justify a visual or non-chart presentation for each operation. Assign stable visual IDs; retain alternatives only when material. One visual may answer multiple questions; a metric need not have its own chart.
4. Compose: use [composition](COMPOSITION.md) to build question-driven sections, page hierarchy, reading order, placement and emphasis. Choose monitoring overview or exploration structure only as needed. Record section purpose and visual IDs.
5. Connect: specify interaction contracts and diagnostic paths where useful; test shared filters, scope, selection, reset, no-data and return path. For a static deliverable document the equivalent reading path.
6. Plan coverage before rendering: verify every mandatory question has a retrievable answer or permitted gap, every visual has a question or documented supporting purpose, and every transition has a meaningful next question. Remove redundant views unless repetition supports a distinct operation.
7. Implement using the selected TARGET/OPERATIONAL branch in [Methods](METHODS.md); keep synthetic and actual data separate. Render the intended display states, not just HTML source.
8. Inspect and revise using [Acceptance](RUBRIC.md). Check the question-to-visual trace, layout, visual encodings, calculations and relevant interaction states. Fix defects at their originating level; return to the map if needed. Stop once mandatory scope passes or unresolved limitations are explicitly reported.

## Inspectable decision record

Scale to task; for a full dashboard retain: question ID / decision / intended answer → operation and data shape → metric IDs → visual ID / selected encoding and comparison → section / position and priority → interaction or reading path → selected source role and material rejected alternative → validation evidence/status. Also record section-level purpose, layout pattern and rationale, and coverage gaps. This is an auditable record of design decisions, not a request for private reasoning. Keep a concise trace even if a separate decision-log deliverable is not requested.

A worked example: for "Which teams have weak adoption and why?", use comparable active penetration with explicit eligible denominator and a sorted bar/dot chart; show the numerator and denominator in detail. Link a selected team to its coverage, activation and repeat-use diagnostics with matched scope. Do not label these associations causal without evidence. Place the overview before the selected team's detail for monitoring; a dedicated comparison page may be better for analysis. Use a suitable alternate for small populations/privacy or non-comparable cohorts. This is a design illustration, not a canonical dashboard template.

# START HERE — UBMF
Version 0.1, 2026-12-07. Objective: construct a metric map for any business, not a dashboard. The repository is the source of truth.
## Agent workflow
1. Read README, core/ONTOLOGY.md, generation/PROTOCOL.md and data-availability/POLICY.md.
2. Select applicable methodologies using frameworks/INDEX.md; use metric-patterns/PATTERNS.md and metric-catalog/DOMAINS.md.
3. Formalize the business, questions, metrics, graph, specifications (schemas/metric.schema.json), diagnostic paths and data validation.
4. Check validation/RUBRIC.md and compare examples/B2B_EDTECH.md.
5. For research tasks, read research/COVERAGE_AUDIT.md and CHECKPOINT.md. Resume from the outstanding item. Check primary sources, do not declare candidates verified prematurely, and do not confuse standards with the UBMF synthesis.
6. Save substantive findings and limitations in Git; update CHECKPOINT.md after each batch. Do not judge completion by file count.
## User requirements
Cover all substantial established practices in product, marketing, commercial, financial and operational analytics. Provide detailed generation rules, formulas, interpretation, diagnostic paths, sources and limitations. In strict data mode, do not assume unlisted sources. Without that restriction, produce a conceptual map with assumptions marked explicitly.

## Mandatory checkpoint protocol for all work
- Before each task, read CHECKPOINT.md and record the objective, original request (or link to the saved brief), acceptance criteria, status and next step. Maintain a separate CHECKPOINT.md for each workstream, with a pointer and status in the top-level checkpoint.
- After every substantive intermediate step (search, source verification, rejection, download, artifact creation/verification, error or change of decision), save the results in Git and update the checkpoint. Do not defer recording until the entire task is complete or until responding to the user.
- Each checkpoint must include the date, completed work, verified and unverified facts, artifact links/paths, limitations, outstanding tasks and a concrete next action. Do not present intentions as completed work. If blocked, record the blocker and how to resume.
- Before ending each work session, verify that changes are actually saved in the repository and another agent can continue without chat history. If saving is unavailable, tell the user explicitly.
- For dashboard design on separate request: first the metric map, then dashboard-design/METHODS.md and RUBRIC.md.
## Active workstream
Read the top-level CHECKPOINT.md first. For research into the general metrics knowledge base: research/CHECKPOINT.md → frameworks/INDEX.md → frameworks/METRIC_DESIGN.md → research/COVERAGE_AUDIT.md. UBMF's primary objective is a metric map. Dashboard design remains a methodological module for designing and evaluating our own reports.
Searching for and cataloging third-party benchmark dashboards was discontinued by the user's explicit decision on 2026-12-07. Do not resume this workstream without a new explicit request.

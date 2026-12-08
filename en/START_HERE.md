# START HERE — UBMF

**Candidate version: 0.5-structured-execution — 2026-12-08.**

Use UBMF to answer the current customer's measurement questions. Scale the output to the task: a short calculation or routing question does not require a complete enterprise metric map. A dashboard is a separate, optional deliverable.

## Required execution mode

For a full metric map or any requested dashboard, use STRUCTURED execution. Before proceeding, read [Structured Execution](validation/STRUCTURED_EXECUTION.md), download its released execution package, verify Python and isolated independent reviewer capability, and create the stage artifacts. Each stage is gated by the script; stages 3, 6, 10 and 16 additionally require a fresh independent semantic reviewer. Do not skip or simulate those gates. Stop and report incomplete if required execution capabilities are absent. Use LIGHTWEIGHT for narrow tasks unless the brief requires STRUCTURED. This mode is independent of OPEN/STRICT, AUDIT and TARGET/OPERATIONAL.

## Ordinary analytical use

1. Establish the decision, audience, mandatory questions, requested deliverables and constraints. Distinguish facts from assumptions.
2. Read [the ontology](core/ONTOLOGY.md), [routing rules](routing/ROUTING.md), [generation protocol](generation/PROTOCOL.md), and [data policy](data-availability/POLICY.md). Before selecting metrics, record map scope, data mode (OPEN/STRICT), dashboard intent (NONE/TARGET/OPERATIONAL/BOTH) and independent AUDIT using the routing and data policy criteria. A data attachment alone does not determine mode.
3. Use [Metric Design](frameworks/METRIC_DESIGN.md) and only the relevant shortlist from [the registry](frameworks/INDEX.md). Consult the selected entries and relevant source guidance, respecting verification limits. Add patterns and domain candidates where they answer an actual question.
4. Produce the required definitions, calculations, relationships and gaps. For STRUCTURED, record stage decisions and their rationales in canonical artifacts and notes, with ID-based trace and a distinct justification for each metric/question link; for LIGHTWEIGHT provide a proportionate concise decision record. Do not produce a transcript of private reasoning.
5. Check [metric-map acceptance](validation/RUBRIC.md). Separate conceptual design acceptance from actual-data readiness and factual calculation acceptance.
6. If a dashboard was requested, follow [Dashboard Routing](dashboard-design/ROUTING.md) from the reviewed metric map: abstract questions, select visuals, compose and connect them, then render and validate. Use [Dashboard Methods](dashboard-design/METHODS.md) and [Dashboard Acceptance](dashboard-design/RUBRIC.md). Follow the explicit TARGET or OPERATIONAL branch. TARGET requires populated representative visuals, using labeled coherent demo data if needed unless prohibited by the brief. OPERATIONAL uses verified actual values and truthful missing-data states. BOTH requires separate views and verdicts.

No Git access, checkpoint file or repository modification is required to use the guide. Keep a short task record: brief, guide version, data, route, output, checks and unresolved issues. If required sources or files cannot be read, state the limitation; do not claim to have applied them.

## Scope and precedence

The current user brief determines scope and deliverables. Available evidence limits calculations and claims. Source-specific definitions must retain their meaning or be clearly labeled as adaptations. Registry entries and examples supply candidates, not mandatory KPI lists. Historical customer requirements are not requirements for a new customer. Apply [clarification and conflict rules](routing/ROUTING.md) rather than silently guessing. A conceptual map may identify unavailable measures. Only validated, supported measures enter the implementable subset; source-system names do not confirm fields or history.

## Evaluation or repository maintenance

For changes to UBMF itself, read [MAINTAINING.md](MAINTAINING.md). The evaluation design is still under discussion in [DISCUSSION.md](DISCUSSION.md); no new evaluation is authorized by ordinary use. Do not consult hidden test keys or historical test results during an assessed generation. The search for third-party benchmark dashboards remains closed unless explicitly reopened by the user.

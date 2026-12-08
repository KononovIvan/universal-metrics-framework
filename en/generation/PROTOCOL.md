# Generation protocol

**Candidate version: 0.5-structured-execution — 2026-12-08.**

For STRUCTURED, the [execution contract](../validation/STRUCTURED_EXECUTION.md) is mandatory: use the stage-specific schemas, seal each stage, obtain independent review at 3, 6, 10 (and dashboard 16), and revisit the owning stage on failure. The question registry is sealed before metric selection; question–metric links carry separate justifications. The execution contract owns file formats, gate commands and return actions. LIGHTWEIGHT follows this methodology proportionately without mandatory artifacts.

Inputs: business description, decisions/questions, existing metrics, available data, OPEN or STRICT data mode, independent AUDIT switch, requested output and constraints.

For a full metric-map task, outputs are a concise business profile and routing record, question register, metric definitions, relevant typed relationships, coverage/readiness matrix and required diagnostics. For a narrow question, provide only the relevant outputs.

| Stage | Action | Completion evidence | Gate (STRUCTURED) |
|---|---|---|---|
| 1. Frame | Identify audience, decision, payer/user/beneficiary, value exchange, entities, events and states. | Facts and assumptions are separated; mandatory questions and deliverables are explicit. | 1: validate |
| 2. Characterize | Record business mechanics, relevant market sides, natural frequency and stage. Select map scope, data mode, dashboard intent and AUDIT independently using routing criteria. | Record relevant context, preliminary data prerequisites and branch rationale. | 2: validate |
| 3. Define questions | Use [Metric Design](../frameworks/METRIC_DESIGN.md) to connect decisions to questions and observable signals. | Each required question has a clear intended quantity or a named ambiguity. Unknown goals remain hypotheses. | 3: validate + independent review |
| 4. Route | Apply [Routing and Composition](../routing/ROUTING.md); consult the relevant registry shortlist. | Selected method roles, prerequisites, alternatives and important exclusions are briefly justified. | 4: validate |
| 5. Specify | Apply suitable patterns to entities/processes; define required outcomes, diagnostics and guardrails. | Each included measure has a question, operational definition and appropriate source/derivation. Optional metrics have a stated purpose. | 5: validate |
| 6. Reconcile | Deduplicate equivalent contracts; resolve or explicitly preserve conflicting definitions. In AUDIT, retain useful existing measures. | No material duplicate or unexplained replacement remains; differing populations/windows are not merged. | 6: validate + independent review |
| 7. Relate | Add calculation, partition, hypothesis, evidence, diagnostic and other applicable edge types. | Exact relationships have compatible units/windows, justified additivity and no calculation cycles; hypotheses remain labeled. | 7: validate |
| 8. Verify data | Check fields, keys, grain, time/history, duplicates, completeness, permissions and required freshness. | Calculable, conditional and unavailable measures are distinguished; no unsupported actual values are produced; demo fixtures do not change readiness. | 8: validate |
| 9. Interpret | Explain comparisons, preferred direction or tradeoffs, limitations and necessary diagnostics. | Claims match evidence; plausible alternative explanations are not presented as proven causes. | 9: validate |
| 10. Review | Apply [metric acceptance](../validation/RUBRIC.md) to required questions and material calculations. | Evidence and gaps support separate acceptance decisions; unresolved critical requirements prevent a pass. | 10: validate + independent review |

Use [Data Policy](../data-availability/POLICY.md) throughout, not only at stage 8. When a material assumption changes, revisit affected earlier stages and dependent outputs as specified in the routing guide.

## Map scope and data readiness

For OPEN conceptual design, derive metrics and relationships from business questions before restricting by existing fields. Specify each material definition, formula, question link and input requirements; record readiness separately. Missing data do not remove necessary target metrics. For STRICT implementation, select confirmed feasible measures, validate records before actual calculations, and report unavailable or conditional measures separately. Combined tasks produce linked target and implementable views with shared IDs, not a target map silently truncated by current data.

## Coverage and stopping

Use these as prompts for relevance, not as mandatory dashboard sections: scale, trends, composition, demand, acquisition, conversion, value, retention, monetization, profitability, liquidity, resources, throughput, quality, constraints, concentration, risk, causal impact, forecast and data trust.

For each question that is actually required, provide a supported measure or a justified gap. Classify included metrics as essential, diagnostic or optional. Stop when mandatory questions are covered to the agreed level and further metrics would not add a concrete decision, diagnostic or guardrail benefit.

## Optional dashboard branch

Only on request, continue from the reviewed metric definitions to [Dashboard Methods](../dashboard-design/METHODS.md) and [Dashboard Acceptance](../dashboard-design/RUBRIC.md). Execute the eight-stage [Dashboard Routing](../dashboard-design/ROUTING.md) procedure; preserve question-to-visual trace and design decisions, then verify the rendered result. For TARGET render populated representative visuals and demo interactions from target definitions; for OPERATIONAL reconcile actual values and truthful missing-data states with the implementable map. For BOTH separate artifacts/views and verdicts. Apply branch-specific dashboard acceptance separately from map acceptance.

An incomplete or erroneous map can be developed further, but do not present its dashboard as verified merely because the HTML renders.


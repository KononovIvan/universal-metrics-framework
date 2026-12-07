# Generation protocol

**Candidate version: 0.2-pilot.1 — 2026-12-08.**

Inputs: business description, decisions/questions, existing metrics, available data, OPEN or STRICT data mode, independent AUDIT switch, requested output and constraints.

For a full metric-map task, outputs are a concise business profile and routing record, question register, metric definitions, relevant typed relationships, coverage/readiness matrix and required diagnostics. For a narrow question, provide only the relevant outputs.

| Stage | Action | Completion evidence |
|---|---|---|
| 1. Frame | Identify audience, decision, payer/user/beneficiary, value exchange, entities, events and states. | Facts and assumptions are separated; mandatory questions and deliverables are explicit. |
| 2. Characterize | Record business mechanics, relevant market sides, natural frequency and stage. Set data mode and AUDIT independently. | Relevant context and preliminary data prerequisites are known or flagged. |
| 3. Define questions | Use [Metric Design](../frameworks/METRIC_DESIGN.md) to connect decisions to questions and observable signals. | Each required question has a clear intended quantity or a named ambiguity. Unknown goals remain hypotheses. |
| 4. Route | Apply [Routing and Composition](../routing/ROUTING.md); consult the relevant registry shortlist. | Selected method roles, prerequisites, alternatives and important exclusions are briefly justified. |
| 5. Specify | Apply suitable patterns to entities/processes; define required outcomes, diagnostics and guardrails. | Each included measure has a question, operational definition and appropriate source/derivation. Optional metrics have a stated purpose. |
| 6. Reconcile | Deduplicate equivalent contracts; resolve or explicitly preserve conflicting definitions. In AUDIT, retain useful existing measures. | No material duplicate or unexplained replacement remains; differing populations/windows are not merged. |
| 7. Relate | Add calculation, partition, hypothesis, evidence, diagnostic and other applicable edge types. | Exact relationships have compatible units/windows, justified additivity and no calculation cycles; hypotheses remain labeled. |
| 8. Verify data | Check fields, keys, grain, time/history, duplicates, completeness, permissions and required freshness. | Calculable, conditional and unavailable measures are distinguished; no unsupported values are produced. |
| 9. Interpret | Explain comparisons, preferred direction or tradeoffs, limitations and necessary diagnostics. | Claims match evidence; plausible alternative explanations are not presented as proven causes. |
| 10. Review | Apply [metric acceptance](../validation/RUBRIC.md) to required questions and material calculations. | Evidence and gaps support separate acceptance decisions; unresolved critical requirements prevent a pass. |

Use [Data Policy](../data-availability/POLICY.md) throughout, not only at stage 8. When a material assumption changes, revisit affected earlier stages and dependent outputs as specified in the routing guide.

## Coverage and stopping

Use these as prompts for relevance, not as mandatory dashboard sections: scale, trends, composition, demand, acquisition, conversion, value, retention, monetization, profitability, liquidity, resources, throughput, quality, constraints, concentration, risk, causal impact, forecast and data trust.

For each question that is actually required, provide a supported measure or a justified gap. Classify included metrics as essential, diagnostic or optional. Stop when mandatory questions are covered to the agreed level and further metrics would not add a concrete decision, diagnostic or guardrail benefit.

## Optional dashboard branch

Only on request, continue from the reviewed metric definitions to [Dashboard Methods](../dashboard-design/METHODS.md) and [Dashboard Acceptance](../dashboard-design/RUBRIC.md). Choose layout, comparisons and interactions from the current task. Confirm displayed calculations and working states separately from metric-map acceptance.

An incomplete or erroneous map can be developed further, but do not present its dashboard as verified merely because the HTML renders.


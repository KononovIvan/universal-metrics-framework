# Data policy and audit switch

**Candidate version: 0.3-design-routing — 2026-12-08.**

Use two independent settings:

- **Data mode:** OPEN or STRICT. Choose using the criteria below. Explicitly supplied restrictions take precedence.
- **AUDIT:** off or on. Enable it when assessing an existing metric system. AUDIT is not a third data mode.

## Data modes

**OPEN:** construct the conceptual map required by the task. Typical data may be discussed only as explicit assumptions or future requirements. Unknown readiness does not authorize fabricated records or calculated values.

**STRICT:** use only the sources, fields and relevant history supplied or explicitly confirmed for this task. A source-system name does not prove particular fields exist. Unavailable measures may be listed as gaps or future candidates; they cannot enter the implementable subset.

Both modes prohibit fabricating facts, actual observations, sources, agreed targets or actual results. Clearly labeled synthetic demonstrations are not factual evidence.

## Choosing the data mode

Choose by the requested purpose, not whether a data file is attached. Record the choice and its basis in the brief.

- OPEN: target measurement design, conceptual metric map, future analytics, instrumentation requirements or target dashboard not explicitly restricted to existing data. First select necessary metrics for business questions, then assess readiness. Retain unavailable necessary metrics with definitions and data requirements.
- STRICT: factual performance analysis, actual calculations, an implementable map restricted to confirmed inputs, or an operational dashboard. Missing prerequisites are separate gaps, not implementable measures.
- Combined design and feasibility/current performance: OPEN for target design, STRICT for present-state implementation and actual claims. Link the target and implementable views by stable metric IDs. Never truncate the target design merely because a JSON is provided.
- Explicit restrictions take precedence. A TARGET prototype can have STRICT metric scope. AUDIT is independent. If materially ambiguous, clarify or explicitly state a provisional interpretation and withhold unsupported actual claims.

Dashboard intent (NONE, TARGET, OPERATIONAL, BOTH) is a separate choice; see [Routing](../routing/ROUTING.md) and [Dashboard Methods](../dashboard-design/METHODS.md). Clearly labeled synthetic demonstrations in TARGET are not actual observations, do not change readiness and are allowed unless the brief prohibits them. They are never factual evidence for OPERATIONAL.

## Readiness status

| Status | Meaning |
|---|---|
| confirmed | Required fields, keys, grain and relevant history are established. Calculation still requires validation of actual records and applicable conditions. |
| probable | Availability is asserted as likely but not confirmed. |
| clarify | A specific clarification is needed. |
| unknown | Availability has not been established; conceptual candidates in OPEN only. |
| absent | Required data are explicitly unavailable. |
| invalid | Available data do not support the proposed calculation or interpretation. |

The implementable subset contains confirmed measures after the necessary validation. Keep probable/clarify measures conditional and show what must be resolved. Do not include unknown/absent/invalid measures in the implementable subset. In STRICT, describe missing required fields as clarify, absent or invalid as the evidence warrants; do not assume typical fields.

Record minimum requirements, source provenance, period/history, join keys, grain, completeness, duplicates, timing and other material limitations. Separate schema availability from confidence in the actual values.

## Independent AUDIT behavior

Compare existing definitions with the task, available data and appropriate definitions. Identify conflicts, substantive duplicates, missing questions, inconsistent grain and missing diagnostics. Retain useful existing definitions; record any changed version and consequence.

A proxy can be proposed with its construct and limitations, but must not silently replace an unavailable required measure. An honest gap satisfies a feasibility assessment when allowed; it does not manufacture the requested numerical answer.


# Structured execution — UBMF 0.5

This is the execution contract for full metric maps and dashboards, independent of the data policy. STRUCTURED is mandatory for these deliverables, including TARGET/OPEN; LIGHTWEIGHT for a narrow question or isolated calculation unless the brief requests the full protocol. Do not silently downgrade. Work is the intended environment, but verify capabilities first: file access, Python, ability to launch an actually fresh independent reviewer, and rendered-artifact inspection where applicable. If a required capability is missing, deliver bounded draft work and identify uncompleted gates; do not claim successful review.

## Package and commands

Download the released [execution package](https://kononovivan.github.io/universal-metrics-framework/execution.zip) and unpack it outside the customer's working directory. Read its SEMANTIC_REVIEWER.md and schema files. Install dependencies if needed: `python -m pip install -r execution/requirements.txt`. Keep the original customer brief unchanged as a file; set frame.brief_sha256 to its SHA-256. For a brief spanning files, preserve the exact bundle as a file and make the original contents available to the reviewer. Use a customer task directory named ubmf/. Never edit released schemas/tools/reviewer policy to pass a gate.

After **every** numbered stage, write the required artifacts and notes/N.json (decisions, IDs, reasons, material rejected alternatives, assumptions, limitations). Run:
```sh
python execution/tools/validate.py ubmf --stage N --brief customer-brief
```
Stage 1 requires the brief; always supply it. Exit 0 = pass, 2 = pass with diagnostic warnings, 1 = stop and correct. The validator seals snapshots and appends stages.jsonl; do not author or edit journal events yourself. Store ubmf/ and sibling .ubmf-control/ together as task evidence. The external controller should retain/protect snapshots and reviewer responses; file hashes alone cannot prevent an author with write access from rewriting all history. This records observed execution, not hidden thinking.

## Artifact ownership and gates

| Gate | Stage | New or editable files | Independent review |
|---|---|---|---|
| 1 | Frame | frame.json | |
| 2 | Characterize | frame.json (refine) | |
| 3 | Define questions | questions.json | Required; before metrics exist |
| 4 | Route | route.json | |
| 5 | Specify | metrics.json, coverage.json (provisional) | |
| 6 | Reconcile | metrics.json, coverage.json | Required; every metric and link |
| 7 | Relate | relations.json | |
| 8 | Verify data | metrics.json (data_status only), coverage.json | |
| 9 | Interpret | metrics.json (interpretation only) | |
| 10 | Review map | acceptance.json, metric-map.html | Required; full map |
| 11 | Dashboard frame/abstract | dashboard-plan.json | |
| 12 | Visual selection | views.json | |
| 13 | Compose | layout.json | |
| 14 | Connect/coverage | interactions.json, view-coverage.json | |
| 15 | Render | visuals/V*.json, visuals/V*.html, dashboard.html | |
| 16 | Review dashboard | dashboard-acceptance.json | Required; rendered dashboard |

Every gate adds notes/N.json. Gate 10 is the endpoint when NONE. Gates 11–16 map the eight-stage dashboard procedure: stages 1–2 → 11, 3 → 12, 4 → 13, 5–6 → 14, 7 → 15, 8 → 16. Do not create future-stage artifacts before the current gate. All artifact schemas are in execution/schemas/; schema names follow file names, with acceptance.schema.json also used for dashboard-acceptance.json, stage-note for notes and visual-data for visual data.

Questions are independently derived from decision and requirement IDs; optional derived questions are allowed. A metric points to existing question IDs and has a distinct question_links record for every link (why, answer_type, limitations). Preserve role as semantic roles; priority is essential/diagnostic/optional. data_status is readiness. Alternatives are required only as a record (empty array allowed if no material alternative). Coverage lists all questions including gaps and separates design from actual support. A metric that does not serve any necessary question should be removed, not legitimized by a new invented question. Near 1:1 counts are a warning, never a quality target. When a new legitimate question is discovered, revisit stage 3 with a reason; do not amend the sealed registry in place.

## Mandatory independent semantic gates

At N = 3, 6, 10, 16, after writing the stage files/notes and before sealing:
```sh
python execution/tools/validate.py ubmf --packet N --brief customer-brief
```
The command checks structure and produces a packet directory with original brief, exact current canonical artifacts, manifest, required review IDs, reviewer schema and released reviewer instruction; no author stage log or previous verdicts. It prints the manifest hash. **Now launch a fresh independent reviewer subagent in Work**, using only the packet and the exact released SEMANTIC_REVIEWER.md as its task instruction; pass the printed manifest hash. Use the actual Work isolation mechanism available in the environment, not a simulated second persona. For stage 10/16, allow the reviewer direct read-only access to actual data/fixture evidence and rendered states needed for factual/visual checks. Do not pass author conversation, prior judgments, extra persuasion or hidden reasoning. The external controller should record real invocation identity and preserve returned JSON unchanged as ubmf/review-N.json; no fake reviewer or rewritten verdict. The reviewer independently checks each question and each metric/question link, then the justification; dashboard review covers charts, layout, interactions and rendered output. Review reports are tied to exact packet hashes.

Run --stage N only after review returns. A concern/reject/unverified item blocks acceptance. Fix the owning stage (or remove unsupported metric/link), then request a fresh review. If independent execution is unavailable, record limitation and stop at that gate; self-check does not count. Review is LLM critique, not proof of correctness or human validation.

## Return and correction

```sh
python execution/tools/validate.py ubmf --revisit N --reason "Concrete cause and required change"
```
This archives managed working files, restores the last sealed predecessor, invalidates all downstream gates, and appends a revisit event. Preserve snapshots; reconstruct affected outputs and rerun every downstream gate including independent reviews. Do not alter prior approved questions under stage 5 or change metric semantics under 8/9. The validator's errors specify stage/action; revisit the earliest affected stage. Warnings do not require artificial adjustments. If a requirement cannot be satisfied, report incomplete rather than manufacturing a question or factual result.

## Render and inspect

At stage 10: `python execution/tools/render.py ubmf --map-only`.
At stage 15: for each view generate visuals/Vxx.json (canonical value rows, provenance, real/illustrative label) and visuals/Vxx.html (chart/table markup and any needed interaction code generated from the spec/data); use `python execution/tools/render.py ubmf`. The helper assembles the dashboard using layout order, labels, canonical metric definitions, question-to-view coverage and authored visual fragments. It also generates the linked metric map. Never independently rewrite definitions or the generated HTML; validator compares generated outputs exactly. This helper is not a universal chart engine: the agent implements the selected visual/interaction using the existing design methods, and independent review must inspect rendering and reconcile displayed values. Treat authored fragments as local trusted output; review before opening untrusted HTML. No synthetic factual results; keep target and operational views distinct.

## Limitations
The script checks schemas, references, exact normalized duplicates, structural coverage, calculation cycles, stage order, file integrity and reviewer report binding, not semantics or true reviewer independence. Semantic equivalence, actual data correctness, interaction behavior and real isolation require external evidence. The script does not establish the internal order of model thoughts. Do not interpret a structural pass as analytical acceptance. Fixed stage notes record decisions/rationales, not private reasoning. When execution is unavailable, a manual checklist can support a draft, never a claimed automated pass.

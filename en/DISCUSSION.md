# Discussion: evaluating UBMF as guidance for an LLM

Status: problem statement for independent critical review by another model. Not an approved protocol or a report of completed tests. Repository version under discussion: v0.1, commit acf96017a10dfefbec69456eb4011eb21f905268. Repository: https://github.com/KononovIvan/universal-metrics-framework

## 1. Problem statement

We are building the Universal Business Metrics Framework (UBMF), a bilingual (ru/en) knowledge base and guide for analytical LLM agents. It collects established practices in product, commercial, marketing, financial and operational analytics, metric system design and dashboard design. The objective is not to train model weights or develop a separate analytics service: we want to augment an ordinary LLM with documentation supplied alongside a task and its data.

Target scenario: a customer provides a business description, analytical task, requirements, available data and a repository link. The agent reads the entry point and follows the guide: it understands customer objectives and constraints, classifies the business and task, selects suitable methodologies, derives business questions, selects and justifies metrics, checks calculation feasibility, deduplicates, builds a metric map and diagnostic dependencies, chooses visual representations and designs a complete HTML dashboard when requested. It checks the result against the original requirements. A metric map and dashboard are separate deliverables; without a dashboard request only the map is required.

We want to know whether the guide is well designed, whether an LLM can follow it easily, whether it correctly directs methodology selection, and whether it improves outcomes. Evaluation is needed at two stages: before real data and a production task are available, then on an actual customer task. The project user will be the customer for the final practical test.

Constraints: do not turn evaluation into another large LLM evaluation research project, and do not develop dedicated software infrastructure, a service, orchestrator or automated benchmark. Prefer a compact manual protocol executable by ordinary LLMs in separate clean chats, using files and available calculation/viewing tools. The search for and cataloging of third-party benchmark dashboards has been discontinued: several attempts produced no accepted complete benchmark. Do not resume that search. This does not prove that good dashboards do not exist.

## 2. What exists and what is still missing

As of the stated commit:
- frameworks/INDEX.md — 51 introductory methodology entries with applications, limitations and sources; not all primary sources have been studied in full.
- frameworks/METRIC_DESIGN.md — 8 methodological foundations, a working metric-selection procedure and an internal digital product profile.
- generation/PROTOCOL.md — ten steps: business profile, classification, GQM questions, approach selection, generation, deduplication, graph, data checks, interpretation, coverage. START_HERE.md defines a high-level document workflow.
- core/ONTOLOGY.md, metric-patterns/PATTERNS.md, metric-catalog/DOMAINS.md, schemas/metric.schema.json, data-availability/POLICY.md, interpretation/GUIDE.md, validation/RUBRIC.md — ontology, patterns, metric families, specifications, data availability, diagnostics and quality criteria.
- dashboard-design/METHODS.md and RUBRIC.md — 11 source groups, design rules, heuristic scoring, blocking defects and example task-based tests.
- research/CHECKPOINT.md and COVERAGE_AUDIT.md — outstanding work on source verification and deeper treatment. Full independent validation and practical trials have not been confirmed.

Important customer clarification: collecting practices does not mean that the agent-guidance methodology is complete. A routing skeleton exists: for example, step 4 of generation/PROTOCOL.md requires selecting frameworks and explaining applicability/non-applicability; INDEX.md entries contain limitations. However, there is no sufficiently detailed and tested mechanism to direct an LLM from objective, business type, stage, audience, data mode and constraints to the appropriate methodological modules. Rules for combining approaches, priorities, conflicts, semantic deduplication, gaps, returning to earlier stages and completion criteria for each stage are not fully developed. Much of the decision-making is delegated to the LLM's general knowledge. Selection should not be artificially unique where several solutions are valid: justification and acceptable alternatives are needed. Routing to visualization (including HTML implementation and validation) must also be tested, not just metric selection.

This is a hypothesis about a significant gap based on reading key files, not a demonstrated defect in every scenario. Question for the external reviewer: is the current skeleton sufficient for an LLM, what must be added before testing, and what is better discovered experimentally? Do not replace concise guidance with a huge catalog of rules without demonstrated need.

## 3. What must be established — three distinct hypotheses

1. Methodological correctness: UBMF rules faithfully represent sources, are mathematically consistent, executable and mutually compatible.
2. Executability and absolute quality: the agent actually applies the relevant rules and produces a correct, sufficiently complete and useful metric map and, on request, a dashboard that addresses the customer's task.
3. Incremental value: the same LLM with UBMF produces a better or more robust result than without UBMF, under the same task, data and comparable resources.

Instruction compliance is not equivalent to analytical quality. Beating a weak baseline does not establish absolute acceptance. Conversely, if both results are good, this does not demonstrate incremental UBMF value in that case. We need to distinguish process and outcome defects, not simply choose a winner.

## 4. Proposed evaluation before a production task

A. Static knowledge base audit: a separate agent checks key propositions against original sources, formulas, clarity of instructions, transitions, mandatory outputs at each stage, conflicts and routing gaps. Distinguish source claims from UBMF's original synthesis. Example record: source link/location, UBMF rule, basis for finding, status, severity, correction. Do not treat self-review or LLM agreement as independent scientific validation.

B. Functional microtests: short cases without large data sets, each targeting a specific capability. Proposed examples: internal product without monetization — do not impose commercial KPIs; subscription B2B — account for recurring revenue and customer unit; missing costs in STRICT — flag profitability as unavailable, do not invent data; rollout — distinguish target audience, access, meaningful activation, usage and retention; ambiguous objective — clarify or mark assumptions; identical definitions across methods — avoid duplicates; retention — correct cohort and period; missing field/history — flag a gap. Test semantic properties, not matching metric names or compulsory use of a specific branded methodology.

C. Metamorphic tests: a pair of inputs differing by a controlled transformation and a predefined relationship between outcomes. For example, remove costs — margin calculation readiness changes while other relevant definitions remain; paraphrase or translate the request — the meaning of the mandatory core is preserved; change product stage — priorities change with justification; duplicate events — a correct distinct count is invariant. Numeric example with aligned windows and nested populations: 600 active out of 1,000 eligible = 60%; with 1,500 eligible and the same 600 active = 40%. This is a verifiable relation, not an LLM opinion. Invariants must have clear conditions; do not require all metrics to remain unchanged if the transformation affects their definitions.

D. Small reference calculations: synthetic records with known answers for zero denominators, incomplete cohorts, double counting, refunds, incompatible periods, aggregation and calculation graph relationships. Check manually, with a calculator or an existing tool, without new infrastructure. Example with aligned periods and nested populations: coverage=access/eligible, utilization=active/access, penetration=active/eligible; for nonzero denominators, penetration=coverage×utilization. Do not assume all textual formulas are automatically executable: the current schema stores formula as a string.

Initial scope hypothesis: 10–15 functional and 5–10 metamorphic checks, several reference calculations. This is a proposed pilot budget, not a scientifically established norm. Reduce or adjust the scope if minimum coverage can be achieved otherwise. Do not substitute a large number of tests for coverage of the most important risks.

## 5. Who writes the tests and who evaluates them

Separate roles were discussed, executable in ordinary chats, not necessarily with different models:
- Test designer: an LLM without access to UBMF contents or outputs; receives a public description of the objective and capabilities to test, consults primary sources and prepares tasks, expected properties, acceptable alternatives and specific prohibited defects. Records the rationale before generating outputs.
- Test reviewer: a separate LLM without UBMF checks expected properties, calculations, applicability of sources, ambiguity and other valid solutions. A criterion without sufficient independent grounding does not become a strict gate. Manual recalculation and source verification are preferable to voting.
- Test executor: an LLM with UBMF receives task conditions but not hidden answers. For a comparative pilot, run the same model without UBMF. Both receive the same available data, tools and requirements.
- Evaluator: an LLM receives the approved protocol, original conditions, reference answers and anonymized outputs; it does not know their origin. It does not invent new criteria after seeing results. For task-based evaluation, first answer questions from the report without the answer key, then compare with the independent key.
- Customer: the project user checks actual requirements, usefulness and preferences and accepts the final result. Unresolved disagreements or lack of evidence result in an unverified status, not a vote for a convenient answer.

Independence here is procedural: clean chats, isolation of answers, consistent conditions and a fixed key. Even different models may share mistakes and biases. Do not claim full scientific or human expert validation. A separate static auditor, unlike the test designer, must see UBMF. Discuss whether roles/runs can be reduced without substantially degrading reliability.

## 6. Real data: what to obtain and why

Do not assume access to major companies' internal data warehouses. Public reports and KPI definitions (e.g., Duolingo, SEC EDGAR https://www.sec.gov/search-filings/edgar-application-programming-interfaces) establish some actual business questions and metrics but not an exhaustive internal map. A business description, goals and data schema often suffice for metric selection; records or independent reference values are needed to validate numerical results.

Candidate open anonymized data sets if a practical pilot is needed before a production task: Olist https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce (orders, sellers, delivery); Online Retail II https://archive.ics.uci.edu/dataset/502/online+retail+ii (transactions, refunds); GA4 sample https://developers.google.com/analytics/bigquery/web-ecommerce-demo-dataset (store events); OULAD https://research.stem.open.ac.uk/ouanalyse/dataset/ (learning and LMS). These are candidates, not downloaded or verified during this discussion. Check license, provenance, versions, access and fields before use; take only what is needed. Do not combine one company's public KPIs and another's data as a single real business. Synthetic data are acceptable and useful when clearly labeled and reference answers can be derived independently. Large real data sets are unnecessary for microtests.

## 7. Production experiment and the three-reviewer idea

Customer proposal: give two instances of the same model the same task, business data, available tools, language, settings and effort level. G0 works without UBMF, G1 with UBMF. Both provide the same output format: a metric map, definitions and justifications, and a complete HTML dashboard. The only intended difference is access to the guide; providing context is not model training. Record UBMF version, model, prompts, settings and available budget; disclose if actual resources cannot be equalized. G0 must not read the repository or test key. Do not reveal the key to generators. If requirements need clarification, provide the same clarifications to both.

Before generation, freeze the original order, audience, decisions, mandatory/desirable requirements, period, fields and constraints, reference questions and answers from source data. Require a minimum quality standard independent of UBMF, not UBMF compliance from the baseline. Evaluate both under identical rules, independently first and then pairwise; anonymize provenance labels, swap comparison order, allow ties and insufficient evidence. Completely concealing style or signs of UBMF use may be impossible; this limits blinded review. Evaluate actual rendered HTML and working interactions, not just source code or a screenshot.

The customer proposed three reviewer types: J0 — ordinary review without UBMF or a specialized protocol; J1 — review with UBMF access; J2 — independent formal protocol checking alignment with the task and criteria. All see the same business conditions and both anonymized outputs. J0 provides an ordinary LLM assessment, J1 checks conformity to methodological rules, J2 checks predefined properties. If only J1 favors G1, this suggests possible bias toward its own methodology, but does not prove bias. These are not three independent votes on objective truth; do not average them as one measure. Assistant proposal: J0/J1 are not mandatory for every run, but useful in a small pilot to assess the incremental value of formal review. Minimum — G0/G1, a calibrated J2 and the customer. This choice is not approved; external assessment is requested.

Example task-based check: in which department did meaningful adoption penetration decrease despite an increase in active user count? The answer is independently computed from source data; the reviewer tries to obtain it from the report. Check accuracy, answer findability, interpretation errors and necessary interactions separately; actual user speed/satisfaction cannot be simulated as measured by an LLM. Do not demand causal proof from a monitoring dashboard.

## 8. Evaluating the evaluator

Before the production experiment, run a small control: a correct solution and deliberately corrupted copies with known defects (wrong denominator, double counting, missing critical question, invented field, inconsistent windows, false causality, redundancy). The evaluator does not know which errors were inserted. Measure detection of known defects (recall), justified findings (precision), false accusations on control requirements, stability under repetition/order reversal. Do not automatically classify unexpected findings as false; check them against sources and conditions. If critical defects are missed, repair the protocol or assign such checks to direct calculation/human review. Include both defective and correct cases; do not create an endless chain of LLMs reviewing LLMs. The goal is verifiable evidence, not majority voting.

## 9. Formal acceptance criteria (proposal)

For each test, define input, property under test, acceptable alternatives, source/derivation, pass/fail/unverified/NA result and justification in advance. Critical checks are mandatory; justify NA, and do not treat unverified as pass. For each production result, separate metric map and HTML: mandatory customer questions/requirements, mathematical correctness, data feasibility, relevance, coherence and diagnostic depth, interpretability, visual clarity and actual availability of answers to reference questions. Require evidence in specific definitions, formulas and report elements. Treat existing validation/RUBRIC.md and dashboard-design/RUBRIC.md as candidate rubrics, not independent truth.

Blocking defects: incorrect key calculations; material double counting; invented data/fields/sources; failure to answer a critical question when necessary data exist; false causality; contradictory definitions; cycles in exact calculations; material noncompliance with the order. An honestly identified gap caused by missing data is not fabrication; assess whether the customer allows it.

Earlier discussion proposed a 100-point rubric (coverage 20, mathematics 20, relevance 15, diagnostics 15, data 10, coherence 10, non-redundancy 5, interpretability 5) and thresholds of average 90/minimum 80, 95% ordinary requirements and metamorphic tests, 100% critical checks, 70% wins and +5 points over baseline. These are NOT approved or scientifically grounded thresholds. For a compact pilot, prefer actual pass/fail and defect severity, require all mandatory critical checks to pass, and report relative quality separately. Do not introduce false precision or demand a statistically convincing win on a single order. If scores are needed, define observable anchors, calibrate on a pilot and freeze before the final test. Repeated attempts and new hidden cases help when claiming reproducibility; a single customer task validates only that scenario.

## 10. Established approaches — starting points, not a new large study

- Agent Skills evaluation: https://developers.openai.com/blog/eval-skills — closest formulation: compare an agent's performance with and without guidance.
- Evaluation best practices: https://developers.openai.com/api/docs/guides/evaluation-best-practices ; https://www.anthropic.com/research/demystifying-evals-for-ai-agents — tasks, criteria, process and outcome evaluation, code/model/human graders.
- Behavioral testing / CheckList: https://aclanthology.org/2020.acl-main.442/ — minimum functionality tests, invariance and expected changes.
- Metamorphic testing: https://eprints.whiterose.ac.uk/id/eprint/110335/ — checking relationships between outputs when a complete reference answer is unavailable (test oracle problem).
- Reference-based, reference-free, rubric-based / G-Eval: https://arxiv.org/abs/2303.16634 — structured evaluation of open-ended responses.
- Pairwise LLM-as-a-Judge: https://arxiv.org/abs/2306.05685 — comparison and limitations of model judges, including position bias.
- Meta-evaluation / LLMBar: https://github.com/princeton-nlp/LLMBar — testing whether a judge distinguishes correct from incorrect outputs.
- Task-based/execution-based evaluation: independent answers and calculations, assessment of actual executability and usefulness; also see existing usability sources and dashboard-design/METHODS.md.
- NIST AI RMF Measure: https://airc.nist.gov/airmf-resources/playbook/measure/ — documentation and independence of checks.

Earlier discussion also proposed ablation studies, multiple models, large development/holdout sets, Inspect AI (https://inspect.aisi.org.uk/) and HELM (https://crfm.stanford.edu/helm/). The customer considers this expansion excessive at present; do not include infrastructure or large-scale experimentation in the mandatory minimum. Useful principles can be adopted without installing these tools. Links are retained from the discussion; they have not been fully reverified while preparing this document.

## 11. Request to the external reviewer

Please critically assess the proposed design rather than automatically agreeing. Preferably form an independent view of the problem first, then examine the proposed solutions. If you can access the repository, review the specified commit, especially START_HERE.md, generation/PROTOCOL.md, frameworks/INDEX.md, frameworks/METRIC_DESIGN.md, validation/RUBRIC.md and dashboard-design/METHODS.md / RUBRIC.md; if you cannot, explicitly qualify your conclusions.
1. Is the evaluation target correctly defined: UBMF as guidance for an LLM, rather than only a methodology collection or a dashboard?
2. Is routing genuinely insufficient, what must be developed first, and what can already be tested?
3. Which established practices for evaluating instruction systems/agents are useful here? Which proposals are wrong or excessive?
4. How can independent criteria and tests be obtained before real data are available, and who writes and checks them? Where are unambiguous answers possible, and where is expert judgment unavoidable?
5. Are three reviewers necessary, what does each contribute, how can the evaluator be minimally calibrated, and how can circular evaluation be avoided?
6. How should the end-to-end process and result usefulness be tested on a real task, preserving a fair baseline and absolute acceptance?
7. Propose a minimal reproducible staged protocol, roles, inputs/outputs, several concrete tests, stopping rules and acceptance criteria. Ground these in external sources or verifiable reasoning. State limitations and cases where the result remains inconclusive. Do not require new software infrastructure or resume searching for third-party dashboards.

The aim is independent criticism and a decision about next steps, not automatic acceptance of the proposals. Tests have not yet been finalized, the protocol has not been calibrated, real data have not been obtained, and experiments have not been run.

# Dashboard composition and analytical interaction

Candidate 0.4-dashboard-methods. Apply Bach et al. Dashboard Design Patterns (2023), Few's monitoring guidance, Setlur et al. cooperative dashboard heuristics (2024), Shneiderman and IBCS. The routing criteria and contract below are UBMF integration, not universal prescriptions. See [Methods](METHODS.md) for sources and review depth.

## 1. Form sections from questions

Group visuals by common decision, analytical operation or investigation step, not simply by chart type or by each metric in the tree. Give each section an answerable question and identify the primary view, supporting comparisons and context. Keep closely related views adjacent when the user must compare them; share consistent labels/scales for comparable measures. Separate views if data definitions, audiences or tasks differ substantially. Repetition is justified only when it helps a different question or scope. A metric graph is semantic input, not a page layout.

## 2. Choose existing composition patterns

Bach et al. distinguish screen-space, page-structure, layout and interaction patterns. Choose compatible patterns based on the intended use.

| Need | Candidate pattern | Constraint |
|---|---|---|
| Quick situation awareness | screenfit overview + stratified or grouped layout | decision-critical information visible at intended viewport; do not compress unreadably |
| Rich analysis in one reading sequence | overflow with grouped/stratified layout | preserve orientation and context; important questions should not be buried |
| Many comparable segments or periods | table layout / aligned small multiples | consistent dimensions and encodings; no arbitrary page ordering |
| Detailed investigation of selected entity | hierarchical pages or detail on demand | carry context and permit return; no duplicate or inaccessible mandatory answers |
| Independent analytical domains / audiences | parallel or semantic pages | meaningful labels; overview and cross-page links only where useful |
| Variable subset of entities/time | parameterized view and filters | active scope visible; denominator and comparison adapt consistently |
| Spatial or process structure meaningful to task | schematic layout | layout must correspond to an actual meaningful relationship, not decoration |
| Flexible equal-priority views | open/tiled layout | use when reading order is genuinely flexible; not for a mandatory ordered investigation |

Combine patterns if necessary; compare at least one materially different composition when layout choice affects a mandatory task. Choose screenfit for a rapid-monitoring overview when feasible, not for every page. Allocate space based on reading/interaction needs: long category labels, time series resolution, comparison alignment, accessible controls. No fixed grid, chart count, dimensions or universal top-left KPI rule.

## 3. Information hierarchy and diagnostic path

Use Few for monitoring: make status and important deviations perceptible at first view; expose comparison, scope and freshness, and supporting detail when response is needed. For analytical views prioritize the question and likely follow-up, with relevant evidence rather than unconditional KPI rows. For reporting prioritize the supported conclusion and evidence; do not hard-code a transient conclusion in live monitoring. IBCS supports uniform business notation, meaningful structure, integrity and removal of distractions.

For diagnosis, route from an observed signal to a relevant comparison, then to a slice or typed diagnostic/calculation edge in the metric map, and finally to supporting detail. A path must name the next question and preserve entity, denominator, period and other filters. Distinguish exact decomposition from hypotheses; show alternative explanations where relevant. Example: active penetration drop → comparable period and target population → department/wave comparison → access/activation/repeat-use checks → underlying eligible events if permitted. Do not infer causal drivers from the order of views. For static reports implement the same question path in headings and reading order.

## 4. Cooperative interaction

Setlur et al. describe analytical conversation in five potentially revisited states: initiation, grounding, turn-taking, repair/refinement and close. Apply to the requested workflow, not as a mandate for chat or universal self-service:
- clear starting point and question, consistent semantics and relevant scope/context;
- purposeful follow-up operations with low friction; visible selected state and next step;
- recovery from empty/invalid selections, reset/back and path to overview;
- credible summary or evidence supporting the user's decision, without unsupported conclusions.

For each required interaction record source view/control, trigger, affected views, filter scope and grain, recalculation policy (including denominator, time windows and reference values), selected-state indicator, no-data/invalid response, reset/return and test scenario. Distinguish selection/highlight from filter and drill-through. Unrelated measures must not silently change. Do not add controls merely because the platform supports them. Where detailed access is restricted, do not expose sensitive records. For static deliverables use annotations, section references and visible scope rather than nonfunctional controls.

## 5. Layout specification and review

Before rendering record page/section IDs, question IDs, selected layout/structure patterns, ordering and prominence, required visual IDs, intended viewport(s), comparison adjacency and navigation/interaction contracts. Review the first view and the whole reading sequence. Inspect rendered content at intended sizes, including long labels, filter states and missing-data states where applicable; validate that critical questions are findable without unnecessary actions. Aesthetic preference alone is not acceptance; apply [Rubric](RUBRIC.md).

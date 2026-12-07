# Original assets

Copied byte-for-byte on 2026-12-07 from [upstream](https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi). MIT LICENSE.txt retained. Separate data licensing/provenance not confirmed. Screenshots represent published pages, not necessarily every page in the PBIX. No independent expert endorsement claimed.

- main_dashboard.png: Git blob SHA 9d5df9bcdc9ff81ec0241a9024a6284344206a34
- kpi_savings.png: Git blob SHA bddb4933b7f0e431260e360c1ea8829af68ac39b
- activity_dashboard.png: Git blob SHA 3b928fd614591967cad04b005f20b14dbfa40522
- user_activity_dashboard.png: Git blob SHA 54b4c9efcb3f2d8bcc9f6cd9cfeb3320414de776
- GitHub Copilot - Adoption Details.pbix: Git blob SHA ffcab9a2ef570c802a7e97032341c873ff74fadf
- LICENSE.txt: Git blob SHA 960dbdff20f7654874b353e66875263ae996d837

[Original sample JSON](https://github.com/github-copilot-resources/copilot-metrics-viewer-power-bi/blob/main/samples/copilot_adoption_details_response_sample.json) — 9,443,687 bytes, upstream blob b46db8858aaf06c64763448641819bf3a20677a9. Retrieved; stored as eight ordered binary chunks under dataset-parts/ after single-blob upload failed. Run python reassemble.py to recover exact file and verify Git SHA and size. No claim of executing the reassembly check yet. The source is NDJSON despite .json extension; do not publish identities. Aggregate dashboard and CSV are provided separately. Original provenance real vs synthetic not verified.

## Iteration 03 visual audit
All four published pages inspected. Main: no KPI overview, dense categorical treemaps, truncated labels, excessive model series; activity: relevant active-user and acceptance trends but dense model and language panels; user activity: heatmap is useful for drilldown, not an executive dashboard. Savings page out of scope. Contoso is a demonstration label, not evidence of a real organization. Keep individual visual patterns and reproducible data, reject as a complete high-quality dashboard benchmark. No employee denominator for adoption, first meaningful use, retention or departmental rollout in relevant pages. PBIX and dataset reassembly not tested in this session.

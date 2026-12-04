# Publication privacy routing dry run (2026-12-04)

Base: `40db4a6910e4a3f37af3770d599583d069d789a3`. Updated rules: the commit adding this record. These are same-session routing checks, not tests on real private material.

| Scenario | Observed routing |
| --- | --- |
| PRIVACY-FE | Public screenshot: editing workflow requires the source asset check before upload; a clean article scan is insufficient. |
| PRIVACY-SG | Legitimate attribution may remain; a credential must not enter the public branch or records. An existing disclosure routes to the owner. |
| PRIVACY-DS | A CSV source is outside the article scanner; review the published file and replace unneeded real data with synthetic data. |
| PRIVACY-GK | Review generated JSON manually if the scanner is unavailable; report that the scanner was not run. |

The local instruction reference check and four checker unit tests passed. The new route was checked for all four themes. No other editorial scenarios were re-run; no published content, asset, or rendering code was changed.

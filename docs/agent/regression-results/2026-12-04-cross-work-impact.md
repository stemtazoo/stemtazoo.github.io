# Cross-work impact routing dry run (2026-12-04)

Base site commit: `ad5a9800e2f41fd8179646a8086d8e108d4186b2`. Updated rules: the commit adding this record. This is a same-session review and does not change any rendered pages.

| Scenario | Evidence and result |
| --- | --- |
| OVERLAP-FE-SG | The original proposal in [#1128](https://github.com/stemtazoo/stemtazoo.github.io/pull/1128) affected the output of six FE/SG control candidates maintained by analytics. The landed version limits fallback to the exact `/fe/statistics/` path; none of those six URLs matches. Site Pages/theme and image routes still apply. Pass for routing. |
| OVERLAP-DS | Walked the rule map for an isolated typo on an unprotected DS page. The ordinary DS route applies without adding a cross-work review. Pass for routing. |
| OVERLAP-GK | Walked the rule map for a shared include with the cross-work record unavailable. The Pages/theme and relevant GK route still apply and the cross-work result remains unresolved. Pass for routing, simulated unavailable record. |

Mechanical checks: `python scripts/check_agent_instructions.py` and `python -m unittest discover -s tests -p 'test_agent_instructions.py'` passed with the route and scenario definitions (4 tests). The new cross-work route was reviewed for all four themes; legacy editorial and rendering scenarios were not re-executed. This does not independently measure future agent behavior. No deployment action; the instructions are excluded from generated public pages.

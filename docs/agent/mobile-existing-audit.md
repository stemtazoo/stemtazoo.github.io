# Existing article mobile audit (pilot)

Independent read-only workflow: Mobile existing article audit. PRs changing the
audit tooling run the default six-page sample; manual dispatch accepts a JSON
array of 1–10 local study permalinks (not external URLs). Empty input uses
tests/mobile-audit-batch.json. Missing/ambiguous source or invalid input fails,
never silently substitutes a page. Selection records checked-out commit and
source blob; report and triage use the existing ad-isolated detector.
No production visits, content writes, scheduler or required merge gate.

Pilot batch: five candidates from analytics weekly report 2026-12-06 plus GK
Atrous (AI search display evidence, not comparable to ordinary search).
Selection is exploratory, not a current full-site traffic ranking. Preserve
active measurement guards; audit is not authorization to change controls.
Audit owner records durable results in study-site-audit, including shared
asset/build revision; article blob alone does not guarantee freshness.
Review actual artifacts before claiming coverage. Initial geometry does not
certify diagrams, interaction states, real devices or accessibility.

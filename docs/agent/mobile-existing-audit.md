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
Audit owner records durable results in the private audit workspace, including shared
asset/build revision; article blob alone does not guarantee freshness.
Review actual artifacts before claiming coverage. Initial geometry does not
certify diagrams, interaction states, real devices or accessibility.

## Compare repair evidence

Extract report.json from matching before/after Actions artifacts. Run:

```sh
python scripts/compare_mobile_findings.py --before before/report.json --after after/report.json --page /fe/lru/ --output comparison.json
python -m unittest discover -s tests -p 'test_mobile_layout_comparison.py' -v
```

Specify every intended page explicitly; baseline may cover other pages. Reject incomplete reports, failed fixtures, mismatched browser or widths. Verify detector revision, checkout, environment and artifact provenance separately; old reports lack complete provenance fields. Compare per width using a multiset of kind/tag plus ID or normalized truncated text; ambiguous duplicates and changed text require manual review. No-longer-detected is not proof of correction, newly-detected is not proof of regression. Existing reports do not measure scroll pixels for every pre; do not invent them. LRU baseline run 49110728823 vs 49112242600: 8→4 at 320, 5→2 at 390, zero findings at 640/641/1280. No claim of real-device or visual quality. Preserve meaningful code/numeric table scrolling.

## MOBILE-002 queue handoff (2026-12-14)

The default sample was selected against a pinned source and checked against protected URLs at handoff. Keep exact queue, artifacts, and owner revisions in the authorized audit workspace. This was a selection handoff, not completed measurement, edit approval, or deployment evidence. Manual JSON input remains supported. No scheduler or cross-repository dispatch.

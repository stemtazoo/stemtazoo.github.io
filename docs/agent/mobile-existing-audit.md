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

## Compare repair evidence

Extract report.json from matching before/after Actions artifacts. Run:

```sh
python scripts/compare_mobile_findings.py --before before/report.json --after after/report.json --page /fe/lru/ --output comparison.json
python -m unittest discover -s tests -p 'test_mobile_layout_comparison.py' -v
```

Specify every intended page explicitly; baseline may cover other pages. Reject incomplete reports, failed fixtures, mismatched browser or widths. Verify detector revision, checkout, environment and artifact provenance separately; old reports lack complete provenance fields. Compare per width using a multiset of kind/tag plus ID or normalized truncated text; ambiguous duplicates and changed text require manual review. No-longer-detected is not proof of correction, newly-detected is not proof of regression. Existing reports do not measure scroll pixels for every pre; do not invent them. LRU baseline run 49110728823 vs 49112242600: 8→4 at 320, 5→2 at 390, zero findings at 640/641/1280. No claim of real-device or visual quality. Preserve meaningful code/numeric table scrolling.

## MOBILE-002 queue handoff (2026-12-14)

Default sample now follows [audit queue run 49287536772](https://github.com/stemtazoo/study-site-audit/actions/runs/49287536772), artifact 16750334310, selected source 6b29f5a232f89106ce38c1b7472c357497c2fc6f. All ten selected article blobs matched site main ed6325d5ebd1de221179c4e0a3ab24bcf4cf1567 at handoff. Latest analytics 839bd796bbf0e8301be663c2bae005761fe9469f: no selected URL in PDCA register, EC control CSV or provisional description screening. Audit main e078673f2e9dfc092060e10af17e611cf7780615 guards reviewed. Site open #1337 touches shared quiz assets, facilitator and interaction tests; no selected article path overlaps, but actual rendered impact is not certified. Read-only measurement on this PR's checkout, not an approval to edit or evidence of deployment. Queue inventory 2248 eligible, 18 excluded, 104 held, 2 freshness unknown and 2142 unregistered (ledger registration is not equivalent to never tested). 10 pages x 5 widths planned, not measured yet. Queue log reviewed, ZIP not independently inspected at handoff. Manual JSON input still supported. No scheduler or cross-repo dispatch. Record actual selection/report/triage and checkout in audit repo after run.

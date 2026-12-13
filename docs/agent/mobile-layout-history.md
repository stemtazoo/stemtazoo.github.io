# Historical mobile evaluation

Phase 2 report-only experiment. See [mobile layout pilot](mobile-layout-pilot.md).
Six pinned historical builds (first parent and merge commit of PRs #883, #1084,
#1072) use the same current detector, Chromium requirement and five widths.
Target tables are matched by unique text marker, not total page finding counts.
The #1072 mobile scroll is an intentional control, not a repair request.
A missing target, failed build, missing artifact or mismatched browser version
is an error, not a negative result. Unmet expectations require review, not
automatic editing. Widths 640/641 and 1280 are retained as evidence; not every
width has a prespecified expected result. Historical builds may differ in
remote theme/dependency resolution and blocked assets; do not claim exact
historical production reproduction. No live navigation, article changes,
shared CSS changes or publication. Initial viewport screenshots and table
measurements are not full accessibility or learning-quality evaluation.
Review the actual outputs and refine detector false positives before rollout.

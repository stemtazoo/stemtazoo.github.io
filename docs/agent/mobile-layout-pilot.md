# Mobile layout pilot (report-only)

Experimental measurement procedure; [theme consistency](theme-consistency.md)
and [editing workflow](editing-workflow.md) remain canonical. Not a new mandatory
gate yet. Use the actual Jekyll build locally with external network requests
blocked before navigation and service workers disabled. Do not navigate to
production or change AdSense, shared CSS, article contents or OGP for testing.

Run `python scripts/check_mobile_layout.py` after building _site and installing
the existing browser requirements and Chromium. Repeat `--page /fe/.../` to
measure additional known permalinks. Default five pages span FE/GK/DS/SG; widths
320, 390, 640, 641, 1280. Mobile layout pilot Actions produces report.json and
initial viewport screenshots. Synthetic fixtures exercise contained table
scroll, real viewport overflow, small controls and clipped text.

Findings are candidates, not automatic repairs: preserve semantic tables and
intentional scrolling; use existing pair/stack/prose/trace patterns selectively.
A 24px button threshold is a screening heuristic, not WCAG certification.
No findings does not prove readability. This first version measures initial
state only; remote fonts/images, actual ads, SVG label/arrow collision, contrast,
full-page visual review, interaction states, assistive technology and real
devices are not certified. External resource blocking may affect appearance.
Missing page/build/runtime is an execution failure; findings alone do not fail CI.

Next: review artifacts, compare before/after historical repairs with known
controls and record false positives/negatives; then propose changed-article
selection, bounded fix/recheck loop and orchestrator routing. No sitewide scan
or autonomous publication in this phase.

## Phase 3: conservative triage pilot

Historical evaluation run [49083435278](https://github.com/stemtazoo/stemtazoo.github.io/actions/runs/49083435278): 30 measurements, eight prespecified expectations met. At 320px RISC comparison 452→0px, queue trace 220→0px, intentional prose scroll 512→512px. This is not general classifier accuracy.

Run scripts/triage_mobile_layout.py with --input report.json and --output triage.json. PASS means no findings in measured scope, FIX_REQUIRED means measured viewport overflow needs investigation, EXPECTED_SCROLL requires explicit existing prose-table class and contained mobile scrolling, REVIEW_REQUIRED means source/learning-purpose review. Never infer intent from table shape alone. Incomplete evidence is an error. No source edits by the classifier.

Next: inspect fresh triage output and select one non-overlapping article with verified source, make a focused candidate change using canonical patterns, compare pre/post five widths and preserve content/headers. No autonomous merge, broad CSS edits or unbounded retries. Stop after two unsuccessful repair iterations; report remaining issue. Real-device and accessibility checks remain separate.

### First live candidate: confusion matrix

Run [49089648126](https://github.com/stemtazoo/stemtazoo.github.io/actions/runs/49089648126), artifact 16666083050: 25 records, 1 FIX_REQUIRED, 15 REVIEW_REQUIRED, 9 PASS. At 320px the only hard candidate was the semantic header gk-confusion-matrix-definition-c2 (right 326.890625px). Source shows existing stack cards deliberately clip the thead to 1px with inset(50%). Do not remove accessibility headers. Detector now excludes only this explicit computed clipped-header pattern; synthetic visible header remains detectable. Separately the same page had a scroll-review on a prose-only True/False explanation pre at 320px; convert that one explanation to wrapping Markdown bullets, preserving wording and numeric matrices. Before evidence is from the above run; rerun default five widths and inspect report/triage after this PR. No general false-positive rate established; no changes to shared CSS or OGP. Browser, build and regression checks pending CI.

## Phase 4: changed-page selection (advisory)

PR trigger includes four study directories and shared layout/assets. Select explicit front-matter permalinks, not filenames. Up to 10 unique pages per run; shared changes add five representative pages if capacity remains. Selection JSON records deferred pages, unresolved sources and deleted/unavailable sources. Metadata-only changes are included conservatively. Manual dispatch retains five-page sample. Empty selection is not browser coverage. Findings remain advisory; execution errors fail. Review selection and triage artifacts before merge; separately run deferred pages if relevant using existing --page option. Shared sample is not full-site coverage. Local ad-free initial-state geometry only. AI reviews learning purpose, makes focused authorized PR corrections, and rechecks; user merges. Do not claim pre-PR execution when only PR CI is available.

Phase 3 evidence: run 49092861686 succeeded; 25 measurements, FIX_REQUIRED 1→0, REVIEW_REQUIRED 15→16, PASS 9→9. Aggregate evidence does not establish article-level visual quality. Individual screenshot review remains open.


## Scroll evidence pilot (report-only)

A scroll-review finding now includes `scrollEvidence.self` and the nearest
scrollable `ancestor` (or null). Record computed overflow-x, client/scroll
width, scroll pixels, horizontal bounds, inViewport and scrollableX. These
quantities describe geometry and CSS, not learning intent or operability.
The existing `contained` flag still means a scrollable ancestor was found;
self-scrolling pre/table elements can therefore have contained=false. Do not
interpret this as proof of clipping or automatically reclassify them.

Four extra synthetic checks distinguish self-scroll, hidden overflow,
bounded ancestor scroll and an ancestor extending outside the viewport.
Actual scrollLeft movement is checked only in local isolated fixtures; the
article measurement remains read-only and initial-state. Hard findings and
triage decisions are unchanged. Older reports lack this evidence; do not
backfill it from class names or counts.

Detector/triage changes use the existing four-theme sample plus LRU, LEFT
JOIN/WHERE, DDL/DML and confusion matrix (seven unique pages when no other
article changes; the existing ten-page limit still applies). Check coverage,
compare individual findings and investigate scroll evidence before proposing
classification changes. The fixture results are not accessibility or actual
article-scroll certification.

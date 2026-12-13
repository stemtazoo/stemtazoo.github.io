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
initial viewport screenshots. Three synthetic fixtures exercise contained table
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

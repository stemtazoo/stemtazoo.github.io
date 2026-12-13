# Interactive lesson pilot

This pilot covers only the pages explicitly registered in `pilot.json`. The registry is the authoritative list; do not hard-code a page count.
The canonical teaching and verification policy remains in
[interactive-learning-rules.md](../../docs/agent/interactive-learning-rules.md).

## Shared UI

Four FE pages opt in with `study-demo`, load `study_demo_assets.html` before
article JavaScript, and use the common sizing rules. Three also use `StudyDemoUI.selectChoice` / `nextAction`.
The synchronous small script is intentional: inline article initialization must
not race a deferred dependency. The helper owns selection presentation and guide
association; each article still owns its algorithm, correct answers and state.

- Use `study-demo__controls` for controls that must fit their parent width.
- Choice buttons have `data-demo-choice`; the selected value sets `aria-pressed`.
- `study-demo__actions` uses one button per row at 360px and below, avoiding awkward label wrapping.
- `study-demo__guide` sits directly between prediction and the action buttons.
- New consumers need a representative browser scenario before expanding coverage.

## Run and scope

The independent `Interactive demo browser checks` workflow builds Jekyll once,
serves the actual output locally, and runs Chromium at 320, 390 and 1280px.
It does not add a test step to the publication workflow or run the full rendered
text audit again. Chromium is the initial pilot browser, not a mobile-device lab.
External requests are blocked; local theme assets and article scripts are tested.

A changed registered article selects its own scenario. Shared assets, layouts,
includes, build configuration and test-harness changes select all registered pages.
Other article changes are explicitly listed as unregistered, not counted as passes.
Manual workflow dispatch runs all registered pages. A missing page, dependency, browser or
failed operation is a failed check, not a skipped success.

```sh
python -m pip install -r tests/browser/requirements.txt
python -m playwright install --with-deps chromium
# Build _site with the project's GitHub Pages-compatible Jekyll first.
python scripts/select_interactive_checks.py --all --output artifacts/interactive-demo/selection.json
python scripts/check_interactive_demos.py --selection artifacts/interactive-demo/selection.json
```

The tests assert containment of controls inside the lesson and viewport, actual
computed selected colors, state changes, next-action guides, reset/back, final
boundaries, expected outcomes and JavaScript-disabled static explanations.
CPU condition tables intentionally scroll; their numeric fields are excluded
from root containment, while the main controls and action buttons are checked.
The GK matrix additionally checks its own table bounds and label text clipping.
With scripting off, the original three check `noscript`; CPU checks its static
waiting-time explanation, matrix its initial metrics, and Attention its initial
weights. Binary search checks its static discard-direction hint, CNN its initial
4×4 output, and adjacency matrix its initial edge description. These checks do not assert that interactive controls work without JS.

They exercise native keyboard activation in the lock example, not every keyboard
path or screen-reader behavior. Intentional table/history scrolling is allowed.

## Review evidence and unfinished work

Actions uploads `interactive-demo-checks`: screenshots, Playwright traces,
`report.json`, selection and `follow-up.md`; the run summary links the outcome to
its commit. Screenshots after a scenario are evidence for that state only.

The PR author/reviewer owns closing each manual follow-up. Record the URL/version,
environment, operation, expected and observed result in the PR. A browser failure
must be fixed or remain explicitly unresolved; a human check marked unverified
must not become a claimed pass. Human review remains necessary for instruction
clarity, prediction/state proximity, actual mobile browsers, screen readers and
post-merge deployment. Existing update audits remain a follow-up safeguard.

Scope includes the original FE repairs, CPU scheduling, GK confusion matrix and
Attention (a second consumer of the GK stylesheet), the binary-search/CNN
repairs, and adjacency matrix (a second consumer of fe-visualizer.js).
The 2026-11-03 five-article pilot additionally registered binary-tree traversal,
two's complement, absolute/relative paths, E-R diagrams and Boolean expressions.
For the exact current scope, read `pilot.json` instead of this narrative.
Binary search checks slow/rapid comparisons and reset during a pending repaint.
CNN checks valid examples, 16 invalid inputs, and recovery after each; its initial
screenshot shows valid output, while the final screenshot shows input guidance.
The five added FE articles use separate teaching assets and article-specific
scenarios. Their PR-head Chromium checks passed (site PRs #608, #611, #613,
#615, #618), but these do not imply a real-device visual PASS. In the Boolean
expression lesson, an Android Chrome review found missing/displaced negation
bars despite passing behavioral tests; PR #619 replaced combining Unicode marks
with CSS overlines and added targeted assertions. The owner subsequently confirmed
the improved rendering on Android. Continue the pilot before a sitewide migration. The existing teaching rules do not make browser automation a
universal prerequisite for adding useful interactive explanations.

Implementation reference checked 2026-11-02:
[Playwright Python CI](https://playwright.dev/python/docs/ci).

## Registration follow-up (2026-12-13)

CIO (#1312), stored procedure (#1309/#1310) and database index (#1311) are added as representative regression scenarios. CIO public display, interaction and smartphone display were accepted by the user; exact device, viewport and operation trace were not supplied. Automated checks remain separate. When a useful new interaction is added, consider registering its representative scenario in the same PR when proportionate; otherwise state the uncovered page and manual check. Registration stays opt-in. A mechanical test verifies registry/scenario key parity and source existence. No generic automatic inference of correct answers. Existing shared-change selection remains unchanged; harness changes run all registered lessons.

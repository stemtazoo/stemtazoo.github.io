# Interactive Learning Rules

This file defines shared rules for interactive learning aids used in FE, SG, GK, and DS study articles.

Use this rule together with the content rules for each section:

- FE: `docs/agent/fe-content-rules.md`
- SG: `docs/agent/sg-content-rules.md`
- GK: `docs/agent/gk-content-rules.md`
- DS: `docs/agent/ds-content-rules.md`

The goal is not to add animation or JavaScript for decoration. The goal is to make concepts easier to understand by letting learners see, compare, or manipulate the behavior that the article explains.

## Core Principle

Whenever creating a new article or making a substantial update to an existing article, explicitly consider whether an interactive or visual learning aid would materially improve beginner understanding.

An interactive aid is optional. Do not add one unless it clearly improves learning.

The required step is the evaluation, not the implementation.

The decision order is:

1. Can the concept be understood well from text alone?
2. Would a static HTML/CSS/SVG diagram be enough?
3. Would changing a value, state, order, or condition make the concept significantly easier to understand?

Use the lightest solution that achieves the learning goal.

## When To Propose An Interactive Aid

Consider an interactive aid when at least one of the following applies:

- a process changes step by step;
- changing a numeric parameter changes the result;
- comparing two or more methods helps reveal the difference;
- two representations must be mapped to each other, such as a matrix and a graph;
- a condition changes the processing result;
- a formula is hard to understand without seeing concrete values change;
- beginners are likely to struggle to imagine the process mentally;
- showing why a result changes is more useful than only showing the final answer.

Typical useful patterns include:

### Step-by-step pattern

Useful for topics such as:

- binary search;
- sorting;
- stack / queue operations;
- branching;
- iterative algorithms.

Let the learner advance one step at a time and show what changed.

### Parameter-change pattern

Useful for topics such as:

- activation functions;
- probabilities and expected values;
- averages and thresholds;
- evaluation metrics;
- simple statistical relationships.

Use sliders or small controls only when changing the value reveals the concept.

### Comparison pattern

Useful for topics such as:

- Max Pooling vs Average Pooling;
- linear search vs binary search;
- ReLU vs Sigmoid vs tanh;
- mean vs median;
- model or metric selection.

Use controls that let the learner switch between alternatives while keeping the comparison context stable.

### Mapping pattern

Useful for topics such as:

- adjacency matrix and graph;
- confusion matrix and derived metrics;
- neural-network layers and their roles;
- data structures and their visual representations.

When possible, changing one representation should visibly update the corresponding part of the other.

### Judgment pattern

Useful for topics such as:

- correlation vs causation;
- choosing an evaluation metric;
- choosing a model or method;
- identifying which condition changes the correct interpretation.

The interaction should reinforce the article's decision rule, not turn into a quiz for its own sake.

## Proposal Format

When an interactive aid would be useful but is not yet implemented, mention it briefly in the article creation or update proposal.

State these three points:

- what the learner would operate;
- what would visibly change;
- what concept or exam judgment the interaction would clarify.

Example:

> Binary search is a good candidate for an interactive aid: the learner can press a "next comparison" button, watch the discarded half fade out, and understand that the search range is reduced by half after each comparison.

If an interactive aid would not add meaningful learning value, say so briefly when that judgment matters. Do not force a proposal.

## Implementation Rules

- Prefer plain HTML, CSS, JavaScript, and inline SVG that work directly on GitHub Pages.
- Avoid external JavaScript libraries unless there is a clear learning or maintenance benefit.
- Prefer HTML/CSS/SVG over image files when the same explanation can be produced clearly without images.
- Keep JavaScript and CSS in reusable section-specific visualizer files whenever practical.
- Reuse and extend existing visualizer assets before creating new files.
- Before designing a new explanation diagram, inspect related articles in other study themes for suitable existing figures. Reuse a verified diagram when its learning purpose, notation, assumptions and example fit the target article; adapt accessible labels and IDs as needed. Do not mechanically copy whole explanations or add a redundant figure. Keep a static definition diagram and an interactive example only when they serve distinct learning purposes (DS/GK pooling is a useful example).
- Do not place large JavaScript blocks directly in article Markdown unless there is a strong reason.
- Keep the interaction lightweight and fast on mobile devices.
- Make buttons and controls easy to use on smartphones.
- The article must remain understandable when JavaScript is unavailable.
- Do not make critical definitions, conclusions, or exam rules available only through interaction.
- Keep visible text short and beginner-friendly.
- Add a short instruction such as `見るポイント：...` so the learner knows what to observe.
- Keep the interaction simpler than the concept it explains.

### SVG diagrams and responsive visual relationships

- Prefer inline SVG when the relative positions of nodes, arrow endpoints, branches, merges, time axes, loops or graph edges carry learning meaning, especially when ASCII diagrams require horizontal scrolling. Use semantic HTML tables or simple CSS for ordinary text, values and comparisons when sufficient. Do not retrofit all diagrams mechanically.
- Use SVG + CSS for static diagrams; add JavaScript only when learner actions materially change the state or relationships. Use a viewBox, proportional sizing (width: 100%, height: auto), a sensible maximum width and local/scoped styles. Preserve the article's learning purpose and distinguish the diagram's role from the featured image.
- Check the boundary between a teaching aid and the following heading, table or paragraph, not just the aid itself. Preserve clear visual separation using existing spacing patterns. If a following worked-result table repeats the interaction, consider a concise review table of decision rules; preserve meaningful numerical or matrix comparisons and their semantics. Check narrow-width wrapping and any intentional table scrolling (FE LRU is an example).
- Design for roughly 340 CSS pixels of available display width; verify actual content width, including padding, at 320 and 390 CSS pixel viewports and desktop. Avoid horizontal scrolling for the main diagram. Split independent comparisons into stacked panels on narrow screens instead of shrinking labels.
- Keep arrowheads and endpoints semantically correct, labels legible and consistent in size, and text separated from arrows and nodes. Aim for about 8 CSS pixels of visible clearance where practical, not a fixed SVG coordinate distance; adjust geometry before reducing font size. Check actual rendered labels for clipping and overlap.
- Route independent input arrows separately into the destination node where practical; avoid crossings that imply a connection or obscure the flow. Reposition nodes and routes before shrinking labels (example: digital signature verification).
- Use consistent colors for the same roles, with text, line weight, shape or labels as redundant cues. Provide accessible SVG names/descriptions and a text equivalent for essential information.
- Derive dynamic SVG labels, highlighted nodes and visible edges from the same state used for calculations and feedback; synchronize next/back/reset/case changes and invalid operations. Distinguish fixed parameters from changing results, and actual wait edges from pending retries. Keep the diagram close to the controls.

### Calculation and history presentation

- Place the most important changing result close to the control that changes it, especially for mobile sliders. When a full diagram cannot fit near the controls, prefer a compact synchronized summary rather than shrinking the diagram or requiring repeated scrolling. Keep the summary, diagram and detailed calculations derived from the same state.

- When intermediate calculations are the learning objective, separate paths or calculation targets, show each operation and intermediate result, then emphasize the final result. Match the diagram's color semantics and remove redundant visible cards when they serve the same purpose, while retaining accessible text. A compact result near the controls may intentionally repeat a value in a diagram or detailed calculation when each presentation serves a distinct learning purpose (immediate feedback, mechanism, or reasoning).
- For operation histories, separate the event from the before → after state when this improves clarity. Use one numbering mechanism, wrap long labels and keep the newest entry reachable. Use cards only when useful; simple histories may remain lists.

## Learning Design

A good interactive aid should usually follow this flow:

```text
operate
↓
see what changes
↓
connect the change to the meaning
```

Do not display too many controls, states, or explanations at once.

Prefer one main learning objective per interactive block.

Avoid decorative motion. Animation should only be used when it helps the learner follow a state change or relationship.

## Section-Specific Priorities

### FE

Prioritize interactions that make processing steps, algorithms, data structures, comparisons, and state changes concrete.

Especially useful for:

- Subject B pseudocode tracing;
- search and sort algorithms;
- stacks, queues, trees, and graphs;
- conditions, loops, and variable changes;
- calculation processes where the order of operations matters.

The interaction should help the learner answer: `What changes next, and why?`

### GK

Prioritize interactions that clarify the role, behavior, or distinction of AI / machine-learning concepts and help eliminate incorrect answer choices.

Especially useful for:

- activation functions;
- pooling and convolution;
- thresholds and output interpretation;
- model architecture roles;
- evaluation metrics;
- differences between similar methods.

The interaction should help the learner answer: `Which feature belongs to which concept?`

### DS

Prioritize interactions that improve interpretation of data, statistics, analysis results, and practical decision-making.

Especially useful for:

- mean / median and distributions;
- correlation and causation;
- confusion matrices and metrics;
- thresholds;
- sampling and statistical intuition;
- choosing an analysis method.

The interaction should help the learner answer: `How should this result be interpreted?`

## Shared Teaching Interaction Standard

Use this sequence when predicting the next state genuinely improves learning:

1. **Predict:** Ask one concrete question before revealing the next state.
2. **Operate:** Provide a clearly named action such as 「次へ」 or 「取り出す」.
3. **Observe:** Show the changed state and briefly identify what changed.
4. **Judge:** Connect the result to the article's exam distinction or practical interpretation.

Prediction is optional, not a required quiz for every article. A static diagram or direct manipulation may teach the concept better. Do not block the normal demonstration when a learner skips prediction.

### Help learners start and recover

- Place the exact next item or operation and the current state needed to judge it immediately beside the prediction question. Do not require remembering a reference sequence or scrolling to another panel unless that memory or tracing skill is itself the learning objective. Distinguish the upcoming operation from feedback about the previous one.
- After adding a compact prediction context or result summary, review the entire lesson for same-purpose duplicate lists, cards and pending sequences. Remove redundant displays and their unused DOM updates/styles, but retain distinct-purpose diagrams, reasoning and accessible equivalents. Prefer compact label/value rows to shrinking text on narrow screens.
- Use progressive disclosure for optional advanced settings (for example, a custom page reference sequence): keep the standard example and essential controls visible, and use a closed native details/summary with a descriptive label when appropriate. Opening or closing settings must not reset learning progress; changing a condition may reset it with clear guidance. Keep invalid inputs discoverable and provide a way to restore defaults when useful. Do not hide essential instructions or information required to answer a question.

- In the initial view, name one useful first action and what to look at after it. Use the exact visible control label and a ready-to-try starting condition where practical.
- Name controls using the same concrete terminology as the article (for example, 「ダミー作業」 rather than an abstract description of its dependency). Use the exact visible labels in instructions.
- Give the main action a clear visual emphasis within the lesson. Use a short label that describes the action. Put the resulting change and a brief reason near the control or visual being changed.
- Make reset behavior match the label and initial guidance. If a reset keeps the current conditions for comparison, describe what it resets, for example 「同じ条件で最初から」.

### Explain outputs before asking learners to interpret them

Before an interactive block displays metrics, abbreviations, scores, or calculated values that beginners may not recognize:

1. Introduce each output in plain Japanese: **what it measures**, **how it is calculated or derived**, and **why its change matters**.
2. Prefer a compact table or a few short sentences directly **before** the interactive block. Link to existing detailed articles for deeper explanations rather than repeating full lessons.
3. Give one focused observation prompt, such as 「FPを増やすとPrecisionはどう変わる？」, that connects an input to the meaning of an output.
4. Keep output labels consistent between the introductory explanation and the live results. Japanese terms can accompany English metric names.
5. Distinguish a demonstration that changes one count while holding others fixed from a comparison of predictions on the same fixed dataset. Do not imply that both are the same experiment.

Do not add an introductory table mechanically when the outputs are already familiar or clearly explained nearby. The learner should understand **what a displayed number means** before being asked to learn from its change.

### State and explanation

- Clearly distinguish **changed**, **currently selected/compared**, and **confirmed/fixed** states when those distinctions matter. Never label a changed position as a comparison unless the trace actually records comparisons.
- Describe the result in short Japanese text as well as with visual styling. Color alone must not carry meaning.
- When changing code or an intermediate calculation is central to the learning goal, show the updated code or calculation alongside the result, and make the changed part easy to identify (for example, switching a LEFT JOIN condition between ON and WHERE).
- When an action leaves the state unchanged, or a fixed example or final state prevents further progression, explain why in the lesson near the relevant control or result (for example, why a random-split comparison uses fixed months).
- Explain the scope of simplified traces: representative steps are not necessarily every comparison, assignment, or swap.
- Keep the learner's input, the displayed state, and the explanation synchronized after next, back, reset, mode changes, and boundary conditions.
- Use deterministic examples where possible, and show the initial state and final state clearly.

### Controls, accessibility, and fallbacks

- Label each input and button by its action; use semantic HTML controls and visible keyboard focus.
- Make interactive state changes understandable to screen-reader users, without excessive announcements.
- Support narrow screens and touch targets without requiring hover, precise dragging, or horizontal scrolling for the main operation.
- Provide a short static explanation or worked example when JavaScript is disabled.
- Avoid adding duplicate UI or shared-JavaScript behavior that interferes with other articles.

### Math and special-symbol display

When a lesson contains notation whose shape changes the answer (for example negation bars, superscripts, subscripts, or mathematical operators):

- Check legibility **in the rendered article, code examples, interactive aid and tables**, particularly at narrow widths. Browser logic tests alone cannot prove that the symbol looks correct on Android or iOS.
- Be cautious with Unicode combining marks (such as a separately encoded overline). They may be displaced or missing with fallback fonts. Prefer a stable display method appropriate for the context (for example a semantic NOT symbol or CSS overline), with an understandable text alternative.
- If typography affects exam meaning, add a **targeted** regression assertion for the relevant article and explicitly request a real-device visual check. A computed-style assertion validates the configured style, not how a specific phone actually draws it.
- Do not require a general font/rendering test for every lesson or retrofit unrelated articles solely to satisfy this guidance.

This is based on a confirmed Android Chrome rendering issue in the FE logical-expression lesson (site PR #619).

### Verification before merging

For every new or modified interaction, record what was actually checked and what remains unverified:

1. Initial state, normal operation, final state, reset, and mode switching if applicable.
2. Empty/full or other relevant boundary conditions; correct prediction and incorrect prediction when a quiz exists.
3. Agreement between numeric values, highlighted positions, explanatory text, and the article's exam rule.
4. Smartphone layout, keyboard operation, readable contrast, and JavaScript-disabled fallback.
5. Regression impact on other pages using the same CSS/JavaScript assets.
6. GitHub Pages build and deployed page when available. Never equate a successful commit with a successful deployment.

- When changing an existing registered lesson's DOM or UI, inspect its browser scenario and update affected assertions in the same PR. Preserve behavioral coverage; assert new visible values, relevant geometry/edge states, reset and boundaries rather than disabling obsolete checks. Review CI before recommending merge.

#### Lightweight execution and reporting

Use the checks above to support continued creation of useful CSS/JavaScript teaching aids. Keep verification proportional to the changed behavior; a new test framework or exhaustive browser matrix is not required for each article.

- Before testing, choose one representative operation and state its expected result from the article's explanation. In a browser, perform the operation and compare the visible numbers, diagram/highlights, and explanation with that expectation. For CSS-only aids, check the intended visual relationship at desktop and narrow widths.
- For interactions, also try reset and relevant boundary values or first/last steps when those controls or states exist. When changing shared assets, check a representative existing consumer as well as the changed article.
- For lessons with selects, check the main operation at 320 and 390 CSS pixels with a long visible option selected. Check that the control stays within the lesson, opens, and leaves the next action reachable. Use 320 CSS pixels as the reflow reference and 390 as an additional site test width.
- Record one representative operation in the PR as operation → expected result → observed result, with the page, tested version, browser and viewport. Include reset and a relevant boundary when they exist. Distinguish **code review only**, **browser operation checked**, and **deployed page checked**; record failures and unverified items explicitly. A screenshot alone does not establish that an operation works.
- Example report format (fill with actual observations, not assumed success): `GK confusion matrix / <commit> / <local or deployed URL, browser, viewport>: with TP fixed above zero, FP 2 -> 12 should lower Precision; observed: <result>. Reset: <result>. Boundary: <case/result>. Unverified: <items>.`
- If browser execution is unavailable, continue the implementation and report the limitation and concrete follow-up operation. Do not remove or avoid a useful teaching aid solely because that environment is unavailable, and do not describe code inspection or a passing build as an operation check.
- Keep the existing update audit as a follow-up safeguard, with code review and actual browser execution reported separately. Consider targeted automation only when repeated failures or widely reused components justify its maintenance cost; do not introduce blanket automation as a prerequisite for teaching-aid creation.

#### UI references

- [GOV.UK Design System — Button](https://design-system.service.gov.uk/components/button/) informs the main-action hierarchy and descriptive button labels.
- [W3C WAI — Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) informs the narrow-width check. [W3C WAI — Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) informs how to announce results without moving keyboard focus.

### Registered browser pilot

The shared/exclusive-lock, two-phase-commit and disk-scheduling lessons use a small opt-in UI helper. Additional FE/GK lessons, including the 2026-11 five-article interactive pilot, have their own registered browser scenarios. See the [pilot implementation and follow-up guide](../../tests/browser/README.md) for the current registry, artifacts and manual follow-up owner. Registration is opt-in, not a mandatory automation gate for every lesson.

### Exam-specific outcome

- **FE:** The learner can trace what changes next and explain why.
- **GK:** The learner can distinguish the role or behavior of similar AI concepts and reject misleading choices.
- **DS:** The learner can interpret a result and explain how changed assumptions or values affect it.
- **SG:** The learner can choose an appropriate security or workplace response and explain the decision condition. Use the SG article rules when adapting an aid.

### Comparison and prediction proximity

- When two methods produce similar intermediate states, show **the operation or invariant that distinguishes them** beside the visual, not only the resulting values. For example, insertion sort grows a sorted prefix, while left-to-right bubble sort fixes a suffix.
- Put the current state **immediately before or beside** the prediction controls, especially on narrow screens. Avoid forcing learners to scroll away from the values they must inspect.
- Check that prediction prompts do not reveal the answer in adjacent labels or status text before the learner answers. After the operation, reveal the reason and the relevant changed state.
- Keep explanations brief and preserve the existing interactive logic when the issue is presentation rather than calculation.

## When Not To Add One

Do not add an interactive aid when:

- the article is already clear from text alone;
- a static diagram communicates the idea just as well;
- the interaction would be mainly decorative;
- the controls are more complicated than the concept;
- the interaction would require knowledge beyond the target exam level;
- the mobile experience would be poor;
- the explanation of the interaction would become longer than the concept itself;
- the implementation would duplicate an existing visualizer without adding learning value.

## Standalone choice quizzes (all four themes)

When a new or substantially revised learning aid asks the learner to choose exactly one answer, independently of a simulation state, use the opt-in shared choice quiz by default. Do not add a quiz merely to satisfy this rule. A native closed confirmation-question disclosure is still a valid lighter solution; follow [answer disclosure](practice-question-answer-rules.md). Embedded prediction, ordering, multiple selection, numeric calculation, graph manipulation and simulation controls are not standalone choice quizzes. Preserve their learning-specific interactions and existing StudyDemoUI consumers. If the shared component cannot express a needed standalone behavior, explain the limitation and review a reusable extension rather than copying a page-local engine.

### Implementation contract

- Include `{% include study_choice_quiz_assets.html %}` once per consuming page. Use a unique nonempty ID, class `study-choice-quiz` and `data-study-choice-quiz` on each root. Keep the interactive child initially hidden (`study-choice-quiz__interactive`); keep `study-choice-quiz__fallback` visible until valid initialization. Never expose the answer of an unanswered question in the visible fallback: use native closed details/summary for questions.
- Inside the interactive child provide `data-counter`, `data-scenario`, `data-feedback` (role=status, aria-live=polite, aria-atomic=true), and semantic type=button controls `data-prev`, `data-next`, `data-reset`. Use the corresponding shared classes (__counter, __scenario, __feedback, __choices, __nav). See the existing consumers below rather than copying inline CSS/JS.
- Fixed choices: omit data-choice-mode; buttons have unique nonempty data-answer values. Use a script of type application/json with ID equal to the root ID plus `-data`, containing an array of objects with text, answer (string matching a button), and reason. Reference: FE software-review-inspection.
- Per-question choices: data-choice-mode="per-question"; supply a data-choice-options container and the same JSON array, with each question also containing choices (objects with unique string id, label, reason). Answer matches one id. Optional direct scene buttons use sequential data-scene indices; reference: FE facilitator.
- Markdown-owned data: data-choice-mode="disclosure" reads exactly two options per question, a paragraph followed by a list with ア：/イ： labels and a closed details whose explanation starts with 正解：ア or 正解：イ. data-choice-mode="fixed-disclosure" reads the preceding paragraph and closed details with data-quiz-answer matching a fixed button. In both modes use data-question-count and preserve the direct sibling structure after Jekyll rendering. References: FE command-and-control and CIO. Prefer these modes where an existing compatible fallback is the single source of truth; do not rewrite incompatible content solely to fit the parser.
- Optional data-scored="true" preserves forward-only scoring, one accepted answer per question and full restart. Add study-choice-quiz--scored; provide tabindex="-1" on the scenario for navigation focus, hide prev and initially hide next, and label reset 最初からやり直す. Do not combine scoring with direct scene jumps. Optional data-focus-next="true" moves focus to next/reset after answering; do not assume this is required in every quiz. Reference: FE router-bridge-repeater-gateway. Ordinary mode permits re-selection and retry; final next returns to the beginning.
- Keep question content and explanations in the article, not the shared engine. Preserve choice ordering, answer keys and reasoning, including distractor-specific reasons where meaningful. JSON content must be valid and must not contain raw script-closing text; never inject question strings as HTML. Validate the built page; no global loader, third-party dependency or tracking.

### Acceptance and advisory check

Use shared styles for wrapping, 44px controls, explicit textual correct/incorrect feedback and focus. Check 320/390/1280px, light/dark, keyboard, next/back or scored progression, reset, final question, locked duplicate input if scored, independent instances, and JavaScript-disabled/failed-initialization fallback. Register a deterministic browser scenario for new shared consumers when practical and report uncovered behavior. Keep the existing answer disclosure checks. The shared implementation has passed FE pilot browser scenarios; actual device and screen-reader review and other-theme adoption remain separate.

The advisory checker `python scripts/check_choice_quiz_usage.py --base <base> --head <head>` reports newly introduced standalone-quiz-like markers or changed shared roots requiring review. A warning is a prompt to inspect scope, not a failure or proof of an incompatible quiz. Record the decision in the PR; no automatic conversion or blanket enforcement. Source heuristics cannot prove full coverage or successful initialization. The cross-article inventory and migration evidence remain in the private audit workspace.

## Maintenance And Consistency

When adding a new interaction:

- check whether a similar component already exists in `assets/js/*-visualizer.js` or `assets/css/*-visualizer.css`;
- extend existing patterns and class naming where practical;
- keep section-specific styles visually consistent with existing FE / GK / DS interactive aids;
- avoid introducing a new interaction style for every article;
- confirm that the page remains readable in both desktop and smartphone layouts;
- after implementation, confirm that the GitHub Pages build succeeds when possible.

## Final Self-Check

For a new article or substantial article update, confirm that:

- interactive / visual learning value was considered;
- the lightest useful format was chosen: text, static diagram, or interaction;
- an interactive proposal was made when changing values, states, order, or conditions would materially improve understanding;
- the interaction, if added, has one clear learning objective;
- the interaction supports the article's exam judgment or practical interpretation;
- the article still makes sense without JavaScript;
- the controls are usable on mobile;
- the interaction is not merely decorative.

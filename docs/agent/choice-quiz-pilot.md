# Shared choice quiz pilot — 2026-12-13 JST

Status: initial implementation and six FE quiz migrations merged; operational guidance is in [interactive learning rules](interactive-learning-rules.md#standalone-choice-quizzes-all-four-themes). Owner: site maintenance. Audit owns cross-article inventory and migration evidence. Remaining independent acceptance, inventory coverage and legacy asset cleanup are tracked separately. Canonical learning rules remain [interactive learning](interactive-learning-rules.md) and [answer disclosure](practice-question-answer-rules.md).

## Motivation and observed baseline

User accepted the inspection article's new role cards and quiz appearance on a phone, and requested consistent quiz formats across articles. The older review-method comparison table still scrolls horizontally in the supplied screenshot; handle that article-specific table separately. No private screenshots are stored.

Source snapshot: dde41c15623dd104a935f16a6cdb4525bf59f65e. The FE [inspection article](../../pages/fe/software-review-inspection.md), blob 35c310c9589b5cbe4bf0fcff08f63652fed481c0, contains two choice quizzes with shared page-local CSS, separate inline initialization, four and five choices, immediate text feedback, previous/next/reset, and fallback. The existing [browser pilot](../../tests/browser/README.md) describes StudyDemoUI, an opt-in helper for existing simulations. Preserve it and its consumers. Initial inspection of SG social engineering and DS boxplot found no matching quiz markers in the inspected source; GK confusion matrix loads a specialized visualizer. This is not an exhaustive census; GitHub keyword search for quiz returned no results and cannot establish absence.

## Scope and inventory

Cover FE, SG, DS and GK. Classify each actual widget, not merely pages containing the heading: standalone single-choice, true/false, multiple-choice, embedded prediction, simulation, static answer disclosure, unknown. Only standalone single-choice and compatible true/false are initial migration targets. Preserve embedded prediction, multi-select semantics, numeric input and specialized graph/algorithm controls. Keep static disclosure independent. Inventory from a pinned complete Git tree/checkout, record path, permalink, blob, widget ID, choice count, feedback/navigation/reset/fallback, asset dependencies, registered browser tests and candidate status. Report inaccessible paths and manual review cases, do not infer no quiz from missing markers. Deduplicate by page and widget separately.

## Proposed contract

- One question at a time, heading and progress (問題 n / N), explicit prompt, semantic buttons, clear selected state; allow variable choice counts.
- Answers initially hidden; after selection display correctness in words as well as color, correct answer and explanatory reason adjacent to controls. No answer leakage from nearby state. Preserve question text, answer key, option ordering and learning objective during UI-only migration.
- Previous, next and retry-current-question; reset current selection and feedback on navigation. At final question use explicit return-to-start wording. No forced scoring or automatic advance. State isolated per instance; multiple widgets on one page supported.
- Responsive stacked choices on narrow screens, wrapping long Japanese/English labels, touch targets at least 44px, visible focus, status announcement, sufficient contrast in light and dark environments. No page-level horizontal overflow. Use existing site patterns and avoid global CSS changes.
- Static fallback with closed native answer disclosure where a question is posed. Do not hide fallback until initialization succeeds. No external libraries, network calls, analytics or HTML injection from question data. Keep the page useful without JavaScript.
- Prefer one opt-in shared asset pair, loaded once per consuming page; check existing StudyDemoUI assets before choosing file names or dependencies. Article owns question data. No global layout loader initially. Scope CSS and JS to explicit roots.

## Rollout and acceptance

1. Complete and review inventory with audit owner; freeze representative cases and baseline behaviors.
2. Implement opt-in component and deterministic tests; first migrate the two inspection quizzes together (multiple independent instances), preserving their original content. Compare existing helper and reuse rather than duplicate if suitable.
3. Verify actual Jekyll output and registered browser scenarios at 320, 390 and 1280px, light/dark, keyboard and JS-disabled fallback; correct/incorrect, first/last, next/back/reset, long labels, two-widget isolation and initialization failure. Check existing helper consumers and answer-disclosure audit. Record actual checks and unrun items separately.
4. Choose one eligible existing article per other category after inventory; compare with baseline and obtain user review. Do not manufacture quiz examples just to meet a category quota.
5. Migrate small reviewed batches, preserve stable URLs and learning content, inspect open PRs and guards before each batch. Roll back individual opt-in changes if regression; do not remove legacy assets until consumers are verified.
6. After evidence, update the canonical interactive-learning guide (all four themes) and instruction regression; add advisory detection for newly introduced incompatible standalone quiz markup before considering enforcement. Do not prohibit specialized teaching aids.

Parallel-work check: open site PR #1325 changes mobile-layout workflow, selection script, tests and mobile-layout pilot doc, not this proposal. EC-OGP-01 remains active; no OGP/eyecatch changes proposed. Recheck before implementation. No article changes, screenshot publication, schedule changes or deployment in this planning PR. Complete corpus inventory, code implementation, browser tests and user acceptance of shared component are pending.

## 2026-12-15 follow-up

Site PRs #1334, #1337, #1340, #1343, #1345 merged; audit #143 run 49453830304 verified six opt-in roots on five FE pages and two remaining ordering candidates (RFI/RFP procurement and three-tier processing). Ordering is deliberately outside standalone choice scope. 102 audit tests passed; latest pinned scan is 02511812314115689b9ec93571c7261e45c957da, not an exhaustive semantic census. All four themes use the same authoring policy. No SG/DS/GK consumer has been verified by this scan; do not invent examples to fill quotas. Real-device/screen-reader checks, legacy asset reference audit, and independent instruction regression remain open. Advisory check implementation is proposed in the follow-up PR, not a mandatory migration gate.

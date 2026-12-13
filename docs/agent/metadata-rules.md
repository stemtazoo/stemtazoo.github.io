# Shared Metadata Writing Rules

This is the canonical description-writing policy for SG, FE, DS, and GK. Required fields, formats, grouping, and date semantics remain in each theme's front-matter guide.

## Description

When creating or revising the `description` field in front matter:

- Do not use boilerplate descriptions that could fit any article.
- Avoid generic phrases such as `初心者向けにわかりやすく解説します`, `基本から整理します`, `試験対策として重要なポイントを解説します`, or `この記事では〜について説明します`.
- The description must summarize the article-specific learning value.
- Include at least one concrete element from the article, such as the main judgment criterion, a common misunderstanding, a distinction from a similar term, a typical exam trap, a practical use case, or the type of question where the concept appears.
- Prefer roughly 120-160 Japanese characters when natural, especially for pages that were previously flagged for short descriptions. Do not simply lengthen the description by adding filler.
- Do not repeat the title with minor wording changes.
- Make each description unique enough that it could not be reused for another article without editing.
- Do not make the description look like a bullet list.
- Do not contradict the page title or page scope.
- Where the theme disallows an identical body sentence, write the introduction separately rather than copying metadata.

Use the theme-specific guidance and examples in its front-matter file.

## Reader-first writing procedure

1. Read the actual page, especially its opening conclusion, main examples, comparison tables and exam judgment criteria. Identify the primary reader question (definition, distinction, calculation, procedure, or practical use). Use observed query data when available; otherwise label search intent as inferred.
2. Put the concept and its essential answer or distinguishing feature in the first sentence. The opening should remain useful if a mobile snippet is truncated. Do not withhold the answer to induce a click.
3. Add one or two concrete learning benefits supported by the current body: a comparison criterion, worked calculation, typical mistake, or genuinely present interactive exercise. Do not promise examples, code, coverage or outcomes absent from the page.
4. Write natural Japanese, usually two or three concise sentences. Use standard terminology and an abbreviation where useful; do not stuff variants, repeat the title, add generic calls to action, or force exam names into every sentence.
5. Review the title and description together for scope, factual accuracy, distinctiveness from nearby articles, and readability. A concise accurate description is preferable to padding. The 120–160 Japanese-character range is a site editorial preference, not a Google/Bing ranking threshold or guaranteed display length. Under 80 and 80–119 are inventory review bands, not mandatory repairs.

Adapt the opening to intent rather than enforcing one universal template:

- Definition: what it is and the mechanism that distinguishes it.
- Comparison: the actual distinction or decision criterion, not merely a list of terms.
- Calculation: what is calculated, the relevant inputs or rule, and a common mistake.
- Procedure: the goal and decisive steps or conditions.
- Practical/interactive: what the learner can actually try, observe or decide.

## Review and measurement

- Use the existing description inventory as a candidate generator; exclude intentional redirects from article edits. Confirm current source and, when available, generated HTML (one accurate meta description), not stale crawler reports alone.
- Prioritize missing, misleading or reusable descriptions, then useful improvements on pages with sufficient relevant impressions. Check ongoing title, image, content and indexing experiments before changing either treatment or control pages.
- For a description-only pilot, record original/revised text, source revision, deployment and crawl evidence, and comparable pre/post windows. Keep body, title, URL and image unchanged; follow theme date semantics for meaningful metadata revisions. Track Google and Bing separately, impressions, clicks, CTR, position, query/device mix and observed snippets where obtainable. Do not infer causation or assume the supplied meta text was displayed. Report missing baseline data, concurrent changes and low sample sizes explicitly.
- Automated length, missing, exact-duplicate and phrase checks are review cues; semantic accuracy and reader usefulness require editorial review.

## Evidence and applicability (reviewed 2026-12-13)

- [Google Search Central: Control your snippets in search results](https://developers.google.com/search/docs/appearance/snippet): unique, accurate, human-readable descriptions; query-dependent snippets primarily drawn from page content; display truncation depends on device width. No fixed description length limit.
- [Microsoft Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a): missing, duplicate or overly short metadata may affect discovery, ranking and grounding eligibility. This is not a guarantee of improvement.
- [Cutrell and Guan, 2007, Microsoft Research](https://www.microsoft.com/en-us/research/publication/what-are-you-looking-for-an-eye-tracking-study-of-information-usage-in-web-search/): additional snippet information helped informational tasks but hurt navigational tasks.
- [Microsoft Research, What snippet size is needed in mobile web search? (2017)](https://www.microsoft.com/en-us/research/publication/snippet-size-needed-mobile-web-search/): longer mobile snippets increased search time without better accuracy for informational tasks in the study.
- [Maxwell, Azzopardi and Moshfeghi, SIGIR 2017](https://eprints.gla.ac.uk/145412/), DOI 10.1145/3077136.3080824: 53-participant experiment found preference for longer summaries, similar relevance-identification performance and more clicks on both relevant and irrelevant results.

The studies concern displayed search snippets, not Japanese meta-description character thresholds or current search ranking algorithms. Front-loading, intent-specific phrasing and avoiding padding are editorial applications, not experimentally established site-specific causal effects.

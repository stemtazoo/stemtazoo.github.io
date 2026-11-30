# FE Content Rules

This file is written in English for Codex readability. However, FE article content must be written in Japanese unless the user explicitly requests otherwise.

Use these rules when creating or editing 基本情報技術者試験 (FE) articles under `pages/fe`.

Always check the related rule files as needed:

- AI search / grounding-oriented readability: `docs/agent/ai-search-content-rules.md`
- Normal article structure: `docs/agent/fe-article-template.md`
- Front matter: `docs/agent/fe-frontmatter-rules.md`
- Tags: `docs/agent/fe-tag-rules.md`
- GitHub Pages / Liquid compatibility: `docs/agent/github-pages-compat.md`
- Theme and layout consistency: `docs/agent/theme-consistency.md`
- Interactive learning / visualizers: `docs/agent/interactive-learning-rules.md`
- Existing-content audits / source and freshness reviews: `docs/agent/fe-audit-rules.md`

## FE Article Scope

- FE articles are placed under `pages/fe/`.
- FE articles must be written in Japanese unless the user explicitly requests otherwise.
- Normal FE articles should focus on one term or one concept per page.
- Explain concepts for beginner learners preparing for the 基本情報技術者試験.
- Prioritize `how to judge in 科目A` and, only when directly relevant, `how to read/use it in 科目B` over broad textbook-style explanations.
- Match the structure, granularity, and wording style of existing `pages/fe` articles.
- Use GitHub Pages-compatible Markdown and simple Liquid.

## Explanation Policy

FE articles should help readers solve exam questions, not merely memorize definitions.

- Start with the practical conclusion a beginner should remember.
- Explain intuition before strict definitions or edge cases.
- For algorithms, data structures, programming, and pseudocode topics, connect the concept to 科目A answer-choice judgment and 科目B trace/reading tasks.
- For law, management, strategy, audit, service-management, general hardware, and general OS terminology, do not force a 科目B section when the connection is only indirect.
- Avoid deep specialist explanations that do not help FE exam judgment.
- Use article-facing Japanese phrases naturally when they fit, such as `科目Aでは〜`, `科目Bでは〜`, `選択肢では〜に注意`, and `〜と〜を混同しない`.

## Readability And Information Density

Keep technical detail, exam judgment conditions, and meaningful examples intact, but make the **role of each explanation** easy to scan on mobile.

- When a paragraph mixes a learner question, instructions, an answer, assumptions, and limitations, separate those roles instead of increasing global spacing or shortening the technical explanation.
- Use **short prose** for intuition and causal explanation, **numbered steps** only for actions or ordered calculations, **bullets** for assumptions/features/exceptions, and **tables** for genuine side-by-side distinctions. Do not force a list or a numbered heading into every article.
- For an interactive aid, a compact question followed by **predict → operate → observe → judge** usually helps. Put assumptions and simplified-model boundaries near the aid; do not hide them or reveal the answer prematurely when prediction matters.
- Avoid repeating full instructions before and inside a demo. Keep one concise orientation, then let control labels and current-state feedback guide the learner.
- For a standalone FE interactive lesson, prefer an external Markdown H3 (`### 触って覚える：…`) immediately before the lesson, rather than repeating the title inside the control panel. Keep it under the relevant existing H2; do not force this heading on small inline illustrations or rewrite unrelated existing lessons. This pattern was confirmed by the user on the floating-point series (site PRs #995 and #1000).
- Prefer natural breathing space and one focused emphasis over multiple decorative cards or highlighted boxes. Preserve existing CSS, JS, focus accessibility, and the relationship between inputs, changing results, and explanations.
- Do not treat raw paragraph length as a defect by itself. Preserve necessary narrative when splitting would interrupt the reasoning.
- When revising dense text, compare the original and revised meaning, verify that no conditions or caveats disappeared, and inspect rendered Markdown lists on a narrow screen when available. Report source checks separately from live browser checks.

These decisions are informed by the 2026-11 FE mobile readability pilots (site PRs #605 and #606); they are guidance, not a mandatory template or a request to rewrite every article.

## Subject B Scope And Relevance

Use the official IPA examination scope when deciding whether an FE article should include a `## 科目Bでどう使う？` section.

As of Examination Guidelines Ver.5.6, applicable from October 2026, Subject B covers the following five areas:

1. General programming
   - understanding program requirements, including input, output, processing, data structures, and algorithms
   - implementing programs based on language specifications
   - reading and modifying existing programs
   - tracing processing flow and changes in variables
   - program testing, debugging, and considering corrections
   - FE Subject B uses pseudocode

2. Basic program-processing elements
   - types, variables, arrays, and assignment
   - arithmetic, comparison, and logical operations
   - selection and repetition
   - procedure and function calls

3. Data structures and algorithms
   - recursion
   - stacks and queues
   - trees, graphs, and linked lists
   - sorting and string processing

4. Application of programming to other fields
   - programs using mathematics, data science, AI, or similar fields as their subject matter

5. Information security
   - physical, technical, and organizational security controls
   - malware protection
   - backups
   - log collection and monitoring
   - secure information transfer
   - vulnerability management
   - user access management
   - operational security checks

Official reference:

- [IPA：試験要綱 Ver.5.6](https://www.ipa.go.jp/shiken/syllabus/rcu1hd00000141gq-att/youkou_ver5_6.pdf)

### When To Add A Subject B Section

Add `## 科目Bでどう使う？` only when the article provides a concrete judgment rule or reading skill that directly helps solve Subject B problems.

Typical qualifying cases include topics that help readers:

- trace pseudocode and follow changes in variables;
- understand conditions, loops, arrays, functions, and recursion;
- read or modify an existing program;
- identify a bug or determine how to correct it;
- understand stacks, queues, trees, graphs, linked lists, sorting, or string processing;
- interpret programs based on mathematics, data science, or AI;
- judge security controls, logs, access management, backups, vulnerabilities, malware protection, or secure data transfer.

A valid Subject B section must explain at least one concrete item such as:

- what must be traced in pseudocode;
- which variables, indexes, conditions, loops, or data structures must be followed;
- which algorithmic judgment is required;
- how a bug or correction should be identified;
- which information-security control should be selected and why.

### When Not To Add A Subject B Section

Do not add a Subject B section when:

- the topic is mainly a Subject A terminology question;
- its connection to Subject B is only indirect background knowledge;
- the section would merely say that the topic might appear in a scenario;
- no concrete pseudocode-reading, algorithmic, debugging, or security judgment can be explained;
- the topic belongs mainly to business strategy, accounting, system audit, project management, service management, or general product knowledge.

For such topics, strengthen the Subject A explanation instead, especially comparisons with similar terms and clues for eliminating incorrect answer choices.

### Subject B Decision Process

Before adding a Subject B section, check the following:

1. Is the topic explicitly included in one of the five official Subject B areas?
2. Does understanding it help solve a concrete pseudocode, algorithm, debugging, or security problem?
3. Can the article provide a specific Subject B judgment criterion rather than only background information?
4. Would the section still be useful without relying on a hypothetical statement such as `this may appear in a long question`?

If the answer to questions 2 and 3 is no, omit the Subject B section and use `## どんな場面で使う？` or strengthen `## 科目Aでどう出る？` instead.

## Source Quality Principle

Primary and official sources support FE articles, but adding references is not itself a content goal.

- Prefer primary or official sources when they materially improve correctness, freshness, authority, or exam judgment.
- For current laws, standards, specifications, public guidance, and examination scope, prefer the latest official version.
- For the historical origin of a method or concept, use the original paper, book, proposer, or responsible organization when that provenance is useful.
- Do not add specialist source detail that makes a beginner article harder to understand.
- Do not create a dedicated source heading mechanically; integrate references in the lightest form that supports the article.
- Do not create a new article merely because a source review reveals a related term.
- When reviewing multiple existing articles, checking source freshness, duplicates, syllabus alignment, internal links, structure, or content gaps, read `docs/agent/fe-audit-rules.md` before editing.
- An audit-driven edit must still follow this file, the FE article template, front-matter rules, tag rules, and all relevant repository-wide rules. The audit rules never override article-quality requirements.

## Official Links

Do not write raw URLs in article bodies.

Bad:

```md
https://www.ipa.go.jp/shiken/kubun/fe.html
```

Good:

```md
[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html)
```

For official references:

- Prefer official IPA sources.
- Use the IPA FE exam page as the stable official entry point.
- When possible, explain how the article topic connects to the FE syllabus or official exam scope.
- Do not simply paste the same generic official-link sentence into every article.
- Avoid awkward repeated wording such as `確認できるシラバスで確認できます`.
- Keep official-reference paragraphs short and relevant to the article topic.

Preferred wording examples:

```md
公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。
```

```md
このテーマは、基本情報技術者試験の「アルゴリズムとプログラミング」や「データ構造」と関係が深い内容です。公式の出題範囲やシラバスは、[IPA：基本情報技術者試験](https://www.ipa.go.jp/shiken/kubun/fe.html) から確認できます。
```

For algorithm and data-structure articles:

- Mention the connection to `アルゴリズムとプログラミング`.
- Mention `データ構造` when relevant.
- Keep the official-link paragraph short.

### Current And Historical Official Sources

Use `docs/agent/primary-source-audit-rules.md` for latest-version checks, current-versus-historical handling, and repository-wide supersession sweeps. Apply those rules without weakening this theme's article structure, beginner readability, or exam judgment value.

## FE Index Listing

The FE index page `/fe/` uses `fe_section`, `fe_subsection`, and `fe_order` to list pages.

When adding new FE articles:

- Make sure the article appears under the intended section on `/fe/`.
- Use `fe_order` spacing such as `10`, `20`, `30`, etc.
- Keep related topics close together.
- Do not omit `fe_section`, `fe_subsection`, or `fe_order` on normal FE articles.

Suggested examples:

| File | `fe_section` | `fe_subsection` | `fe_order` |
|---|---|---|---:|
| `array.md` | `科目B対策` | `データ構造` | `10` |
| `stack.md` | `科目B対策` | `データ構造` | `20` |
| `queue.md` | `科目B対策` | `データ構造` | `30` |
| `linear-search.md` | `科目B対策` | `アルゴリズム` | `40` |
| `binary-search.md` | `科目B対策` | `アルゴリズム` | `50` |

## FE Article Footer

Normal FE articles should end with:

```liquid
{% include fe_article_footer.html %}
```

Rules for `_includes/fe_article_footer.html`:

- Related articles must be limited to pages whose `tags` contain `fe`.
- Do not show DS, SG, or GK articles in FE related articles.
- When matching related articles, ignore the base tag `fe` itself and match using concrete tags such as `algorithm` or `data-structure`.
- Ignore category tags (`fe-technology`, `fe-management`, `fe-strategy`, `fe-security`) as well; sharing a broad category is not a useful related-article match.
- When `related_articles` supplies valid FE URLs, display that ordered list (up to five), without padding it with automatic matches. Use automatic matching only when no valid specified URL remains.
- Automatic matches require a shared topic tag. Prefer the same section/subsection, then other FE pages, in `fe_order` order; never match on subsection alone.
- Keep the `基本情報技術者トップに戻る` link.
- Do not break the Jekyll build if there are no related articles.
- The related-article filter should include an FE guard such as `{% raw %}{% if p.tags contains "fe" %}{% endraw %}`.

## Markdown Rendering Rules

When creating or editing FE articles under `pages/fe`, keep Markdown safe for GitHub Pages.

- Insert blank lines before and after headings, lists, tables, code fences, and horizontal rules.
- Markdown tables must include a header separator row.
- Official links and internal links must be clickable Markdown links, not raw plain-text URLs.
- Do not duplicate `prev` / `next` as visible body text.
- Do not allow front matter keys such as `description`, `tags`, `fe_section`, `fe_subsection`, or `fe_order` to leak into the article body.

## Build And Display Checks

After creating or editing FE articles or FE includes:

- Run the Jekyll build if possible.
- Confirm that the build passes.
- Confirm that `/fe/` lists the new articles.
- Confirm that FE article related links do not include DS / SG / GK pages.
- Confirm that official links render as clickable Markdown links.

## Final Self-Check Before Saving

Before saving an FE article, check that:

- the body is Japanese unless the user explicitly requested another language;
- the article has a clear role compared with similar FE and cross-theme pages;
- the article focuses on one term or one concept;
- the title describes the article's own concept and is not mechanically derived from distractors in the source example question;
- the title would still make sense if the original example question were removed;
- 科目A judgment is addressed;
- 科目B reading/use is included only when it directly meets the official scope and provides a concrete solving skill;
- weak or background-only Subject B references are omitted;
- official links are Markdown links and are not generic copy-paste boilerplate;
- `fe_section`, `fe_subsection`, and `fe_order` are present for normal FE articles;
- interactive / visual learning value has been considered according to `docs/agent/interactive-learning-rules.md`;
- if changing values, states, order, or conditions would materially improve understanding, an interactive aid has been implemented or proposed;
- the footer include is present on normal FE articles;
- front matter is valid YAML and metadata is not visible in the body.

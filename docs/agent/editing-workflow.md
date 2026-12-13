# Editing And Verification Workflow

Read for site troubleshooting, content-architecture changes, metadata repairs, or repository updates. Section-specific navigation rules control whether prev/next changes are allowed.

## Safe browser verification (AdSense)

For owner/agent development, screenshot and repeated interaction checks, prefer a local or isolated preview build without AdSense. For production URL checks use a dedicated browser profile with ad network blocking enabled before navigation. Automated browser contexts must block ad requests before the first navigation (including service-worker bypass where supported); verify network evidence rather than just absence of visible ads. If blocking cannot be verified, use source/static HTML checks or an ad-free local build and mark live browser checks pending. Never click live ads, deliberately reload to generate impressions, or hide loaded ad units with CSS. Do not modify production AdSense code, canonical URLs, or crawler behavior merely to enable test mode. Ordinary reader traffic is unchanged. Record environment, blocking method, actual checks and limitations; an ad-free check is not proof of live ad layout. See [Google invalid traffic FAQ](https://support.google.com/adsense/answer/1348754?hl=ja) and [ad code policy](https://support.google.com/adsense/answer/1354736?hl=ja).

## Pre-publication privacy and secrets check

Before pushing new or updated articles or their assets to this public repository, or uploading associated files to public hosting, check the changed material for unintended disclosure. A public branch or externally hosted source file can expose content even before merge or deployment.

- Review body text, code, logs, links, front matter, images/OGP and attachments as applicable. Prefer fictional examples over real personal, customer or internal data. Preserve necessary, legitimate public attribution. Never include live credentials, restricted sharing links, or non-public personal or internal data merely to illustrate a topic.
- Check the actual shared image or document, not just its rendered crop. For screenshots, check account and browser chrome and notifications; for PDFs, datasets and rendered HTML, check relevant hidden or embedded data. If an applicable source cannot be inspected, do not mark this check cleared.
- Use the [audit procedure and changed-article scanner](https://github.com/stemtazoo/study-site-audit/blob/main/docs/workflow/article-publication-privacy.md) where accessible. Candidate detection supplements manual review and does not cover every file type. If the private audit repo is unavailable, check the changed material manually and note that the scanner was not run.
- Document only scope, outcome, and unresolved items. Do not copy private values, restricted URLs or original screenshots into a PR or logs. Keep unresolved sensitive changes out of the public branch; if disclosure already happened, notify the owner without reproducing the sensitive material.

## Editing Strategy

When fixing site issues:

1. Reproduce the issue from logs or local build.
2. Identify whether the problem is content, front matter, include logic, layout logic, or GitHub Pages version compatibility.
3. Make the smallest robust fix first.
4. Rebuild locally when possible.
5. Treat GitHub Actions confirmation as final for Pages compatibility.

When fixing or improving content architecture:

1. Identify the affected theme and content area.
2. Search for related or similar existing pages.
3. Decide whether the best fix is a new article, an existing article update, a comparison page, a summary page, a category/index update, or internal-link improvement.
4. Make the smallest robust change that improves both reader usefulness and site structure.
5. Rebuild locally when possible.
6. Treat GitHub Actions confirmation as final for Pages compatibility.

## Front Matter And Encoding

For description-writing policy, use `docs/agent/metadata-rules.md`; section-specific field requirements remain in each front-matter guide.

- Preserve readable Japanese text and use UTF-8.
- If terminal output looks garbled, verify file contents before assuming the file itself is broken.
- Be careful when editing `layout`, `title`, `description`, `permalink`, `tags`, theme-specific ordering fields such as `gk_section` / `gk_order`, and navigation fields such as `prev` / `next`.
- Do not rename or remove front matter keys that includes depend on without updating those includes.
- For new or updated articles, keep `title` aligned with the article scope, make `description` specific and distinct from similar pages, keep `permalink` stable and role-appropriate, and choose `tags` that support category and index behavior.
- For article pages where `last_modified_at` is already used for display, update `last_modified_at` in front matter when you modify the article content. Use `YYYY-MM-DD` format (example: `2026-05-06`).
- For newly added articles, always set `last_modified_at` in front matter at creation time to avoid missing update-date metadata.
- Update `prev` / `next` only when it improves the learning flow.
- Layouts may fall back to `page.date` when `last_modified_at` is missing, but this is only a fallback; preferred source is explicit `last_modified_at`.

## Rendered article text audit

After a Jekyll build, run `python scripts/audit_rendered_content.py --site _site`.
The Pages workflow runs this check before upload and saves
`artifacts/rendered-content-audit.json` as the `rendered-content-audit` Actions artifact.
This build-coupled check covers FE, GK, DS, and SG HTML, including `/pages/<theme>/`
fallback output when a broken header prevents the intended permalink.

Review candidates for literal `\n` / `\r\n` / `\r`, multiple front-matter keys
near the opening, unresolved Liquid, and escaped HTML tags in article text.
Also check tool-output truncation markers and pipe-delimited Markdown table rows
that remain plain text. A clean candidate report is not proof that every section
or table survived an edit; verify the complete changed region in the source diff
and rendered output. Never write abbreviated tool output back into a source file.
Preformatted/code examples, scripts, styles, templates, and explicitly hidden regions
are excluded. A normal LF or CRLF line ending is not a displayed escape sequence.
Intentional syntax explanations outside code can still be candidates: inspect the
rendered page before deciding to fix anything. Do not remove useful code examples.

Escape matching uses token boundaries so TeX commands such as `\rho`, `\right`,
and `\nabla` do not count as newline escapes. An escape immediately followed by
an ASCII letter may be missed; this check is not exhaustive. Body-less Jekyll
redirects with matching HTTP(S) canonical and refresh destinations are recognized
without a missing-body warning. This does not verify the destination's availability;
missing or conflicting redirect metadata still requires review.

Candidates produce warnings and a report, not deployment failures. A missing build
directory or scan error is an execution failure, not a clean audit. Inspect the report
after deployment; a passing build or zero candidates does not prove correct layout.
This parser does not evaluate CSS, JavaScript, responsive layout, or all malformed
HTML. Keep the browser verification in the interactive-learning guide, and report
code inspection, rendered-HTML checks, and browser operation separately.

For new or updated study pages, review the rendered `<title>` including the site-name suffix. The audit reports titles of 70 or more Unicode characters and lists every title-length warning in the Actions log. Treat this as a Bing-oriented review cue, not a universal ranking limit. Check current rendered output and existing `_data/seo_title_overrides.yml` before shortening; preserve the visible H1 and article scope, and use a concise search-only override when appropriate. Do not re-edit already resolved pages solely because a crawler report is stale. Existing warnings remain nonblocking.

Run `python -m unittest discover -s tests -p 'test_rendered_content.py' -v`
when modifying the detector. Cross-article audit decisions remain in study-site-audit;
this check lives here because it reads the exact Jekyll build output.

## Rendered URL integrity audit

After the Jekyll build and agent-resource generation, run
`python scripts/audit_rendered_urls.py --site _site` and inspect
`artifacts/rendered-url-audit.json`. The PR workflow **Rendered URL integrity**
builds a preview, runs the URL fixture tests and uploads
`rendered-url-preview-audit` (14-day retention). The Pages workflow separately
runs the audit on the deployment build and uploads `rendered-url-audit`.
Review both when relevant; preview success is not proof of deployment.

The PR check fails for missing study-link/redirect targets, redirect loops,
duplicate sitemap entries and missing sitemap targets. Other candidates require
review, not automatic editing. The production audit is nonblocking; inspect
individual step outcomes and distinguish failed/unrun checks from zero findings.
Branch protection is separate. The static check covers study-to-study HTML links
and sitemap consistency; it does not verify live HTTP, headers, robots.txt,
JavaScript, fragments, external links or Google indexing.

When merging articles, retain intended old URL transfers, update internal links
to confirmed canonical articles, and exclude transfer-only entries from indexes.
Do not guess source filenames from permalinks: inspect the actual front matter
and directory inventory if search is incomplete. Remove obsolete self-references
rather than mechanically substituting URLs. Historical posts sharing a filename
slug need distinct explicit permalinks; preserve the currently served old URL
using deployed build evidence before separating colliding posts. Do not change
global permalink settings merely to repair individual collisions.

When changing the detector, run
`python -m unittest discover -s tests -p 'test_rendered_urls.py' -v`.
Record commit, Actions run, scope, counts, failures and remaining limits;
keep project-specific audit history in study-site-audit. A zero finding count
only applies to the implemented checks, not all site or SEO defects.

## Communication Preferences

- Explain build failures using the actual failing file and line when available.
- Mention when a fix is specifically for GitHub Pages compatibility rather than for local Jekyll.
- Prefer concise Japanese explanations unless the user switches language.
- If there is a tradeoff between cleaner code and older GitHub Pages compatibility, call that out explicitly.

## Commit Guidance

Prefer small, focused commits with messages that explain the intent clearly.
When responding to instructions from Visual Studio Code, include a suggested GitHub commit message at the end of the final response.

Examples:

- `Fix GitHub Pages Liquid compatibility in GK footer`
- `Stabilize SG index Liquid conditions for older Jekyll`
- `Unify theme footer navigation behavior`

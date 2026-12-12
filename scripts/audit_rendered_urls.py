#!/usr/bin/env python3
"""Read-only audit of built HTML and sitemap; findings are review candidates."""
import argparse
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from xml.etree import ElementTree as ET

ORIGIN = "https://stemtazoo.github.io"
THEMES = {"fe", "gk", "ds", "sg"}


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.canonicals = []
        self.refreshes = []
        self.noindex = False
        self.links = []
        self.base = None
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonicals.append(a.get("href", ""))
        if tag == "meta":
            if a.get("name", "").lower() in {"robots", "googlebot"}:
                self.noindex |= bool(re.search(r"\b(?:noindex|none)\b", a.get("content", ""), re.I))
            if a.get("http-equiv", "").lower() == "refresh":
                match = re.fullmatch(r"\s*\d+(?:\.\d+)?\s*;\s*url\s*=\s*(.+?)\s*", a.get("content", ""), re.I)
                self.refreshes.append(match.group(1).strip("'\"") if match else "")
        if tag == "a" and "href" in a:
            self.links.append(a["href"])
        if tag == "base" and self.base is None:
            self.base = a.get("href")


def local_path(url, base=ORIGIN + "/"):
    """Return same-origin path only, preserving trailing slash for diagnostics."""
    try:
        p = urlsplit(urljoin(base, url))
        if p.scheme != "https" or p.netloc.lower() != urlsplit(ORIGIN).netloc:
            return None
        return unquote(p.path or "/")
    except ValueError:
        return None


def public_path(path, root):
    rel = path.relative_to(root).as_posix()
    return "/" + (rel[:-len("index.html")] if rel == "index.html" or rel.endswith("/index.html") else rel)


def scan(root):
    if not root.is_dir():
        raise ValueError("Build directory does not exist")
    files = {"/" + p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
    html = sorted(root.rglob("*.html"))
    pages = {public_path(p, root): Page(p.read_text(encoding="utf-8")) for p in html}
    study = {p for p in pages if p.split("/")[1] in THEMES}
    if not study:
        raise ValueError("No study HTML found")
    tree = ET.parse(root / "sitemap.xml")
    if tree.getroot().tag != "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset":
        raise ValueError("Expected a sitemap URL set")
    entries = [e.text.strip() for e in tree.getroot().findall("{*}url/{*}loc") if e.text and e.text.strip()]
    if not entries:
        raise ValueError("Empty sitemap")
    findings = set()

    def add(code, source, target=""):
        findings.add((code, source, target))

    def resolve(path):
        if path is None:
            return None
        if path in pages:
            return path
        if path.endswith("/index.html") and path[:-10] in pages:
            return path[:-10]
        if path + "/" in pages:
            return path + "/"
        return path if path in files else None

    def target(page, href):
        base = urljoin(ORIGIN + page, pages[page].base or "")
        return local_path(href, base)

    redirects = {}
    for p, page in pages.items():
        if page.refreshes:
            dest = target(p, page.refreshes[0]) if page.refreshes[0] else None
            redirects[p] = resolve(dest)
            if p in study:
                if len(page.refreshes) != 1 or not dest:
                    add("refresh_unresolved", p, dest or "")
                elif redirects[p] is None:
                    add("redirect_target_missing", p, dest)
                if len(page.canonicals) != 1 or target(p, page.canonicals[0]) != dest:
                    add("redirect_canonical_mismatch", p, dest or "")

    for p in sorted(study):
        page = pages[p]
        if p in redirects:
            seen = set()
            cur = p
            while cur in redirects and cur not in seen:
                seen.add(cur)
                cur = redirects[cur]
            if cur in seen:
                add("redirect_loop", p, cur)
            elif len(seen) > 1:
                add("redirect_chain", p, cur or "")
            if cur in pages and pages[cur].noindex and cur not in redirects:
                add("redirect_target_noindex", p, cur)
            continue
        if len(page.canonicals) != 1:
            add("canonical_count", p, str(len(page.canonicals)))
        elif page.canonicals:
            raw = page.canonicals[0]
            dest = target(p, raw)
            if not raw or dest != p:
                add("canonical_not_self", p, dest or raw)
            if dest is not None and resolve(dest) is None:
                add("canonical_target_missing", p, dest)
        for href in page.links:
            if not href or href.startswith("#"):
                continue
            dest = target(p, href)
            if dest is None or dest.split("/")[1] not in THEMES:
                continue
            actual = resolve(dest)
            if actual is None:
                add("internal_target_missing", p, dest)
            elif actual in redirects:
                add("internal_link_to_redirect", p, dest)
            elif actual in pages and actual != dest:
                add("internal_noncanonical_path", p, dest)

    listed = set()
    for url, count in Counter(entries).items():
        p = local_path(url)
        if count > 1:
            add("sitemap_duplicate", url, str(count))
        if p is None:
            add("sitemap_nonlocal", url)
            continue
        actual = resolve(p)
        if actual is None:
            add("sitemap_target_missing", p)
        elif actual in pages:
            listed.add(actual)
            page = pages[actual]
            if page.noindex:
                add("sitemap_noindex", p)
            if actual in redirects:
                add("sitemap_redirect", p)
            if len(page.canonicals) == 1 and target(actual, page.canonicals[0]) != p:
                add("sitemap_canonical_mismatch", p)
            if actual != p:
                add("sitemap_noncanonical_path", p, actual)
    for p in sorted(study - listed):
        if not pages[p].noindex and p not in redirects and len(pages[p].canonicals) == 1 and target(p, pages[p].canonicals[0]) == p:
            add("indexable_study_page_not_in_sitemap", p)

    return {
        "study_pages": len(study), "html_pages": len(pages), "sitemap_entries": len(entries),
        "finding_counts": dict(sorted(Counter(x[0] for x in findings).items())),
        "findings": [{"code": c, "source": p, "target": t} for c, p, t in sorted(findings)],
        "limits": "Static build only; no HTTP, robots.txt, headers, JS, fragment or external-link verification. "
                  "Missing sitemap entry may be intentional. Review findings before changes.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path("_site"))
    parser.add_argument("--report", type=Path, default=Path("artifacts/rendered-url-audit.json"))
    args = parser.parse_args()
    result = scan(args.site)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Scanned {result['study_pages']} study pages; {len(result['findings'])} review candidates.")
    print(json.dumps(result["finding_counts"], ensure_ascii=False))
    # Findings are nonblocking; exceptions indicate execution failure, not zero findings.


if __name__ == "__main__":
    main()

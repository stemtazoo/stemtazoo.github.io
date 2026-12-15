#!/usr/bin/env python3
"""Advisory source review for changed study pages; never a semantic certification."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess

THEMES = {"fe", "sg", "ds", "gk"}
ROOT = Path(__file__).resolve().parents[1]
INCLUDE = re.compile(r"{%\s*include\s+study_choice_quiz_assets\.html\s*%}")

def mask_fences(text):
    fence = None
    out = []
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not line[match.end():].strip():
                fence = None
            out.append("")
        elif match:
            fence = match[1]
            out.append("")
        else:
            out.append(line)
    return "\n".join(out)

class Markers(HTMLParser):
    def __init__(self):
        super().__init__()
        self.shared = []
        self.legacy = Counter()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("div", "section", "form") and "data-study-choice-quiz" in a:
            self.shared.append((a.get("id") or "", a.get("data-choice-mode") or "fixed", a.get("data-scored") or "false"))
        elif tag == "button":
            for key in a:
                if key in ("data-answer", "data-choice") or re.fullmatch(r"data-[a-z0-9-]+-(?:answer|choice)", key):
                    if key != "data-demo-choice":
                        self.legacy[key] += 1

def inspect(text):
    text = mask_fences(text)
    parser = Markers()
    parser.feed(text)
    parser.close()
    return parser, len(INCLUDE.findall(text))

def review(before, after):
    old, old_includes = inspect(before)
    new, includes = inspect(after)
    findings = []
    if new.shared and (includes != 1 or any(not r[0] for r in new.shared) or len({r[0] for r in new.shared}) != len(new.shared)):
        findings.append("shared-root/include structure needs review")
    if new.shared and any(r[1] not in ("fixed", "per-question", "disclosure", "fixed-disclosure") or r[2] not in ("true", "false") for r in new.shared):
        findings.append("unknown shared mode")
    if new.shared != old.shared or (new.shared and includes != old_includes):
        findings.append("shared adoption changed: verify rendered controls and fallback")
    if new.legacy - old.legacy:
        findings.append("new choice-like button markers: confirm shared reuse or specialized learning purpose (may be inside shared root)")
    return findings

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--base", required=True)
    p.add_argument("--head", default="HEAD")
    args = p.parse_args()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(ROOT), *args])
    base, head = (git("rev-parse", "--verify", ref+"^{commit}").decode().strip() for ref in (args.base, args.head))
    def read(ref, path):
        # A newly added path has no prior blob. Other git failures propagate.
        if not git("ls-tree", "--name-only", ref, "--", path).strip():
            return ""
        return git("show", ref+":"+path).decode("utf-8-sig")
    paths = git("diff", "--name-only", "--diff-filter=AMR", "-z", base, head, "--", "pages").decode().split("\0")
    checked = warnings = 0
    for path in paths:
        parts = path.split("/")
        if len(parts)<3 or parts[1] not in THEMES or not path.endswith(".md"):
            continue
        checked += 1
        for finding in review(read(base, path), read(head, path)):
            warnings += 1
            print(f"REVIEW {path}: {finding}")
    print(f"Advisory only: {checked} changed Markdown pages, {warnings} review signals. No semantic or browser coverage claim.")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bounded selection using explicit study permalinks."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from check_mobile_layout import PAGES

LIMIT = 10
SCROLL_EVIDENCE_PAGES = ("/fe/lru/", "/ds/left-join-where/", "/ds/sql-ddl-dml/", "/gk/confusion-matrix/")
STUDY = re.compile(r"^pages/(fe|gk|ds|sg)/.+\.md$", re.I)
URL = re.compile(r"^/(fe|gk|ds|sg)/[a-zA-Z0-9_/-]*/$")
SHARED = ("assets/", "_includes/", "_layouts/", "_sass/", "_data/")
CONTROL = {"_config.yml","Gemfile","Gemfile.lock",".github/workflows/mobile-layout-pilot.yml","scripts/check_mobile_layout.py","scripts/triage_mobile_layout.py","scripts/select_mobile_layout.py","tests/test_mobile_layout_selection.py","tests/test_mobile_layout_triage.py","tests/browser/requirements.txt","docs/agent/mobile-layout-pilot.md"}

def select(changed, read, manual=False):
    pages, unresolved, excluded = [], [], []
    shared = manual or any(p.startswith(SHARED) or p in CONTROL for p in changed)
    for p in sorted(set(changed)):
        if not STUDY.fullmatch(p):
            continue
        source = read(p)
        if source is None:
            excluded.append({"source":p,"reason":"deleted or unavailable in checkout"})
            continue
        fm = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)",source,re.S)
        match = re.search(r"^permalink:\s*['\"]?([^'\"\s]+)['\"]?\s*$",fm[1],re.M) if fm else None
        if not match or not URL.fullmatch(match[1]):
            unresolved.append(p)
            continue
        if match[1] not in pages:
            pages.append(match[1])
    if shared:
        pages = list(dict.fromkeys(pages + list(PAGES)))
    # Detector changes exercise known numeric table/code cases as well as
    # the existing four-theme sample, within the same limit.
    if {"scripts/check_mobile_layout.py", "scripts/triage_mobile_layout.py"} & set(changed):
        pages = list(dict.fromkeys(pages + list(SCROLL_EVIDENCE_PAGES)))
    return {"pages":pages[:LIMIT],"deferred_pages":pages[LIMIT:],
            "unresolved_sources":unresolved,"excluded_sources":excluded,
            "shared_sample":shared,"limit":LIMIT}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base")
    parser.add_argument("--manual",action="store_true")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if not args.manual and not args.base:
        parser.error("base required for PR")
    changed=[] if args.manual else subprocess.check_output(
        ["git","diff","--name-only",args.base,"HEAD","--"],text=True).splitlines()
    def read(p):
        path=Path(p)
        return path.read_text(encoding="utf-8") if path.is_file() else None
    plan=select(changed,read,args.manual)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(plan,ensure_ascii=False))
if __name__=="__main__": main()

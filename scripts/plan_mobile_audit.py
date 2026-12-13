#!/usr/bin/env python3
"""Read-only bounded audit of explicit local study permalinks."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from select_mobile_layout import select, URL, LIMIT

DEFAULT = Path(__file__).resolve().parents[1] / "tests/mobile-audit-batch.json"

def plan(raw, root):
    if not isinstance(raw,list) or not 1 <= len(raw) <= LIMIT:
        raise ValueError("Supply 1 to 10 permalinks")
    if any(not isinstance(p,str) or not URL.fullmatch(p) or "//" in p for p in raw):
        raise ValueError("Only local study permalinks with trailing slash")
    if len(set(raw)) != len(raw):
        raise ValueError("Duplicate requested permalink")
    inventory={}
    for theme in ("fe","gk","ds","sg"):
        for f in (root/"pages"/theme).rglob("*.md"):
            rel=f.relative_to(root).as_posix()
            result=select([rel],lambda _:f.read_text(encoding="utf-8"))
            for url in result["pages"]:
                inventory.setdefault(url,[]).append(rel)
    rows=[]
    for url in raw:
        paths=inventory.get(url,[])
        if len(paths)!=1:
            raise ValueError("Missing or ambiguous source: "+url)
        rows.append({"page":url,"source":paths[0]})
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pages-json",default="")
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    root=Path(__file__).resolve().parents[1]
    raw=json.loads(args.pages_json) if args.pages_json.strip() else json.loads(DEFAULT.read_text())
    rows=plan(raw,root)
    for row in rows:
        row["blob"]=subprocess.check_output(["git","hash-object",row["source"]],cwd=root,text=True).strip()
    data={"source_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=root,text=True).strip(),"pages":raw,"sources":rows,"mode":"bounded-read-only"}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(data,ensure_ascii=False))
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Compare measured findings, not visual quality; matching is approximate."""
import argparse
import json
from collections import Counter
from pathlib import Path
from hashlib import sha256

def index(report):
    if report.get("execution_error") or report.get("fixtures",{}).get("status")!="passed":
        raise ValueError("Failed report or fixtures")
    expected={(p,w) for p in report["pages"] for w in report["widths"]}
    rows={}
    for row in report["records"]:
        key=(row["page"],row["width"])
        if key in rows or row["status"]!="measured":
            raise ValueError("Duplicate or unmeasured record")
        rows[key]=row
    if not expected or set(rows)!=expected:
        raise ValueError("Incomplete report")
    return rows

def signature(f):
    # IDs are preferred. Without IDs, the detector's truncated text is only a hint.
    identity=("id",f["id"]) if f.get("id") else ("text"," ".join(f.get("text","").split()))
    return (f["kind"],f["tag"],*identity)

def entries(counter):
    return [{"kind":k[0],"tag":k[1],"match_by":k[2],"identity":k[3],"count":n}
            for k,n in sorted(counter.items())]

def compare(before,after,pages):
    if not before.get("browser") or before["browser"]!=after.get("browser"):
        raise ValueError("Browser version mismatch")
    if before["widths"]!=after["widths"]:
        raise ValueError("Width mismatch")
    a,b=index(before),index(after)
    if not pages or len(set(pages))!=len(pages):
        raise ValueError("Specify unique comparison pages")
    out=[]
    for page in pages:
        for width in before["widths"]:
            key=(page,width)
            if key not in a or key not in b:
                raise ValueError("Requested page/width missing")
            x,y=a[key],b[key]
            c,d=Counter(map(signature,x["findings"])),Counter(map(signature,y["findings"]))
            out.append({"page":page,"width":width,"before":sum(c.values()),"after":sum(d.values()),
                        "no_longer_detected":entries(c-d),"newly_detected":entries(d-c),
                        "matched":entries(c&d),
                        "ambiguous_signatures":entries(Counter({k:max(c[k],d[k]) for k in c.keys()|d.keys() if max(c[k],d[k])>1})),
                        "document_overflow_before":max(0,x["documentWidth"]-x["viewport"]),
                        "document_overflow_after":max(0,y["documentWidth"]-y["viewport"])})
    return {"browser":before["browser"],"matching":"kind/tag plus ID or normalized truncated text; approximate multiset, not proof of element identity or repair","records":out,
            "totals":{k:sum(r[k] for r in out) for k in ("before","after")}}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--before",type=Path,required=True)
    p.add_argument("--after",type=Path,required=True)
    p.add_argument("--page",action="append",required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    raw1,raw2=args.before.read_bytes(),args.after.read_bytes()
    result=compare(json.loads(raw1),json.loads(raw2),args.page)
    result["input_sha256"]={"before":sha256(raw1).hexdigest(),"after":sha256(raw2).hexdigest()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result["totals"]))
if __name__=="__main__": main()

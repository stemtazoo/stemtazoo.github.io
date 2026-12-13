#!/usr/bin/env python3
"""Conservative triage of measured layout findings; never edit articles."""
import argparse
import json
from pathlib import Path

HARD = {"page-overflow", "element-outside-viewport"}
def classify(finding, width):
    kind = finding["kind"]
    classes = set((finding.get("className") or "").split())
    if kind in HARD:
        return "FIX_REQUIRED", "Investigate measured overflow; verify intended containment before editing."
    if kind == "scroll-review" and finding.get("contained") is True:
        if finding.get("tag") == "table" and "study-prose-table" in classes and width <= 640:
            return "EXPECTED_SCROLL", "Existing opt-in prose table explicitly retains mobile scrolling."
        return "REVIEW_REQUIRED", "Contained scrolling may preserve code, matrix or trace semantics; inspect source."
    return "REVIEW_REQUIRED", "Inspect rendered element and learning purpose; no automatic conversion."

def triage(report):
    records = report.get("records", [])
    expected = {(p,w) for p in report["pages"] for w in report["widths"]}
    actual = {(r["page"],r["width"]) for r in records}
    if not expected or actual != expected or len(records) != len(expected) or report.get("execution_error") or report.get("fixtures",{}).get("status") != "passed":
        raise ValueError("Incomplete measurement or failed fixtures")
    output = []
    for row in records:
        if row["status"] != "measured":
            raise ValueError("Unmeasured record")
        findings = []
        for f in row["findings"]:
            decision, reason = classify(f,row["width"])
            findings.append({**f,"decision":decision,"reason":reason})
        decisions = {f["decision"] for f in findings}
        status = next((s for s in ("FIX_REQUIRED","REVIEW_REQUIRED","EXPECTED_SCROLL") if s in decisions),"PASS")
        output.append({"page":row["page"],"width":row["width"],"decision":status,"findings":findings})
    return {"scope":"measured initial-state geometry only","browser":report["browser"],"records":output}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    data=triage(json.loads(args.input.read_text()))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    counts={s:sum(r["decision"]==s for r in data["records"]) for s in ("FIX_REQUIRED","REVIEW_REQUIRED","EXPECTED_SCROLL","PASS")}
    print(json.dumps(counts))
if __name__=="__main__":
    main()

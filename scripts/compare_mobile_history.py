#!/usr/bin/env python3
"""Compare historical mobile detector reports without treating missing evidence as pass."""
import argparse
import json
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "tests/mobile-layout-history.json"
WIDTHS = (320, 390, 640, 641, 1280)

def measure(report, case, width):
    rows = [r for r in report["records"] if r["page"] == case["page"] and r["width"] == width]
    if len(rows) != 1 or rows[0]["status"] != "measured":
        raise ValueError("Missing or failed measurement")
    row = rows[0]
    tables = [t for t in row["tables"] if case["marker"] in t["text"]]
    if len(tables) != 1:
        raise ValueError("Target table missing or ambiguous")
    t = tables[0]
    return {"scroll": t["scroll"], "pixels": t["pixels"], "page_overflow": row["documentWidth"] > row["viewport"]+1}

def compare(case, before, after):
    if before["browser"] != after["browser"]:
        raise ValueError("Browser versions differ")
    rows = []
    for w in WIDTHS:
        a, b = measure(before, case, w), measure(after, case, w)
        expected = None
        if w <= 390 and case["expect"] == "reduce":
            expected = a["scroll"] and not b["scroll"]
        elif w <= 390 and case["expect"] == "retain-mobile":
            expected = a["scroll"] and b["scroll"]
        elif w >= 641 and case["expect"] == "retain-mobile":
            expected = not b["scroll"]
        rows.append({"width":w, "before":a, "after":b, "expectation_met":expected})
    return rows

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,required=True)
    args = p.parse_args()
    results = []
    for c in json.loads(CASES.read_text()):
        result = {"case":c, "status":"not_run"}
        try:
            a,b = [json.loads((args.input / (c["id"]+"-"+phase) / "report.json").read_text()) for phase in ("before","after")]
            result["rows"] = compare(c,a,b)
            result["status"] = "review" if any(x["expectation_met"] is False for x in result["rows"]) else "expectations_met"
        except (OSError, ValueError, KeyError, TypeError) as exc:
            result.update(status="error", error=str(exc))
        results.append(result)
    (args.input/"comparison.json").write_text(json.dumps(results,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(results,ensure_ascii=False,indent=2))
    return int(any(r["status"]=="error" for r in results))

if __name__ == "__main__":
    raise SystemExit(main())

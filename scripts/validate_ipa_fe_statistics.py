"""Check committed FE statistics, independent of the original Excel files."""
import argparse
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path

from check_ipa_fe_statistics import validate
from import_ipa_fe_statistics import FIELDS, SCOPE, KINDS, total

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "data/ipa-statistics/fe"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def source(obj, period, kind, exam):
    suffix = next(k for k, v in KINDS.items() if v == kind)
    require(obj["file"] == f"{period.replace('-', '')}_{exam.lower()}_{suffix}.xlsx"
            and obj["page_url"] == f"https://www.ipa.go.jp/shiken/reports/toukei_{exam.lower()}.html"
            and re.fullmatch(r"[0-9a-f]{64}", obj["sha256"]),
            f"Invalid provenance: {period} {kind}")


def counts(v):
    return (isinstance(v, list) and len(v) == 3
            and all(type(n) is int for n in v) and v[0] >= v[1] >= v[2] >= 0)


def check_group(group, n, kind):
    require(len(group["monthly"]) == n, "Unexpected month count")
    values = group["monthly"] + [group["total"]]
    if group["role"] == "average_age":
        require(kind == "age" and all(len(v) == 3 and
                all(type(x) in (int, float) and math.isfinite(x) and 0 <= x <= 120
                    for x in v) for v in values), "Invalid average age")
    else:
        require(group["role"] in ("category", "subtotal", "total")
                and all(counts(v) for v in values), "Invalid count or role")
        require(total(group["monthly"]) == group["total"], "Annual total mismatch")


def sum_months(groups, n):
    return [total([g["monthly"][i] for g in groups]) for i in range(n)]


def check_sheet(sheet, n, kind):
    groups = sheet["groups"]
    keys = [(g["parent"], g["label"], g["role"]) for g in groups]
    # Occupation can contain repeated labels under distinct source-row groups.
    require(len({g["source_row"] for g in groups}) == len(groups), "Duplicate source row")
    for g in groups:
        check_group(g, n, kind)
    cats = [g for g in groups if g["role"] == "category"]
    ts = [g for g in groups if g["role"] == "total"]
    require(len(ts) == 1 and cats, "Missing total or categories")
    require(sum_months(cats, n) == ts[0]["monthly"], "Category total mismatch")
    for sub in [g for g in groups if g["role"] == "subtotal"]:
        if kind.startswith("industry"):
            matching = [g for g in cats if g["parent"] == sub["parent"]]
        elif kind == "occupation":
            matching = [g for g in cats if g["parent"] == f'小計（行{sub["source_row"]}）']
        else:
            continue
        require(matching and sum_months(matching, n) == sub["monthly"], "Subtotal mismatch")
    if kind.startswith("industry"):
        require(len(set(keys)) == len(keys), "Duplicate industry group")
    return ts[0]["monthly"]


def verify(exam='FE'):
    directory = ROOT / 'data/ipa-statistics' / exam.lower()
    kinds = {"monthly", *SCOPE}
    files = {p.stem: p for p in directory.glob("*.json")}
    require(set(files) == kinds, "Missing or unexpected dataset")
    data = {k: json.loads(p.read_text(encoding="utf-8")) for k, p in files.items()}
    monthly = data["monthly"]
    # The manifest corresponds to the current release, not a hard-coded month.
    manifest = ROOT / "docs" / f"ipa-statistics-{exam.lower()}-{monthly['as_of'].replace('-', '')}.sha256"
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        digest, name = line.split()
        require(re.fullmatch(r"[0-9a-f]{64}", digest) and name not in expected, "Invalid manifest")
        expected[name] = digest
    require(set(expected) == {p.relative_to(ROOT).as_posix() for p in files.values()},
            "Manifest must cover exactly ten datasets")
    for p in files.values():
        require(hashlib.sha256(p.read_bytes()).hexdigest() == expected[p.relative_to(ROOT).as_posix()],
                f"Checksum mismatch: {p.name}")
        print(f"SHA-256 OK: {p.name}")
    validate(monthly, exam)
    source(monthly["source"], monthly["as_of"], "monthly", exam)
    history = defaultdict(list)
    for row in monthly["records"]:
        history[row["fiscal_year"]].append(row)
    for kind, scope in SCOPE.items():
        d = data[kind]
        require(d["schema_version"] == 1 and d["exam"] == exam and d["dataset"] == kind
                and d["scope"] == scope and d["fields"] == list(FIELDS), f"Invalid schema: {kind}")
        require([y["fiscal_year"] for y in d["years"]] == list(history), f"Year coverage: {kind}")
        for entry in d["years"]:
            rows = history[entry["fiscal_year"]]
            months = [r["month"] for r in rows]
            require(entry["months"] == months and entry["as_of"] == months[-1], f"Months: {kind}")
            source(entry["source"], entry["as_of"], kind, exam)
            sheets = entry["sheets"]
            require(len(sheets) == (47 if kind == "industry-prefecture" else 1)
                    and len({s["name"] for s in sheets}) == len(sheets), f"Sheets: {kind}")
            for sheet in sheets:
                check_sheet(sheet, len(months), kind)
    for i, (fy, rows) in enumerate(history.items()):
        n = len(rows)
        nationwide = [[r[k] for k in FIELDS] for r in rows]
        def groups(kind):
            return data[kind]["years"][i]["sheets"][0]["groups"]
        def grand(kind):
            return next(g["monthly"] for g in groups(kind) if g["role"] == "total")
        for kind in ("age", "prefecture", "industry"):
            require(grand(kind) == nationwide, f"National total: {fy} {kind}")
        for kind in ("student", "occupation", "experience", "company-size", "education"):
            parent = "学生" if kind == "student" else "社会人"
            ref = next(g["monthly"] for g in groups("industry")
                       if g["role"] == "subtotal" and g["parent"] == parent)
            require(grand(kind) == ref, f"Population total: {fy} {kind}")
        prefectures = {g["label"]: g["monthly"] for g in groups("prefecture") if g["role"] == "category"}
        regional = data["industry-prefecture"]["years"][i]["sheets"]
        require(set(prefectures) == {s["name"] for s in regional}, "Prefecture coverage mismatch")
        def index(gs):
            return {(g["parent"], g["label"], g["role"]): g for g in gs}
        national = index(groups("industry"))
        indices = []
        for sheet in regional:
            require(check_sheet(sheet, n, "industry-prefecture") == prefectures[sheet["name"]],
                    f"Prefecture total: {fy} {sheet['name']}")
            idx = index(sheet["groups"])
            require(set(idx) == set(national), "Regional industry coverage mismatch")
            indices.append(idx)
        for key, g in national.items():
            require(sum_months([idx[key] for idx in indices], n) == g["monthly"],
                    f"Regional industry total: {fy} {key}")
    print(f"Validated {len(files)} datasets, {len(monthly['records'])} months and {len(history)} fiscal years.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--exam', choices=('FE','SG'), default='FE')
    verify(parser.parse_args().exam)

"""Fetch official FE or SG inputs and prepare a reviewable update; never deploy."""
import argparse
import hashlib
import json
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

import check_ipa_fe_statistics as checks
import import_ipa_fe_statistics as importer
from check_ipa_fe_statistics import validate
from ipa_statistics_page import mark_updated
from import_ipa_fe_statistics import KINDS, build, load_inputs

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/ipa-statistics/fe"


def select(links, exam='FE'):
    slug = exam.lower()
    files = {}
    for url in links:
        name = urlsplit(url).path.rsplit("/", 1)[-1]
        if re.fullmatch(rf"\d{{6}}_{slug}_toukei\.zip", name) or re.fullmatch(rf"\d{{6}}_{slug}_(?:" + "|".join(KINDS) + r")\.xlsx", name):
            if name in files and files[name] != url:
                raise ValueError("Ambiguous source: " + name)
            files[name] = url
    periods = sorted({name[:6] for name in files if name.endswith(".xlsx")})
    if not periods:
        raise ValueError("No current exam Excel links")
    latest = periods[-1]
    fy = int(latest[:4]) - (int(latest[4:]) < 4)
    wanted = [latest + "_" + slug + "_" + k + ".xlsx" for k in KINDS]
    wanted += [str(y+1) + "03_" + slug + "_toukei.zip" for y in range(2023, fy)]
    missing = set(wanted) - files.keys()
    if missing:
        raise ValueError("Missing links: " + ", ".join(sorted(missing)))
    return {name: files[name] for name in wanted}


def download(url):
    with urlopen(url, timeout=60) as response:
        final = urlsplit(response.geturl())
        if final.scheme != "https" or final.hostname != "www.ipa.go.jp":
            raise ValueError("Unexpected redirect")
        raw = response.read(20_000_001)
        if len(raw) > 20_000_000 or not raw.startswith(b"PK"):
            raise ValueError("Invalid or oversized archive")
        return raw


def static_table(monthly):
    as_of = monthly["as_of"]
    lines = ["## 年度別の基本統計", "",
             f"{int(as_of[:4])}年{int(as_of[5:])}月分までのデータです。", "",
             "| 年度 | 集計期間 | 受験者数 | 合格者数 | 合格率 |",
             "| --- | --- | ---: | ---: | ---: |"]
    for row in monthly["source_totals"]:
        ms = [r["month"] for r in monthly["records"] if r["fiscal_year"] == row["fiscal_year"]]
        period = "通年" if len(ms) == 12 else "4月" if len(ms) == 1 else f"4〜{int(ms[-1][5:])}月"
        n, p = row["examinees"], row["passed"]
        rate = f"{100*p/n:.1f}%" if n else "—"
        lines.append(f"| {row['fiscal_year']}年度 | {period} | {n:,} | {p:,} | {rate} |")
    return "\n".join(lines) + "\n\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Write validated candidate to working tree")
    parser.add_argument("--exam", choices=("FE", "SG"), default="FE")
    args = parser.parse_args()
    update(args.exam, args.apply)


def update(exam, apply=False, links=None):
    importer.configure(exam)
    checks.PAGE = importer.PAGE
    slug = exam.lower()
    directory_out = ROOT / "data/ipa-statistics" / slug
    links = select(checks.discover(), exam) if links is None else links
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for name, url in links.items():
            (directory / name).write_bytes(download(url))
        candidate = build(load_inputs(directory))
    monthly = candidate["monthly"]
    validate(monthly, exam)
    old = json.loads((directory_out / "monthly.json").read_text(encoding="utf-8"))
    if monthly["as_of"] < old["as_of"]:
        raise ValueError("Source is older than committed data")
    previous = {r["month"]: r for r in old["records"]}
    revised = [r["month"] for r in monthly["records"] if r["month"] in previous and r != previous[r["month"]]]
    if revised:
        print("Historical monthly corrections:", ", ".join(revised))
    payloads = {directory_out / (kind + ".json"): (json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8") for kind, obj in candidate.items()}
    changed = [p.name for p, raw in payloads.items() if not p.exists() or p.read_bytes() != raw]
    print("Period:", old["as_of"], "->", monthly["as_of"], "Changed:", changed)
    if not changed or not apply:
        return
    page = ROOT / "pages" / slug / "statistics.md"
    content = page.read_text(encoding="utf-8")
    updated, count = re.subn(r"(?ms)^## 年度別の基本統計[^\n]*\n.*?(?=^## 集計方法と注意点)", lambda _: static_table(monthly), content)
    if count != 1:
        raise ValueError("Static table marker changed")
    # Only a changed, applied data candidate may advance the page date.
    updated = mark_updated(updated)
    manifest = ROOT / "docs" / ("ipa-statistics-" + slug + "-" + monthly["as_of"].replace("-", "") + ".sha256")
    for p, raw in payloads.items():
        p.write_bytes(raw)
    manifest.write_text("".join(hashlib.sha256(raw).hexdigest() + "  " + p.relative_to(ROOT).as_posix() + "\n" for p, raw in sorted(payloads.items())), encoding="utf-8")
    page.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()

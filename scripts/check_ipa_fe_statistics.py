"""Validate normalized IPA monthly statistics; discover source files without guessing Excel layout."""
import argparse
import json
import re
from collections import defaultdict
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
PAGE = "https://www.ipa.go.jp/shiken/reports/toukei_fe.html"
FIELDS = ("applicants", "examinees", "passed")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href") or ""
        url = urljoin(PAGE, href)
        parsed = urlsplit(url)
        if (parsed.scheme == "https" and parsed.hostname == "www.ipa.go.jp"
                and parsed.path.startswith("/shiken/reports/")
                and re.search(r"\.(xlsx?|zip|pdf)$", parsed.path, re.I)):
            self.links.add(url)


def discover():
    with urlopen(PAGE, timeout=30) as response:
        parser = Links()
        parser.feed(response.read().decode("utf-8"))
    if not any(url.endswith(".xlsx") for url in parser.links):
        raise ValueError("No Excel source found; inspect IPA source page")
    return sorted(parser.links)


def validate(data, exam="FE"):
    if data["schema_version"] != 1 or data["exam"] != exam:
        raise ValueError("Unsupported schema or exam")
    expected = date.fromisoformat("2023-04-01")
    sums = defaultdict(lambda: [0, 0, 0])
    for row in data["records"]:
        month = row["month"]
        if month != expected.strftime("%Y-%m"):
            raise ValueError(f"Missing, duplicate or unordered month: {month}")
        fy = expected.year - (expected.month < 4)
        counts = [row[k] for k in FIELDS]
        if row["fiscal_year"] != fy or any(type(v) is not int for v in counts):
            raise ValueError(f"Invalid year or count: {month}")
        if not counts[0] >= counts[1] >= counts[2] >= 0:
            raise ValueError(f"Invalid counts: {month}")
        for i, v in enumerate(counts):
            sums[fy][i] += v
        expected = date(expected.year + (expected.month == 12), expected.month % 12 + 1, 1)
    if not data["records"] or data["records"][-1]["month"] != data["as_of"]:
        raise ValueError("Data does not end at as_of")
    totals = data["source_totals"]
    if len(totals) != len(sums) or set(sums) != {r["fiscal_year"] for r in totals}:
        raise ValueError("Fiscal totals coverage mismatch")
    for row in totals:
        if sums[row["fiscal_year"]] != [row[k] for k in FIELDS]:
            raise ValueError(f"Fiscal total mismatch: {row['fiscal_year']}")
    return len(data["records"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discover", action="store_true")
    parser.add_argument("--input", type=Path, default=ROOT / "data/ipa-statistics/fe/monthly.json")
    args = parser.parse_args()
    if args.discover:
        print(json.dumps(discover(), ensure_ascii=False, indent=2))
    else:
        count = validate(json.loads(args.input.read_text(encoding="utf-8")))
        print(f"Validated {count} monthly records")


if __name__ == "__main__":
    main()

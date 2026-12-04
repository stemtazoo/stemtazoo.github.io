"""Read the current IPA FE score PDF; validate before optionally writing JSON."""
import argparse
import json
import re
import subprocess
import tempfile
import unicodedata
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
PAGE = "https://www.ipa.go.jp/shiken/reports/toukei_fe.html"
OUTPUT = ROOT / "data/ipa-score-distribution/fe/latest.json"
EXPECTED = [(0, 299)] + [(n, n + 49) for n in range(300, 900, 50)] + [(900, 1000)]
NAME = re.compile(r"(20\d{2})(0[1-9]|1[0-2])_fe_hyoukaten_bunpu\.pdf")


def official_url(url):
    p = urlsplit(url)
    return (p.scheme == "https" and p.netloc == "www.ipa.go.jp"
            and p.path.startswith("/shiken/reports/") and not p.query and not p.fragment)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Unexpected redirect")


def download(url, limit):
    if not official_url(url):
        raise ValueError("Unexpected source URL")
    with build_opener(NoRedirect()).open(url, timeout=30) as response:
        if response.geturl() != url:
            raise ValueError("Unexpected final URL")
        raw = response.read(limit + 1)
    if len(raw) > limit:
        raise ValueError("Oversized IPA source")
    return raw


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href")
        if href:
            url = urljoin(PAGE, href)
            if official_url(url) and NAME.fullmatch(urlsplit(url).path.rsplit("/", 1)[-1]):
                self.urls.add(url)


def discover(html):
    parser = Links()
    parser.feed(html)
    if len(parser.urls) != 1:
        raise ValueError("Expected exactly one FE score PDF link")
    return parser.urls.pop()


def parse(text, source):
    if not official_url(source):
        raise ValueError("Invalid PDF source")
    match = NAME.fullmatch(urlsplit(source).path.rsplit("/", 1)[-1])
    if not match:
        raise ValueError("Unexpected PDF name")
    period = "-".join(match.groups())
    # Normalize full-width characters and intra-row whitespace. Keep rows separate.
    lines = [re.sub(r"\s+", "", unicodedata.normalize("NFKC", line))
             for line in text.splitlines()]
    if lines.count("基本情報技術者試験評価点分布") != 1:
        raise ValueError("Unexpected exam title")
    months = [re.fullmatch(r"令和(\d+)年(\d+)月分", line) for line in lines]
    months = [m for m in months if m]
    if len(months) != 1:
        raise ValueError("Missing or ambiguous report month")
    year, month = map(int, months[0].groups())
    if date(2018 + year, month, 1).strftime("%Y-%m") != period:
        raise ValueError("PDF month does not match filename")
    dates = [re.fullmatch(r"\(?令和(\d+)年(\d+)月(\d+)日\)?", line) for line in lines]
    dates = [m for m in dates if m]
    if len(dates) != 1:
        raise ValueError("Missing or ambiguous publication date")
    y, m, d = map(int, dates[0].groups())
    published = date(2018 + y, m, d)
    if published.strftime("%Y-%m") <= period:
        raise ValueError("Publication date precedes end of report month")
    header = "評価点科目A試験科目B試験"
    if lines.count(header) != 1:
        raise ValueError("Unexpected subject order")
    num = r"(?:0|[1-9]\d*|[1-9]\d{0,2}(?:,\d{3})+)"
    row = re.compile(rf"({num})点[~〜～]({num})点({num})名({num})名")
    total = re.compile(rf"合計({num})名({num})名")
    records = []
    totals = None
    for line in lines[lines.index(header) + 1:]:
        if not line:
            continue
        if match := total.fullmatch(line):
            totals = list(map(lambda s: int(s.replace(",", "")), match.groups()))
            break
        match = row.fullmatch(line)
        if not match:
            raise ValueError("Unexpected table row: " + line)
        records.append(tuple(int(s.replace(",", "")) for s in match.groups()))
    if [(lo, hi) for lo, hi, _, _ in records] != EXPECTED[::-1]:
        raise ValueError("Unexpected score intervals or order")
    if totals != [sum(r[i] for r in records) for i in (2, 3)]:
        raise ValueError("PDF totals do not match extracted rows")
    return {"schema_version": 1, "exam": "FE", "as_of": period,
            "published_at": published.isoformat(), "source": source,
            "totals": dict(zip(("a", "b"), totals)),
            "bins": [dict(zip(("min", "max", "a", "b"), r)) for r in reversed(records)]}


def extract(raw):
    if not raw.startswith(b"%PDF-"):
        raise ValueError("Not a PDF")
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "source.pdf"
        path.write_bytes(raw)
        result = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"],
                                check=True, capture_output=True, timeout=30)
        return result.stdout.decode("utf-8")


def validate_json(data, expected_period=None):
    """Validate a candidate independently of the downloaded PDF."""
    if data["schema_version"] != 1 or data["exam"] != "FE":
        raise ValueError("Invalid score schema")
    period = data["as_of"]
    if not re.fullmatch(r"20\d{2}-(?:0[1-9]|1[0-2])", period):
        raise ValueError("Invalid score period")
    if expected_period is not None and period != expected_period:
        raise ValueError("Score PDF and Excel month differ")
    source = data["source"]
    if not official_url(source) or not source.endswith("/" + period.replace("-", "") + "_fe_hyoukaten_bunpu.pdf"):
        raise ValueError("Invalid score provenance")
    published = date.fromisoformat(data["published_at"])
    if published.strftime("%Y-%m") <= period:
        raise ValueError("Invalid publication date")
    rows = data["bins"]
    if [(r["min"], r["max"]) for r in rows] != EXPECTED:
        raise ValueError("Invalid score intervals")
    for r in rows:
        if any(type(r[k]) is not int or r[k] < 0 for k in ("a", "b")):
            raise ValueError("Invalid score count")
    for k in ("a", "b"):
        if type(data["totals"][k]) is not int or data["totals"][k] != sum(r[k] for r in rows):
            raise ValueError("Invalid score totals")


def validate_history(history, latest):
    if history["schema_version"] != 1 or history["exam"] != "FE":
        raise ValueError("Invalid history schema")
    months = history["months"]
    if not isinstance(months, list) or not months:
        raise ValueError("Empty score history")
    for entry in months:
        validate_json(entry)
    periods = [entry["as_of"] for entry in months]
    if periods != sorted(set(periods)):
        raise ValueError("Unsorted or duplicate score months")
    if months[-1] != latest:
        raise ValueError("Score history latest does not match latest JSON")


def archive_candidate(output, old, data):
    path = output.with_name("history.json")
    history = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {
        "schema_version": 1, "exam": "FE", "months": [old]}
    validate_history(history, old)
    entries = {entry["as_of"]: entry for entry in history["months"]}
    entries[data["as_of"]] = data
    candidate = {"schema_version": 1, "exam": "FE",
                 "months": [entries[k] for k in sorted(entries)]}
    validate_history(candidate, data)
    return path, candidate


def update(html=None, expected_period=None, apply=False, verify_current=False, output=None):
    """Use already retrieved FE HTML when called by adaptive scheduling."""
    output = OUTPUT if output is None else output
    source = discover(download(PAGE, 2_000_000).decode("utf-8") if html is None else html)
    data = parse(extract(download(source, 2_000_000)), source)
    validate_json(data, expected_period)
    old = json.loads(output.read_text(encoding="utf-8"))
    if data["as_of"] < old["as_of"]:
        raise ValueError("PDF month regressed")
    print("PDF period:", data["as_of"], "totals:", data["totals"], "bins:", len(data["bins"]))
    print("Committed JSON matches:", data == old)
    if verify_current and data != old:
        raise ValueError("PDF differs from committed JSON")
    path, history = archive_candidate(output, old, data)
    if apply:
        if not path.exists() or json.loads(path.read_text(encoding="utf-8")) != history:
            path.write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if data != old:
            output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--apply", action="store_true", help="Write validated candidate locally")
    mode.add_argument("--verify-current", action="store_true", help="Require exact match with committed JSON")
    mode.add_argument("--validate-json", action="store_true", help="Validate local candidate against FE monthly period without network")
    args = parser.parse_args()
    if args.validate_json:
        monthly = json.loads((ROOT / "data/ipa-statistics/fe/monthly.json").read_text(encoding="utf-8"))
        latest = json.loads(OUTPUT.read_text(encoding="utf-8"))
        validate_json(latest, monthly["as_of"])
        history = json.loads(OUTPUT.with_name("history.json").read_text(encoding="utf-8"))
        validate_history(history, latest)
        known = {row["month"] for row in monthly["records"]}
        if any(entry["as_of"] not in known for entry in history["months"]):
            raise ValueError("Score history month missing from FE monthly records")
        print("Validated score history:", len(history["months"]), "months")
        print("Validated FE score JSON for", monthly["as_of"])
    else:
        update(apply=args.apply, verify_current=args.verify_current)


if __name__ == "__main__":
    main()

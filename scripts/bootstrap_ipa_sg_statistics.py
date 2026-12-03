"""Generate initial SG datasets from current IPA source links."""
import tempfile
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlsplit

import check_ipa_fe_statistics as checks
import import_ipa_fe_statistics as importer
from update_ipa_fe_statistics import download

ROOT = Path(__file__).resolve().parents[1]

def main():
    importer.configure("SG")
    checks.PAGE = importer.PAGE
    files = {}
    for url in checks.discover():
        name = urlsplit(url).path.rsplit("/", 1)[-1]
        if "_sg_" not in name:
            continue
        if name in files and files[name] != url:
            raise ValueError("Ambiguous official link: " + name)
        files[name] = url
    periods = sorted({name[:6] for name in files if name.endswith("_sg_01_suiihyo.xlsx")})
    if not periods:
        raise ValueError("No SG monthly workbook")
    latest = periods[-1]
    fy = int(latest[:4]) - (int(latest[4:]) < 4)
    wanted = [latest + "_sg_" + kind + ".xlsx" for kind in importer.KINDS]
    wanted += [str(y+1) + "03_sg_toukei.zip" for y in range(2023, fy)]
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for name in wanted:
            (directory / name).write_bytes(download(files[name]))
        inputs = importer.load_inputs(directory)
        datasets = importer.build(inputs)
    import json
    output = ROOT / "data/ipa-statistics/sg"
    output.mkdir(parents=True, exist_ok=True)
    for kind, obj in datasets.items():
        (output / (kind+".json")).write_text(json.dumps(obj, ensure_ascii=False, separators=(",",":"))+"\n", encoding="utf-8")
    print(f"Validated {len(inputs)} workbooks; wrote {len(datasets)} datasets.")
    print(datasets["monthly"]["source_totals"])

if __name__ == "__main__":
    main()

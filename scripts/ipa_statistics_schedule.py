"""Conservative adaptive polling for the two IPA statistics pages.

Cache history is operational state, not published statistics. Missing state
falls back to the initial calendar. Never infer publication from detection.
"""
import argparse
import calendar
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from statistics import median
from urllib.request import urlopen

import check_ipa_fe_statistics as checks
from update_ipa_fe_statistics import ROOT, select, update
from import_ipa_fe_score_distribution import update as update_score

JST = timezone(timedelta(hours=9))
EXAMS = ("FE", "SG")


def previous_month(day):
    return (day.replace(day=1) - timedelta(days=1)).strftime("%Y-%m")


def plan(today, observations):
    """Use distinct target months with explicit official dates only."""
    by_month = {}
    for row in observations:
        published = row.get("official_date")
        if not published or not row.get("first_seen"):
            continue
        d = date.fromisoformat(published)
        if previous_month(d) == row["period"]:
            by_month.setdefault(row["period"], []).append(d.day)
    samples = [max(by_month[k]) for k in sorted(by_month)[-12:]]
    last = calendar.monthrange(today.year, today.month)[1]
    initial = sorted({5, 20, 23, 26, last})
    if len(samples) < 6 or max(samples) - min(samples) > 5:
        return initial
    predicted = min(last, max(15, int(median(samples)) + 1))
    # Retain 5th-day correction audit. Keep end-of-month recovery unless
    # a stable 12-month window supports two planned checks.
    if len(samples) >= 12 and max(samples)-min(samples) <= 2:
        return sorted({5, min(last, max(predicted, max(samples)+1))})
    return sorted({5, predicted, last})


def official_date(html, period, today):
    # Only an explicitly labelled page update date; do not use arbitrary
    # dates in archive listings, HTTP headers, or the detection timestamp.
    plain = re.sub(r"<[^>]+>", "", html)
    matches = re.findall(r"(?:最終更新日|更新日)\s*[:：]?\s*(20\d{2})年\s*(\d{1,2})月\s*(\d{1,2})日", plain)
    dates = set()
    for y,m,d in matches:
        try:
            dates.add(date(int(y), int(m), int(d)))
        except ValueError:
            pass
    if len(dates) != 1:
        return None
    day = dates.pop()
    return day.isoformat() if day <= today and previous_month(day) == period else None


def read_page(exam):
    checks.PAGE = f"https://www.ipa.go.jp/shiken/reports/toukei_{exam.lower()}.html"
    with urlopen(checks.PAGE, timeout=30) as response:
        if response.geturl() != checks.PAGE:
            raise ValueError("Unexpected IPA page redirect")
        html = response.read(2_000_001).decode("utf-8")
    if len(html) > 2_000_000:
        raise ValueError("Oversized IPA page")
    parser = checks.Links()
    parser.feed(html)
    links = select(sorted(parser.links), exam)
    periods = {n[:6] for n in links if n.endswith(".xlsx")}
    if len(periods) != 1:
        raise ValueError("Inconsistent source month")
    raw = periods.pop()
    return raw[:4]+"-"+raw[4:], links, html


def load_state(path):
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
        if state.get("version") != 1 or not isinstance(state["checks"], list):
            raise ValueError("Invalid state")
        return state
    except (OSError, ValueError, KeyError, TypeError):
        return {"version": 1, "checks": []}


def due(today, history, committed, force=False):
    if force:
        return True
    if today.day == 5:
        return True
    if committed >= previous_month(today):
        return False
    days = plan(today, history)
    if today.day in days:
        return True
    # Recovery checkpoints AFTER the learned first attempt only.
    last = calendar.monthrange(today.year, today.month)[1]
    return today.day > days[1] and today.day in {20,23,26,last}


def run(state_path, force=False, apply=False):
    now = datetime.now(JST)
    today = now.date()
    state = load_state(state_path)
    history = state["checks"]
    committed = {exam: json.loads((ROOT/"data/ipa-statistics"/exam.lower()/"monthly.json").read_text(encoding="utf-8"))["as_of"] for exam in EXAMS}
    score_periods = {exam: json.loads((ROOT / "data/ipa-score-distribution" / exam.lower() / "latest.json").read_text(encoding="utf-8"))["as_of"] for exam in EXAMS}
    planned = plan(today, history)
    print("JST date:", today, "planned days:", planned)
    # Use the union of both exams' due conditions; skip network entirely
    # when neither is due. A full audit on day 5 catches same-period fixes.
    if not any(due(today, history, p, force) for p in (*committed.values(), *score_periods.values())):
        print("Not due; no network requests")
        return
    for exam in EXAMS:
        period, links, html = read_page(exam)
        if period < committed[exam]:
            raise ValueError("IPA source regressed: "+exam)
        previous = next((r for r in reversed(history) if r["exam"]==exam), None)
        first = not any(r["exam"]==exam and r["period"]==period for r in history)
        row = {"exam":exam, "period":period, "checked_at":now.isoformat(),
               "official_date":official_date(html, period, today),
               "first_seen":first, "previous_check":previous["checked_at"] if previous else None,
               "committed":committed[exam]}
        # Only full audits, manual runs, and newer periods download Excel.
        full = force or today.day == 5 or period > committed[exam]
        row["full_audit"] = full
        if full or score_periods[exam] < period:
            # A missing/mismatched PDF stops the entire candidate from publication.
            score = update_score(html=html, expected_period=period, apply=apply, exam=exam)
            row["score_period"] = score["as_of"]
        if full:
            update(exam, apply=apply, links=links)
        row["weekday"] = today.weekday()
        row["days_to_month_end"] = calendar.monthrange(today.year,today.month)[1]-today.day
        row["detection_delay_days"] = (today-date.fromisoformat(row["official_date"])).days if first and row["official_date"] else None
        history.append(row)
        print(json.dumps(row, ensure_ascii=False))
    # Retain ample history for the 12-month learning window.
    state["checks"] = [r for r in history if r["checked_at"][:10] >= (today-timedelta(days=550)).isoformat()]
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--state", type=Path, required=True)
    p.add_argument("--force", action="store_true")
    p.add_argument("--apply", action="store_true")
    args = p.parse_args()
    run(args.state, args.force, args.apply)

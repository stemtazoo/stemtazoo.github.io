"""Read-only review of manually reserved PRs. Never merges or deploys."""
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass

MARKER = "scheduled-release:"
PATTERN = re.compile(
    r"^<!-- scheduled-release: "
    r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:[0-5]\d)) "
    r"([0-9a-f]{40}) -->$",
    re.MULTILINE,
)
SHA = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
JST = dt.timezone(dt.timedelta(hours=9))
MAX_PAGES = 10


@dataclass(frozen=True)
class Result:
    number: int
    status: str
    when: dt.datetime | None = None


def review(pr, repo, now):
    """Return None for ordinary PRs. Any ambiguity blocks a due result."""
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now must be timezone-aware")
    body = pr.get("body") or ""
    if not isinstance(body, str):
        raise ValueError("invalid PR body")
    if MARKER not in body:
        return None
    number = pr.get("number")
    if type(number) is not int or number < 1:
        raise ValueError("invalid PR number")
    matches = PATTERN.findall(body.replace("\r\n", "\n"))
    if len(matches) != 1 or body.count(MARKER) != 1:
        return Result(number, "INVALID_MARKER")
    date, expected_head = matches[0]
    try:
        when = dt.datetime.fromisoformat(date.replace("Z", "+00:00"))
        # ISO 8601 explicitly includes the timezone. Reject invalid offsets.
        if when.utcoffset() is None:
            raise ValueError("missing timezone")
    except ValueError:
        return Result(number, "INVALID_DATE")
    head = pr.get("head") or {}
    base = pr.get("base") or {}
    if (
        pr.get("state") != "open"
        or base.get("ref") != "main"
        or (base.get("repo") or {}).get("full_name") != repo
        or (head.get("repo") or {}).get("full_name") != repo
    ):
        return Result(number, "WRONG_SCOPE", when)
    actual = head.get("sha")
    if not isinstance(actual, str) or not SHA.fullmatch(actual) or actual != expected_head:
        return Result(number, "HEAD_CHANGED", when)
    if pr.get("draft") is not False:
        return Result(number, "DRAFT_OR_UNKNOWN", when)
    return Result(number, "DUE_FOR_OWNER_REVIEW" if now >= when else "WAITING", when)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Never forward the workflow token to another URL.
        return None


def list_open_prs(repo, token):
    if not REPO.fullmatch(repo) or not token:
        raise ValueError("missing or invalid GitHub configuration")
    opener = urllib.request.build_opener(NoRedirect)
    prs = []
    seen = set()
    for page in range(1, MAX_PAGES + 1):
        query = urllib.parse.urlencode(
            {"state": "open", "base": "main", "per_page": 100, "page": page}
        )
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}/pulls?{query}",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "scheduled-release-review",
            },
            method="GET",
        )
        with opener.open(req, timeout=20) as response:
            batch = json.load(response)
        if not isinstance(batch, list) or len(batch) > 100:
            raise ValueError("unexpected API payload")
        for item in batch:
            if not isinstance(item, dict) or type(item.get("number")) is not int:
                raise ValueError("unexpected PR data")
            n = item["number"]
            if n <= 0 or n in seen:
                raise ValueError("duplicate or invalid PR number")
            seen.add(n)
            prs.append(item)
        if len(batch) < 100:
            return prs
    raise ValueError("pagination limit reached; result incomplete")


def summary(results, repo, now):
    lines = [
        "## Scheduled release review (advisory only)",
        "",
        f"Checked: {now.astimezone(JST).isoformat(timespec='seconds')} JST",
        "",
        "Due means the recorded time has passed for the pinned head. "
        "The owner must still check CI, approval, conflicts and measurement guards.",
        "No PR is merged, edited or approved by this workflow.",
        "",
        "| PR | Not before (JST) | Status |",
        "|---|---|---|",
    ]
    for result in sorted(results, key=lambda item: item.number):
        time = result.when.astimezone(JST).isoformat(timespec="seconds") if result.when else "—"
        lines.append(
            f"| [#{result.number}](https://github.com/{repo}/pull/{result.number}) "
            f"| {time} | {result.status} |"
        )
    if not results:
        lines.append("| — | — | No open reservations |")
    return "\n".join(lines) + "\n"


def main():
    try:
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        prs = list_open_prs(repo, os.environ.get("GH_TOKEN", ""))
        now = dt.datetime.now(dt.timezone.utc)
        results = [item for pr in prs if (item := review(pr, repo, now)) is not None]
        report = summary(results, repo, now)
        path = os.environ.get("GITHUB_STEP_SUMMARY")
        if path:
            with open(path, "a", encoding="utf-8") as output:
                output.write(report)
        print(report)
    except (ValueError, TypeError, AttributeError, OSError, urllib.error.URLError):
        # Do not print raw API data, tokens or untrusted PR text.
        print("::error::Reservation review failed or incomplete; no readiness inferred.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

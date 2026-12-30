import datetime as dt
import json
import unittest
from unittest.mock import patch

from review import list_open_prs, review, summary

REPO = "example/site"
HEAD = "a" * 40
MARKER = f"<!-- scheduled-release: 2027-01-01T17:00:00+09:00 {HEAD} -->"
NOW = dt.datetime(2027, 1, 1, 8, 0, tzinfo=dt.timezone.utc)


def pr(**kwargs):
    return dict({
        "number": 123, "body": MARKER, "state": "open", "draft": False,
        "base": {"ref": "main", "repo": {"full_name": REPO}},
        "head": {"sha": HEAD, "repo": {"full_name": REPO}},
    }, **kwargs)


class ReservationTests(unittest.TestCase):
    def test_ordinary_pr_ignored(self):
        self.assertIsNone(review(pr(body="Normal update"), REPO, NOW))

    def test_waiting_one_second_before(self):
        self.assertEqual(review(pr(), REPO, NOW - dt.timedelta(seconds=1)).status, "WAITING")

    def test_due_at_boundary_and_after(self):
        for t in (NOW, NOW + dt.timedelta(days=1)):
            self.assertEqual(review(pr(), REPO, t).status, "DUE_FOR_OWNER_REVIEW")

    def test_utc_equivalent(self):
        self.assertEqual(review(pr(body=MARKER.replace("17:00:00+09:00", "08:00:00Z")), REPO, NOW).status,
                         "DUE_FOR_OWNER_REVIEW")

    def test_crlf(self):
        self.assertEqual(review(pr(body="Review\r\n" + MARKER + "\r\n"), REPO, NOW).status,
                         "DUE_FOR_OWNER_REVIEW")

    def test_missing_timezone(self):
        self.assertEqual(review(pr(body=MARKER.replace("+09:00", "")), REPO, NOW).status, "INVALID_MARKER")

    def test_duplicate_marker(self):
        self.assertEqual(review(pr(body=MARKER + "\n" + MARKER), REPO, NOW).status, "INVALID_MARKER")

    def test_invalid_calendar_date(self):
        self.assertEqual(review(pr(body=MARKER.replace("01-01", "02-30")), REPO, NOW).status, "INVALID_DATE")

    def test_invalid_offset(self):
        self.assertEqual(review(pr(body=MARKER.replace("+09:00", "+29:00")), REPO, NOW).status, "INVALID_DATE")

    def test_invalid_offset_minute(self):
        self.assertEqual(review(pr(body=MARKER.replace("+09:00", "+09:99")), REPO, NOW).status, "INVALID_MARKER")

    def test_head_changed(self):
        changed = {"sha": "b"*40, "repo": {"full_name": REPO}}
        self.assertEqual(review(pr(head=changed), REPO, NOW).status, "HEAD_CHANGED")

    def test_draft_and_unknown_draft(self):
        for draft in (True, None):
            self.assertEqual(review(pr(draft=draft), REPO, NOW).status, "DRAFT_OR_UNKNOWN")

    def test_wrong_scope(self):
        for overrides in (
            {"base": {"ref": "dev", "repo": {"full_name": REPO}}},
            {"head": {"sha": HEAD, "repo": {"full_name": "other/fork"}}},
            {"head": {"sha": HEAD, "repo": None}},
            {"state": "closed"},
        ):
            self.assertEqual(review(pr(**overrides), REPO, NOW).status, "WRONG_SCOPE")

    def test_summary_excludes_untrusted_body(self):
        r = review(pr(body="secret-looking arbitrary text\n" + MARKER), REPO, NOW)
        result = summary([r], REPO, NOW)
        self.assertIn("DUE_FOR_OWNER_REVIEW", result)
        self.assertIn("2027-01-01T17:00:00+09:00", result)
        self.assertNotIn("secret-looking", result)
        self.assertIn("No PR is merged", result)

    def test_empty_summary(self):
        self.assertIn("No open reservations", summary([], REPO, NOW))

    def test_paginated_get_only(self):
        first = [pr(number=n) for n in range(1, 101)]
        second = [pr(number=101)]
        class Response:
            def __init__(self, payload):
                self.payload = payload
            def __enter__(self):
                return self
            def __exit__(self, *args):
                pass
            def read(self):
                return json.dumps(self.payload).encode()
        with patch("review.urllib.request.build_opener") as mock:
            opener = mock.return_value
            opener.open.side_effect = [Response(first), Response(second)]
            self.assertEqual(len(list_open_prs(REPO, "fake-token")), 101)
            for i, args in enumerate(opener.open.call_args_list, 1):
                req = args.args[0]
                self.assertEqual(req.get_method(), "GET")
                self.assertIn(f"page={i}", req.full_url)
                self.assertTrue(req.full_url.startswith("https://api.github.com/"))

    def test_missing_token_fails(self):
        with self.assertRaises(ValueError):
            list_open_prs(REPO, "")


if __name__ == "__main__":
    unittest.main()

import unittest
from scripts.triage_mobile_layout import classify, triage

class TestTriage(unittest.TestCase):
    def test_prose_only_when_contained_and_mobile(self):
        f={"kind":"scroll-review","tag":"table","className":"study-prose-table","contained":True}
        self.assertEqual(classify(f,640)[0],"EXPECTED_SCROLL")
        self.assertEqual(classify(f,641)[0],"REVIEW_REQUIRED")
        self.assertEqual(classify(dict(f,contained=False),320)[0],"REVIEW_REQUIRED")
    def test_unknown_scroll_is_not_safe(self):
        for tag in ("table","pre"):
            self.assertEqual(classify({"kind":"scroll-review","tag":tag,"contained":True},320)[0],"REVIEW_REQUIRED")
    def test_hard_overflow(self):
        self.assertEqual(classify({"kind":"page-overflow"},320)[0],"FIX_REQUIRED")
    def test_complete_report(self):
        r={"pages":["/fe/x/"],"widths":[320],"browser":"test","fixtures":{"status":"passed"},"records":[{"page":"/fe/x/","width":320,"status":"measured","findings":[]}]}
        self.assertEqual(triage(r)["records"][0]["decision"],"PASS")
        r["records"][0]["findings"]=[{"kind":"page-overflow"},{"kind":"scroll-review","tag":"table","className":"study-prose-table","contained":True}]
        self.assertEqual(triage(r)["records"][0]["decision"],"FIX_REQUIRED")
        r["records"]=[]
        with self.assertRaises(ValueError): triage(r)

if __name__=="__main__": unittest.main()

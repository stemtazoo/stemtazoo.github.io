import unittest
from scripts.compare_mobile_findings import compare

def report(findings, browser="test"):
    return {"browser":browser,"fixtures":{"status":"passed"},"pages":["/fe/x/"],"widths":[320],
            "records":[{"page":"/fe/x/","width":320,"status":"measured","viewport":320,"documentWidth":320,"findings":findings}]}

def f(text):
    return {"kind":"scroll-review","tag":"pre","text":text}

class CompareTests(unittest.TestCase):
    def test_multiset(self):
        r=compare(report([f("a"),f("a"),f("b")]),report([f("a"),f("c")]),["/fe/x/"])["records"][0]
        self.assertEqual((r["before"],r["after"]),(3,2))
        self.assertEqual(sum(x["count"] for x in r["no_longer_detected"]),2)
        self.assertEqual(r["newly_detected"][0]["identity"],"c")
        self.assertEqual(len(r["ambiguous_signatures"]),1)
    def test_id_and_whitespace(self):
        a=dict(f("old"),id="stable")
        b=dict(f("new"),id="stable")
        r=compare(report([a,f("a  b")]),report([b,f("a b")]),["/fe/x/"])["records"][0]
        self.assertEqual(len(r["matched"]),2)
        self.assertFalse(r["newly_detected"])
    def test_fail_closed(self):
        a=report([])
        for b in (report([],"different"),dict(a,records=[]),dict(a,records=a["records"]*2)):
            with self.assertRaises(ValueError): compare(a,b,["/fe/x/"])
        with self.assertRaises(ValueError): compare(a,a,["/fe/missing/"])

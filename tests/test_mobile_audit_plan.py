import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from plan_mobile_audit import plan

class AuditPlanTests(unittest.TestCase):
    def test_actual_permalink(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            f=root/"pages/fe/different.md"
            f.parent.mkdir(parents=True)
            f.write_text("---\npermalink: /fe/actual/\n---\n")
            self.assertEqual(plan(["/fe/actual/"],root)[0]["source"],"pages/fe/different.md")
            with self.assertRaises(ValueError): plan(["/fe/missing/"],root)
            f.with_name("duplicate.md").write_text(f.read_text())
            with self.assertRaises(ValueError): plan(["/fe/actual/"],root)
    def test_reject_bad_inputs(self):
        for raw in ([],["https://example.com/"],["/fe/../"],["/fe//x/"],["/fe/a/"]*2,[f"/fe/{i}/" for i in range(11)]):
            with self.assertRaises(ValueError): plan(raw,Path("."))

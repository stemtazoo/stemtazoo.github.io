import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from select_mobile_layout import select, LIMIT

class SelectionTests(unittest.TestCase):
    def test_four_themes(self):
        files={f"pages/{t}/different-filename.md":f"---\npermalink: /{t}/actual/\n---\n" for t in ("fe","gk","ds","sg")}
        self.assertEqual(set(select(files,files.get)["pages"]),{f"/{t}/actual/" for t in ("fe","gk","ds","sg")})
    def test_deleted_and_unresolved(self):
        p=select(["pages/fe/x.md","pages/gk/y.md"],{"pages/gk/y.md":"no front matter"}.get)
        self.assertEqual(len(p["excluded_sources"]),1)
        self.assertEqual(p["unresolved_sources"],["pages/gk/y.md"])
        self.assertFalse(p["pages"])
    def test_shared_and_limit(self):
        files={f"pages/fe/{i}.md":f"---\npermalink: /fe/{i}/\n---\n" for i in range(15)}
        p=select(list(files)+["assets/css/style.scss"],files.get)
        self.assertTrue(p["shared_sample"])
        self.assertEqual(len(p["pages"]),LIMIT)
        self.assertGreater(len(p["deferred_pages"]),0)
    def test_metadata_only(self):
        self.assertEqual(select(["pages/fe/x.md"],lambda _:"---\npermalink: '/fe/x/'\n---\n")["pages"],["/fe/x/"])
    def test_detector_regression_sample(self):
        for path in ("scripts/check_mobile_layout.py", "scripts/triage_mobile_layout.py"):
            plan = select([path], lambda _: None)
            self.assertTrue(plan["shared_sample"])
            self.assertEqual(len(plan["pages"]),7)
            self.assertTrue({"/fe/lru/", "/ds/left-join-where/", "/ds/sql-ddl-dml/", "/gk/confusion-matrix/"} <= set(plan["pages"]))
            self.assertFalse(plan["deferred_pages"])
    def test_manual(self):
        self.assertEqual(select([],lambda _:None)["pages"],[])
        self.assertEqual(len(select([],lambda _:None,True)["pages"]),5)

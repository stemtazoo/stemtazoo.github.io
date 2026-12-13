import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from agent_resource_lib import ROOT, PageRecord
from audit_agent_content import description_inventory


class DescriptionInventoryTests(unittest.TestCase):
    def test_lengths_duplicates_and_exclusions(self):
        pages = []
        for i, value in enumerate([None, "字"*79, "字"*80, "字"*119, "字"*120, "字"*160, "字"*161, "字"*80, ">", ""]):
            p = PageRecord(ROOT / "pages" / "fe" / f"test-{i}.md", "fe",
                           {"description": value, "permalink": f"/fe/test-{i}/"}, "")
            pages.append(p)
        pages[-1].excluded = True
        pages[-1].exclusion_reason = "redirect fixture"
        with patch("audit_agent_content.subprocess.check_output", return_value="fixture\n"):
            result = description_inventory(pages, [{"source_path": "bad.md"}])
        self.assertEqual([r["bucket"] for r in result["rows"]],
                         ["missing", "under_80", "80_to_119", "80_to_119", "120_to_160",
                          "120_to_160", "over_160", "80_to_119", "manual_parse_review", "excluded"])
        self.assertEqual(result["counts"]["parse_errors"], 1)
        self.assertEqual(result["source_commit"], "fixture")
        self.assertIn("exact_duplicate", result["rows"][2]["flags"])
        self.assertIn("exact_duplicate", result["rows"][7]["flags"])
        self.assertIsNone(result["rows"][-1]["length"])


if __name__ == "__main__":
    unittest.main()

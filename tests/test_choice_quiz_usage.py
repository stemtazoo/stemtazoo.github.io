import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_choice_quiz_usage import review

class ChoiceQuizUsageTests(unittest.TestCase):
    def test_unchanged_legacy(self):
        text = '<button data-old-choice="a">A</button>'
        self.assertEqual(review(text, text), [])
    def test_new_legacy(self):
        self.assertTrue(review("", '<button data-old-choice="a">A</button>'))
    def test_shared(self):
        text = '{% include study_choice_quiz_assets.html %}<div id="quiz" data-study-choice-quiz></div>'
        self.assertEqual(review("", text), ["shared adoption changed: verify rendered controls and fallback"])
    def test_missing_include(self):
        self.assertIn("shared-root/include structure needs review", review("", '<div id="quiz" data-study-choice-quiz></div>'))
    def test_fence_and_simulation(self):
        self.assertEqual(review("", '`\x60\x60html\n<button data-answer="a">A</button>\n`\x60\x60\n<button data-demo-choice="a">A</button>'), [])
    def test_mixed(self):
        before = '{% include study_choice_quiz_assets.html %}<div id="quiz" data-study-choice-quiz></div>'
        self.assertTrue(review(before, before+'<button data-legacy-choice="b">B</button>'))

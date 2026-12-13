"""CI selection must cover shared changes without claiming unrelated article coverage."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('selection', Path(__file__).resolve().parents[1] / 'scripts/select_interactive_checks.py')
selection = importlib.util.module_from_spec(spec)
spec.loader.exec_module(selection)
REGISTRY = {'lock': {'source': 'pages/fe/shared-exclusive-lock.md'},
            'commit': {'source': 'pages/fe/two-phase-commit.md'}}


class SelectionTests(unittest.TestCase):
    def test_registry_and_scenarios_have_identical_keys(self):
        import ast
        import json
        root = Path(__file__).resolve().parents[1]
        registry = json.loads((root / 'tests/browser/pilot.json').read_text())
        tree = ast.parse((root / 'scripts/check_interactive_demos.py').read_text())
        mapping = next(node.value for node in tree.body
                       if isinstance(node, ast.Assign)
                       and any(isinstance(t, ast.Name) and t.id == 'CHECKS' for t in node.targets))
        keys = [ast.literal_eval(key) for key in mapping.keys]
        functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        self.assertEqual(len(keys), len(set(keys)))
        self.assertEqual(set(keys), set(registry))
        self.assertTrue(all(isinstance(value, ast.Name) and value.id in functions
                            for value in mapping.values))
        for item in registry.values():
            self.assertTrue((root / item['source']).is_file(), item['source'])

    def test_article_changes_only_select_registered_page(self):
        self.assertEqual(selection.select(['pages/fe/shared-exclusive-lock.md'], REGISTRY)['pages'], ['lock'])

    def test_shared_changes_select_all_consumers(self):
        for path in ['assets/css/study-demo.css', '_layouts/page.html', '_includes/study_demo_assets.html',
                     '_config.yml', 'tests/browser/pilot.json', 'scripts/check_interactive_demos.py']:
            with self.subTest(path=path):
                self.assertEqual(selection.select([path], REGISTRY)['pages'], list(REGISTRY))

    def test_unregistered_articles_are_explicitly_uncovered(self):
        self.assertEqual(selection.select(['pages/gk/example.md'], REGISTRY),
                         {'pages': [], 'uncovered_articles': ['pages/gk/example.md']})

    def test_documentation_alone_does_not_build_site(self):
        self.assertEqual(selection.select(['docs/agent/interactive-learning-rules.md'], REGISTRY)['pages'], [])

    def test_dashboard_only_changes_do_not_select_pilots(self):
        paths = ['assets/css/fe-statistics.css', 'assets/js/fe-statistics.js',
                 'tests/browser/fe-statistics.cjs', 'tests/browser/sg-statistics.cjs',
                 'pages/fe/statistics.md']
        self.assertEqual(selection.select(paths, REGISTRY)['pages'], [])

    def test_dashboard_changes_do_not_mask_shared_or_registered_changes(self):
        paths = ['assets/js/fe-statistics.js', '_layouts/page.html']
        self.assertEqual(selection.select(paths, REGISTRY)['pages'], list(REGISTRY))
        paths = ['tests/browser/fe-statistics.cjs', 'pages/fe/shared-exclusive-lock.md']
        self.assertEqual(selection.select(paths, REGISTRY)['pages'], ['lock'])

    def test_workflow_or_selector_changes_still_select_all(self):
        for path in ['.github/workflows/interactive-demo-test.yml',
                     'scripts/select_interactive_checks.py', 'tests/browser/requirements.txt']:
            self.assertEqual(selection.select([path], REGISTRY)['pages'], list(REGISTRY))

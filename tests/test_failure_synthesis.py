"""Evidence checks for the synthesis handoff, not scheduler policy or mathematical proofs."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from proof_context import State
spec = importlib.util.spec_from_file_location('synthesis_integration', ROOT / 'research/controller-20261003/failure-synthesis/integrate.py')
integration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(integration)
PREFIX = 'B0/failure-synthesis-20261003/'
OLD = 'B0/structural-global-20261003/'


class FailureSynthesisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state = State(ROOT, ROOT / 'docs/proof-graph.yaml')
        raw = subprocess.check_output(['git', 'show', integration.BASE + ':docs/proof-graph.yaml'], cwd=ROOT, text=True)
        repaired, _ = integration.repair_baseline(raw)
        cls.before = yaml.safe_load(repaired)

    def test_graph_validates(self):
        self.assertEqual(self.state.validate()['errors'], [])

    def test_no_theorem_status_promoted(self):
        for old in self.before['nodes']:
            new = self.state.live[old['id']]
            self.assertEqual(new['status'], old['status'], old['id'])
            self.assertEqual(new.get('gate_accepted'), old.get('gate_accepted'), old['id'])

    def test_closing_routes_are_unchanged(self):
        self.assertEqual(self.state.routes, self.before['routes'])
        before = next(n for n in self.before['nodes'] if n['id'] == 'GLOBAL_CLOSING_LEMMA')
        self.assertEqual(self.state.live['GLOBAL_CLOSING_LEMMA']['requires'], before['requires'])

    def test_target_unchanged(self):
        baseline = subprocess.check_output(['git','show',integration.BASE+':docs/target.md'],cwd=ROOT)
        self.assertEqual((ROOT/'docs/target.md').read_bytes(),baseline)

    def test_review_premises_still_unaccepted(self):
        self.assertFalse(self.state.accepted(integration.REVIEW))
        self.assertFalse(self.state.accepted(integration.COMPARE_REVIEW))
        self.assertFalse(self.state.accepted('B0_MINIMUM_SOURCE_UPPER'))

    def test_sources_are_frozen_at_one_base(self):
        manifest = json.loads((ROOT / integration.PACKET / 'sources.json').read_text())
        self.assertEqual(manifest['read_base'], integration.BASE)
        self.assertEqual(set(manifest['inputs']), set(integration.SOURCES))
        for rel, row in manifest['inputs'].items():
            self.assertEqual(len(row['sha256']), 64)
            actual = subprocess.check_output(['git', 'rev-parse', integration.BASE + ':' + rel], cwd=ROOT, text=True).strip()
            self.assertEqual(row['git_blob'], actual, rel)

    def test_report_keeps_controls_separate(self):
        report = (ROOT / integration.PACKET / 'result.md').read_text()
        self.assertIn('These controls must remain separate.', report)
        self.assertIn('No mathematical', report)
        self.assertIn('No such comparison', report)


if __name__ == '__main__':
    unittest.main()

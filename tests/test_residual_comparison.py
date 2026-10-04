"""Evidence/scope regressions; never a mathematical review or scheduler snapshot."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from proof_context import State
BASE='d697b931be574742f23a3859fc31cda8d452ae6f'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/residual-cover'
REVIEW='B0_REVIEW_RESIDUAL_COVER_COMPARISON'
class ResidualComparisonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=State(ROOT,ROOT/'docs/proof-graph.yaml')
        cls.before=yaml.safe_load(subprocess.check_output(['git','show',BASE+':docs/proof-graph.yaml'],cwd=ROOT,text=True))
    def test_integrity(self): self.assertEqual(self.state.validate()['errors'],[])
    def test_no_old_promotions(self):
        for n in self.before['nodes']:
            actual=self.state.live[n['id']]
            self.assertEqual((actual['status'],actual.get('gate_accepted')),(n['status'],n.get('gate_accepted')))
    def test_routes_unchanged(self): self.assertEqual(self.state.routes,self.before['routes'])
    def test_review_still_unaccepted(self): self.assertFalse(self.state.accepted(REVIEW))
    def test_checks_and_frozen_outputs(self):
        freeze=json.loads((ROOT/PACKET/'freeze.json').read_text())
        self.assertFalse(freeze['jc2_completed'])
        for name,row in freeze['outputs'].items():
            self.assertEqual(hashlib.sha256((ROOT/PACKET/name).read_bytes()).hexdigest(),row['sha256'])
        checks=json.loads((ROOT/PACKET/'checks.json').read_text())
        self.assertEqual(checks['status'],'PASS'); self.assertEqual(checks['independent_mathematical_review'],'NOT RUN')
    def test_pivot_does_not_claim_bound(self):
        text=(ROOT/PACKET/'pivot.md').read_text()
        self.assertIn('not an obtained inequality',text)
        self.assertIn('Stop if the result is only',text)
if __name__=='__main__': unittest.main()

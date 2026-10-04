"""Integration/scope regressions, not independent mathematical reconstruction."""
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
BASE='c281ada3562dfb934209986158fd9f0d1509e0e2'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/unsaturated-extension'
REVIEW='B0_REVIEW_UNSATURATED_EXTENSION'
class UnsaturatedExtensionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=State(ROOT,ROOT/'docs/proof-graph.yaml')
        cls.before=yaml.safe_load(subprocess.check_output(['git','show',BASE+':docs/proof-graph.yaml'],cwd=ROOT,text=True))
    def test_integrity(self): self.assertEqual(self.state.validate()['errors'],[])
    def test_no_old_promotions(self):
        for n in self.before['nodes']:
            actual=self.state.live[n['id']]
            self.assertEqual((actual['status'],actual.get('gate_accepted')),(n['status'],n.get('gate_accepted')))
    def test_routes_unchanged(self):
        self.assertEqual({k: self.state.routes[k] for k in self.before['routes']}, self.before['routes'])
        n=next(n for n in self.before['nodes'] if n['id']=='GLOBAL_CLOSING_LEMMA')
        self.assertEqual(self.state.live[n['id']]['requires'],n['requires'])
    def test_sign_stays_gated(self):
        q=self.state.lane_queue
        j=q.jobs['B0/structural-global-20261003/complete-infinity-functional']
        self.assertIn('gate:B0_REVIEW_MAP_COUPLED_COMPARISON',q.readiness(j)['blocked_by'])
        self.assertFalse(self.state.accepted(REVIEW))
    def test_no_automatic_new_construction(self):
        q=self.state.lane_queue
        self.assertEqual(q.jobs['B0/failure-synthesis-20261003/construct-source-comparison']['state'],'blocked')
        j=q.jobs['B0/failure-synthesis-20261003/independent-comparison-review']
        self.assertEqual(j['state'],'blocked'); self.assertNotIn('candidate',j)
    def test_frozen_outputs(self):
        freeze=json.loads((ROOT/PACKET/'freeze.json').read_text())
        self.assertFalse(freeze['jc2_completed'])
        for name,row in freeze['outputs'].items():
            self.assertEqual(hashlib.sha256((ROOT/PACKET/name).read_bytes()).hexdigest(),row['sha256'])
    def test_exact_control_scope(self):
        checks=json.loads((ROOT/PACKET/'checks.json').read_text())
        self.assertEqual(checks['status'],'PASS')
        self.assertEqual(checks['independent_mathematical_review'],'NOT RUN')
        for item in checks['certificates']['whole_plane_point_defects']:
            self.assertFalse(item['coprime'])
            self.assertEqual((item['r'],item['s']),(2,4))
            self.assertEqual(item['point_length'],2*item['m']**2)
    def test_no_false_closure_claim(self):
        text=(ROOT/PACKET/'result.md').read_text()
        self.assertIn('Unrestricted JC2 remains OPEN',text)
        self.assertIn('NONCOPRIME',text)
        self.assertIn('coprime-cusp',text)
        self.assertIn('uniformly bounded degree',text)
if __name__=='__main__': unittest.main()

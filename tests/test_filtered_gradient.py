"""Publication and source-scope regressions, not mathematical reconstruction."""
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
BASE='888a53d0c20c45166a1574e396a0077d9d284e61'
PACKET='research/jobs/B0/failure-synthesis-20261003/construct-source-comparison/filtered-gradient'
AUTHOR='B0_FILTERED_GRADIENT_LIFT_AUTHOR_20261003'
REVIEW='B0_REVIEW_FILTERED_GRADIENT_LIFT'

class FilteredGradientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=State(ROOT,ROOT/'docs/proof-graph.yaml')
        cls.before=yaml.safe_load(subprocess.check_output(['git','show',BASE+':docs/proof-graph.yaml'],cwd=ROOT,text=True))
    def test_graph_queue(self): self.assertEqual(self.state.validate()['errors'],[])
    def test_old_acceptance_unchanged(self):
        for n in self.before['nodes']:
            now=self.state.live[n['id']]
            self.assertEqual((now['status'],now.get('gate_accepted')),(n['status'],n.get('gate_accepted')),n['id'])
    def test_routes_unchanged(self): self.assertEqual({k: self.state.routes[k] for k in self.before['routes']}, self.before['routes'])
    def test_target_plan_priors(self):
        for rel in ['docs/target.md','PLAN.md','docs/lane-queue.yaml']:
            self.assertEqual((ROOT/rel).read_bytes(),subprocess.check_output(['git','show',BASE+':'+rel],cwd=ROOT))
    def test_no_sign_review_accepted(self):
        for key in [AUTHOR,REVIEW,'B0_REVIEW_MAP_COUPLED_COMPARISON','B0_MINIMUM_SOURCE_UPPER','GLOBAL_CLOSING_LEMMA','INVERSE_THEOREM']:
            self.assertFalse(self.state.accepted(key),key)
    def test_review_candidate_and_no_replay(self):
        q=self.state.lane_queue
        review=q.jobs['B0/failure-synthesis-20261003/filtered-gradient-review']
        self.assertEqual(review['candidate'],PACKET+'/result.md')
        self.assertEqual(review['review_gate'],REVIEW)
        self.assertEqual(q.jobs['B0/failure-synthesis-20261003/construct-source-comparison']['state'],'blocked')
        sign=q.jobs['B0/structural-global-20261003/complete-infinity-functional']
        self.assertIn('gate:B0_REVIEW_MAP_COUPLED_COMPARISON',q.readiness(sign)['blocked_by'])
    def test_frozen_outputs_and_controls(self):
        freeze=json.loads((ROOT/PACKET/'freeze.json').read_text())
        self.assertEqual(freeze['read_base'],BASE)
        for name,row in freeze['outputs'].items():
            self.assertEqual(hashlib.sha256((ROOT/PACKET/name).read_bytes()).hexdigest(),row['sha256'])
        checks=json.loads((ROOT/PACKET/'checks.json').read_text())
        self.assertEqual(checks['status'],'PASS')
        self.assertEqual(checks['independent_mathematical_review'],'NOT RUN')
        self.assertFalse(checks['jc2_completed'])
        for group in ['annihilator_coefficient_oracle','dvr_image_rank_oracle','cross_factor_not_discarded','actual_infinity_primitive_lift']:
            self.assertGreater(checks['checks_by_group'][group],0)
    def test_explicit_scope_boundaries(self):
        text=(ROOT/PACKET/'result.md').read_text()
        for phrase in ['No hypothetical source is excluded.','Tor_1 of the QUOTIENT H','This is not a theorem that the FULL integrable matrix','No such']:
            self.assertIn(phrase,text)

if __name__=='__main__': unittest.main()

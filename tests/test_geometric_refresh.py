"""Conservative graph, provenance, and control regressions; not proof reconstruction."""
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
BASE='6a43359de796a06f836c8c5915d499244a82b02d'
PACKET='research/jobs/B0/geometric-refresh-20261004/collision-line-incidence'
REVIEW='B0_REVIEW_COLLISION_LINE_INCIDENCE'
PRODUCER='B0_COMPLETE_PENCIL_PROPERNESS'
ROUTE='B0_COMPLETE_SOURCE_PENCIL_20261004'
PREFIX='B0/geometric-refresh-20261004/'

class GeometricRefreshTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=State(ROOT,ROOT/'docs/proof-graph.yaml')
        cls.before=yaml.safe_load(subprocess.check_output(['git','show',BASE+':docs/proof-graph.yaml'],cwd=ROOT,text=True))
    def test_integrity(self): self.assertEqual(self.state.validate()['errors'],[])
    def test_old_statuses_preserved(self):
        for n in self.before['nodes']:
            actual=self.state.live[n['id']]
            self.assertEqual((actual['status'],actual.get('gate_accepted')),(n['status'],n.get('gate_accepted')))
    def test_conservative_route_extension(self):
        self.assertEqual({k:self.state.routes[k] for k in self.before['routes']},self.before['routes'])
        self.assertEqual(set(self.state.routes)-set(self.before['routes']),{ROUTE})
        self.assertEqual(self.state.routes[ROUTE]['requires'],{'all':[PRODUCER,REVIEW]})
        old=next(n for n in self.before['nodes'] if n['id']=='GLOBAL_CLOSING_LEMMA')
        self.assertEqual(self.state.live[old['id']]['requires'],old['requires'])
    def test_no_automatic_acceptance(self):
        for key in [REVIEW,PRODUCER,'INVERSE_THEOREM','JC2_RESOLUTION']:
            self.assertFalse(self.state.accepted(key),key)
        q=self.state.lane_queue; j=q.jobs[PREFIX+'complete-pencil-escape']
        self.assertIn('gate:'+REVIEW,q.readiness(j)['blocked_by'])
        self.assertEqual(q.jobs[PREFIX+'collision-line-incidence']['state'],'done')
    def test_design_cards_are_not_filler(self):
        q=self.state.lane_queue
        for key in ['marked-nef-certificate-design','protected-polynomial-patching-design','coexceptional-realization-design','sharp-dual-functional-design']:
            j=q.jobs[PREFIX+key]
            self.assertEqual(j['state'],'blocked'); self.assertFalse(q.readiness(j)['runnable'])
            self.assertIn('DESIGN ONLY',j['note'])
    def test_target_plan_priors_preserved(self):
        for rel in ['docs/target.md','PLAN.md','docs/lane-queue.yaml']:
            self.assertEqual((ROOT/rel).read_bytes(),subprocess.check_output(['git','show',BASE+':'+rel],cwd=ROOT))
    def test_old_sign_consumer_remains_blocked(self):
        q=self.state.lane_queue
        job=q.jobs['B0/structural-global-20261003/complete-infinity-functional']
        self.assertFalse(q.readiness(job)['runnable'])
        self.assertFalse(self.state.accepted('B0_REVIEW_MAP_COUPLED_COMPARISON'))
    def test_frozen_outputs(self):
        freeze=json.loads((ROOT/PACKET/'freeze.json').read_text())
        self.assertEqual(freeze['read_base'],BASE); self.assertFalse(freeze['jc2_completed'])
        for rel,row in freeze['outputs'].items():
            self.assertEqual(hashlib.sha256((ROOT/rel).read_bytes()).hexdigest(),row['sha256'])
    def test_explicit_control_strata(self):
        data=json.loads((ROOT/PACKET/'checks.json').read_text())
        self.assertEqual(data['status'],'PASS'); self.assertEqual(data['independent_mathematical_review'],'NOT RUN')
        rows={(r['a'],r['b']):r for r in data['constructible_image_certificates']}
        self.assertTrue(rows[0,0]['collision_exists']); self.assertFalse(rows[0,0]['zero_dimensional'])
        self.assertFalse(rows[1,1]['collision_exists']); self.assertFalse(rows[1,-1]['collision_exists'])
        self.assertTrue(rows[0,1]['collision_exists'])
    def test_prominent_discovery_not_promotion(self):
        for rel in ['README.md','AGENTS.md','docs/agent/rules.md','docs/research-programme.md']:
            self.assertIn('breakthrough-playbook.md',(ROOT/rel).read_text()[:1800])
        text=(ROOT/'docs/breakthrough-playbook.md').read_text()
        self.assertIn('closed universe of proofs',text)
        self.assertIn('Conditional-suffix spiral',text)
    def test_read_depth_and_reuse(self):
        text=(ROOT/'docs/breakthrough-sources-20261004.md').read_text()
        self.assertIn('0804.3172v3',text); self.assertIn('BOTH P and Q',text)
        self.assertIn('full article retrieval was blocked',text)
        result=(ROOT/PACKET/'result.md').read_text()
        self.assertIn('already proves',result); self.assertIn('properness',result)
        self.assertIn('ACTUAL constructible image',result)

if __name__=='__main__': unittest.main()

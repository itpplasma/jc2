"""Evidence/publication regressions; not a scheduler or mathematical review."""
from pathlib import Path
import importlib.util
import json
import sys
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from proof_context import State
spec=importlib.util.spec_from_file_location('restart',ROOT/'research/controller-20261004/architecture-restart/integrate.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class RestartTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.state=State(ROOT,ROOT/'docs/proof-graph.yaml')
        cls.before=yaml.safe_load(m.git(ROOT,'show',m.BASE+':docs/proof-graph.yaml'))
    def test_validator(self): self.assertEqual(self.state.validate()['errors'],[])
    def test_all_old_acceptances_preserved(self):
        for n in self.before['nodes']:
            actual=self.state.live[n['id']]
            self.assertEqual((actual['status'],actual.get('gate_accepted')),(n['status'],n.get('gate_accepted')))
    def test_routes_and_target_preserved(self):
        self.assertEqual(self.state.routes,self.before['routes'])
        self.assertEqual((ROOT/'docs/target.md').read_bytes(),m.git(ROOT,'show',m.BASE+':docs/target.md'))
    def test_review_is_not_author_completion(self):
        for gate in m.REVIEW_IDS:self.assertFalse(self.state.accepted(gate))
    def test_new_reports_are_not_jc2_claims(self):
        result=(ROOT/m.PACKET/'result.md').read_text()
        self.assertIn('do not prove JC2',result);self.assertIn('historical discovery',result)
    def test_reproducible_support(self):
        checks=json.loads((ROOT/m.PACKET/'checks.json').read_text())
        self.assertEqual(checks['status'],'PASS');self.assertFalse(checks['jc2_completed'])
        import hashlib
        self.assertEqual(checks['verifier_sha256'],hashlib.sha256((ROOT/m.PACKET/'verify.py').read_bytes()).hexdigest())
if __name__=='__main__':unittest.main()

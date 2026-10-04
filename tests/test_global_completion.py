"""Regression tests, not independent mathematical review."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/'research/jobs/B0/architecture-restart-20261004/global-completion'
CONTROL=ROOT/'research/controller-20261004/global-completion/integrate.py'

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

class GlobalCompletionTests(unittest.TestCase):
    def test_exact_replay(self):
        v=module(PACKET/'verify.py','global_completion_verify')
        self.assertEqual(v.run(),json.loads((PACKET/'checks.json').read_text()))
    def test_scopes_are_explicit(self):
        text=(PACKET/'result.md').read_text()
        for term in ['THREE-variable','n=2m-1','not a new discovery','No unrestricted JC2','not the whole marked-intersection-pairing job']:
            self.assertIn(term,text)
    def test_duplicate_yaml_rejected(self):
        mod=module(CONTROL,'global_completion_integrate')
        with self.assertRaises(ValueError): mod.load('nodes: []\nnodes: []\n')
    def test_transform_preserves_prior_acceptances(self):
        mod=module(CONTROL,'global_completion_integrate_fixture')
        graph=dict(nodes=[dict(id='B0_NEW_GLOBAL_INPUT',status='OPEN',evidence_refs=[]),
                          dict(id='GLOBAL_CLOSING_LEMMA',status='OPEN',requires={'any':['CLOSE_A','CLOSE_B']}),
                          dict(id='OLD',status='PROVED',gate_accepted=True)],research_links=[],routes={'r':{'requires':{'all':['OLD']}}})
        package=dict(id='architecture-restart-20261004',jobs={'marked-intersection-pairing':{'state':'open'},'marked-nonescape-criterion':{'state':'open'},'higher-order-degree-budget':{'state':'open','requires':['BUDGET_REVIEW']}})
        queue=dict(packages=[package,{'id':'unrelated','jobs':{'f':{'state':'blocked'}}}])
        data=dict(zip(mod.AUTHORITY,[yaml.safe_dump(graph,sort_keys=False),yaml.safe_dump(queue,sort_keys=False),'# Programme\n']))
        out,n=mod.transform(data)
        self.assertEqual(n,3)
        after=mod.load(out[mod.AUTHORITY[0]])
        byid={v['id']:v for v in after['nodes']}
        self.assertEqual(byid['OLD'],graph['nodes'][2])
        self.assertEqual(byid['GLOBAL_CLOSING_LEMMA'],graph['nodes'][1])
        self.assertEqual(after['routes'],graph['routes'])
        self.assertFalse(byid[mod.AUTHOR]['gate_accepted'])
        self.assertEqual(byid[mod.AUTHOR]['status'],'OPEN')
        newq=mod.load(out[mod.AUTHORITY[1]])
        self.assertEqual(newq['packages'][1],queue['packages'][1])
        for key,job in package['jobs'].items():
            self.assertEqual(newq['packages'][0]['jobs'][key]['state'],job['state'])
            self.assertEqual(newq['packages'][0]['jobs'][key].get('requires'),job.get('requires'))
        with self.assertRaises(ValueError): mod.transform(out)
    def test_existing_stage_hashes_when_present(self):
        manifest=PACKET/'freeze.json'
        if manifest.exists():
            import hashlib
            data=json.loads(manifest.read_text())
            for name,item in data['outputs'].items():
                self.assertEqual(hashlib.sha256((PACKET/name).read_bytes()).hexdigest(),item['sha256'])

if __name__=='__main__': unittest.main()

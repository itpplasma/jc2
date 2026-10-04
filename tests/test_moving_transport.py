"""Scope and integration checks; these do not certify the mathematical proofs."""
from __future__ import annotations
import copy
import importlib.util
from pathlib import Path
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT/'research/controller-20261004/moving-transport/integrate.py'
spec = importlib.util.spec_from_file_location('moving_transport_integration', PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def inputs():
    data={p:'# Existing document\n\nPreserve this paragraph.\n' for p in module.AUTHORITY}
    nodes=[dict(id='INVERSE_THEOREM',status='OPEN'),
           dict(id='GLOBAL_CLOSING_LEMMA',status='OPEN',requires={'any':['A','B']}),
           dict(id='B0_NEW_GLOBAL_INPUT',status='OPEN',evidence_refs=['A'],next_test='old'),
           dict(id='A',status='PROVED',gate_accepted=True),
           dict(id='B',status='OPEN',gate_accepted=False)]
    graph=dict(metadata={'frozen':'keep'},nodes=nodes,research_links=[],routes={'r':{'requires':{'all':['A','B']}}})
    data['docs/proof-graph.yaml']=yaml.safe_dump(graph,sort_keys=False)
    jobs={name:dict(state='open',requires=['A'],evidence='preserve') for name in module.HELD}
    jobs['old-review']=dict(state='done',review='frozen',evidence='keep')
    queue=dict(id='B0',packages=[dict(id='architecture-restart-20261004',consumer='B0_NEW_GLOBAL_INPUT',jobs=jobs),
                               dict(id='other',jobs={'running':{'state':'running','token':'keep'}})])
    data['docs/queue/b0.yaml']=yaml.safe_dump(queue,sort_keys=False)
    return data


class MovingTransportIntegration(unittest.TestCase):
    def test_preserves_old_math_and_adds_only_unaccepted_nodes(self):
        before=inputs(); out,receipt=module.transform(before)
        g0=module.load(before['docs/proof-graph.yaml']); g1=module.load(out['docs/proof-graph.yaml'])
        self.assertEqual(g0['routes'],g1['routes'])
        self.assertEqual(g0['metadata'],g1['metadata'])
        prior={n['id']:n for n in g0['nodes']}; now={n['id']:n for n in g1['nodes']}
        for key,node in prior.items():
            self.assertEqual(node['status'],now[key]['status'])
            self.assertEqual(node.get('gate_accepted'),now[key].get('gate_accepted'))
        for key in module.IDS:
            self.assertEqual(now[key]['status'],'OPEN')
            self.assertFalse(now[key]['gate_accepted'])
        self.assertEqual(receipt['mathematical_gates_accepted'],0)
        self.assertFalse(receipt['jc2_completed'])

    def test_preserves_old_evidence_and_prerequisites(self):
        before=inputs(); out,receipt=module.transform(before)
        q0=module.load(before['docs/queue/b0.yaml']); q1=module.load(out['docs/queue/b0.yaml'])
        self.assertEqual(q0['packages'][1],q1['packages'][1])
        for name in module.HELD:
            old=q0['packages'][0]['jobs'][name]; new=q1['packages'][0]['jobs'][name]
            self.assertEqual(new['state'],'blocked')
            self.assertEqual(new['requires'],old['requires'])
            self.assertEqual(new['evidence'],old['evidence'])
        self.assertEqual(len(q1['packages'][-1]['jobs']),8)
        self.assertEqual(receipt['new_queue_jobs'],8)

    def test_does_not_stop_running_capsule(self):
        before=inputs(); queue=module.load(before['docs/queue/b0.yaml'])
        queue['packages'][0]['jobs'][module.HELD[0]]['state']='running'
        before['docs/queue/b0.yaml']=yaml.safe_dump(queue,sort_keys=False)
        out,receipt=module.transform(before)
        after=module.load(out['docs/queue/b0.yaml'])
        self.assertEqual(after['packages'][0]['jobs'][module.HELD[0]],queue['packages'][0]['jobs'][module.HELD[0]])
        self.assertNotIn(module.HELD[0],receipt['discovery_jobs_held'])

    def test_duplicate_yaml_rejected(self):
        with self.assertRaises(ValueError):
            module.load('x: 1\nx: 2\n')

    def test_repeated_integration_rejected(self):
        output,_=module.transform(inputs())
        with self.assertRaises(ValueError):
            module.transform(output)

    def test_strategy_preserves_existing_text(self):
        out,_=module.transform(inputs())
        for path in module.AUTHORITY:
            if not path.endswith('.yaml'):
                self.assertIn('Preserve this paragraph.',out[path])
        self.assertIn('Endpoint differences can cancel poles',out[module.IDEAS])
        self.assertIn('not all of C[t,s]',out[module.IDEAS])
        self.assertIn('rational-point',out['docs/literature.md'])


if __name__=='__main__':
    unittest.main()

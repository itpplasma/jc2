"""Scope-preserving integration and independent coefficient regressions."""
import copy
import importlib.util
from pathlib import Path
import unittest
import yaml

ROOT=Path(__file__).resolve().parents[1]
PACKET=ROOT/'research/jobs/B0/architecture-restart-20261004/order-four'
CONTROL=ROOT/'research/controller-20261004/degree-budget-order4'

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

I=module(CONTROL/'integrate.py','order4_integration')
V=module(PACKET/'verify.py','order4_verifier')

def fixture():
    graph=dict(nodes=[dict(id='B0_NEW_GLOBAL_INPUT',status='OPEN'),
        dict(id='GLOBAL_CLOSING_LEMMA',status='OPEN',requires=dict(any=['B0_NEW_GLOBAL_INPUT'])),
        dict(id='OLD_REVIEW',status='PROVED',gate_accepted=True)],
        research_links=[],routes={'existing':{'requires':{'all':['GLOBAL_CLOSING_LEMMA']}}})
    package=dict(id='architecture-restart-20261004',jobs={
        'higher-order-degree-budget':dict(state='open',requires=['OLD_REVIEW']),
        'degree-budget-hostile-control':dict(state='blocked')})
    queue=dict(packages=[dict(id='unrelated',jobs={}),package])
    return {'docs/proof-graph.yaml':yaml.safe_dump(graph,sort_keys=False),
        'docs/queue/b0.yaml':yaml.safe_dump(queue,sort_keys=False),
        'docs/research-programme.md':'# Programme\n',
        'docs/literature.md':'# Literature\n'}

class FourthOrder(unittest.TestCase):
    def test_full_coefficient_solutions(self):
        for m in (2,3,5):
            answer=V.linear_obstruction(m)
            self.assertEqual(answer['forced_order4_coefficient'],str(V.s.Rational(m**4,4)))
            self.assertGreater(answer['free_parameters'],0)

    def test_third_order_witness_not_exact_keller(self):
        s,x,y,t=V.s,V.x,V.y,V.t
        m=2;k=2*m-1
        P=x+t*x**m+s.Rational(m*m,2*k)*t*t*x**k
        Q=y-m*t*x**(m-1)*y+s.Rational(m*m,2)*t*t*x**(k-1)*y
        error=V.jac(P,Q)-1
        self.assertEqual(s.expand(error),4*t**4*x**4)
        self.assertEqual(s.Poly(error,t).coeff_monomial(t**3),0)

    def test_existing_acceptances_and_routes_unchanged(self):
        inputs=fixture(); saved=copy.deepcopy(inputs)
        outputs,count=I.transform(inputs)
        self.assertEqual(inputs,saved)
        old=I.load(inputs['docs/proof-graph.yaml']); new=I.load(outputs['docs/proof-graph.yaml'])
        self.assertEqual(count,3);self.assertEqual(old['routes'],new['routes'])
        nodes={n['id']:n for n in new['nodes']}
        self.assertTrue(nodes['OLD_REVIEW']['gate_accepted'])
        self.assertFalse(nodes[I.AUTHOR]['gate_accepted'])
        self.assertFalse(nodes[I.REVIEW]['gate_accepted'])
        self.assertEqual(nodes[I.AUTHOR]['status'],'OPEN')

    def test_general_all_order_and_hostile_jobs_stay_open_or_blocked(self):
        outputs,_=I.transform(fixture())
        queue=I.load(outputs['docs/queue/b0.yaml'])
        self.assertEqual(queue['packages'][0],dict(id='unrelated',jobs={}))
        jobs=queue['packages'][1]['jobs']
        self.assertEqual(jobs['higher-order-degree-budget']['state'],'open')
        self.assertEqual(jobs['higher-order-degree-budget']['requires'],['OLD_REVIEW'])
        self.assertEqual(jobs['degree-budget-hostile-control']['state'],'blocked')
        self.assertEqual(jobs['independent-order-four-review']['review_gate'],I.REVIEW)

    def test_duplicate_publication_refused(self):
        outputs,_=I.transform(fixture())
        with self.assertRaisesRegex(ValueError,'Already integrated'): I.transform(outputs)

    def test_duplicate_yaml_keys_refused(self):
        with self.assertRaisesRegex(ValueError,'Duplicate YAML key'): I.load('x: 1\nx: 2\n')

    def test_prior_art_and_limits_prominent(self):
        text=(PACKET/'result.md').read_text()
        for phrase in ('Anick','26.17','m^4/4','NOT a','uniform','not a historical-priority'):
            self.assertIn(phrase,text)
        outputs,_=I.transform(fixture())
        self.assertIn('no such bound is proved',outputs['docs/research-programme.md'])

if __name__=='__main__': unittest.main()

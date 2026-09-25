"""Candidate goal composition and typed relevance; no mathematical certification."""
import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
import yaml

SPEC = importlib.util.spec_from_file_location('proof_context_map', Path(__file__).parents[1]/'scripts/_proof_context_graph.py')
pc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pc)

class ProofMapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root/'docs').mkdir()
        names = ['INVERSE_THEOREM','EXACT_COUNTEREXAMPLE','JC2_RESOLUTION','DISTINCT','FULL','GATE','R6','R7','COVERAGE','R6_OTHER','R7_OTHER','ALG','UNIVERSAL_SCOPE','M7','M9','CONNECTOR','TOPO_SCOPE','HELPER','SCOPED','PAIR','VERIFY']
        nodes = {k:{'id':k,'status':'OPEN'} for k in names}
        nodes['JC2_RESOLUTION']['requires']={'any':['INVERSE_THEOREM','EXACT_COUNTEREXAMPLE']}
        nodes['GATE']['requires']={'all':['FULL',{'unknown':'historical-scope-transfer'}]}
        nodes['R6']['requires']={'all':['GATE','R6_OTHER']}
        nodes['R7']['requires']={'all':['GATE','R7_OTHER']}
        nodes['SCOPED']['status']='INDEPENDENT-PASS-WITH-SCOPE'
        nodes['M9']['evidence_refs']=['SCOPED']
        self.data={'nodes':list(nodes.values()),'routes':{
          'W16':{'goal':'INVERSE_THEOREM','scope':'prospective universal','requires':{'all':['ALG','UNIVERSAL_SCOPE']}},
          'GEOMETRY':{'goal':'DISTINCT','scope':'distinct-image sector only','requires':{'all':['M7','M9']}},
          'GEOMETRY_COMPLETE':{'goal':'FULL','scope':'full literal sector','requires':{'all':['DISTINCT',{'unknown':'complement'}]}},
          'TOPOLOGY':{'goal':'FULL','scope':'full literal sector','requires':{'all':['CONNECTOR','TOPO_SCOPE']}},
          'COVERING':{'goal':'INVERSE_THEOREM','scope':'prospective universal','requires':{'all':['COVERAGE','R6','R7']}},
          'POISSON':{'goal':'EXACT_COUNTEREXAMPLE','scope':'verified witness','requires':{'all':['PAIR','VERIFY']}}},
          'research_links':[{'from':'HELPER','to':'FULL','reason':'Potential marked normalization'}]}
        (self.root/'PLAN.md').write_text('---\nactive: [ALG, M7, M9, HELPER]\nreserve: []\n---\n')
        self.save()
    def tearDown(self): self.temp.cleanup()
    def save(self):
        (self.root/'docs/proof-graph.yaml').write_text(yaml.safe_dump(self.data,sort_keys=False))
        self.st=pc.State(self.root,self.root/'docs/proof-graph.yaml')
    def accept(self,*keys):
        for key in keys:self.st.nodes[key].update(status='INDEPENDENT-PASS-WITH-SCOPE',gate_accepted=True,review='test-review.md')
    def test_registry_defines_goal_or_without_copying_expression(self):
        self.assertEqual(self.st.options('DISTINCT'),[frozenset(['M7','M9'])]);self.assertNotIn('requires',self.st.nodes['DISTINCT'])
    def test_one_complete_universal_route_suffices(self): self.accept('ALG','UNIVERSAL_SCOPE');self.assertEqual(self.st.options('INVERSE_THEOREM'),[frozenset()])
    def test_one_universal_sublemma_does_not_suffice(self): self.accept('ALG');self.assertNotIn(frozenset(),self.st.options('INVERSE_THEOREM'))
    def test_distinct_sector_does_not_close_full_sector(self):
        self.accept('M7','M9');self.assertNotIn(frozenset(),self.st.options('FULL'));self.assertTrue(any('UNKNOWN:complement' in s for s in self.st.options('FULL')))
    def test_full_sector_does_not_discharge_historical_transfer(self): self.accept('FULL');self.assertEqual(self.st.options('GATE'),[frozenset(['UNKNOWN:historical-scope-transfer'])])
    def test_historical_gate_alone_does_not_close_r6_r7(self):
        self.accept('GATE');self.assertEqual(self.st.options('R6'),[frozenset(['R6_OTHER'])]);self.assertEqual(self.st.options('R7'),[frozenset(['R7_OTHER'])])
    def test_covering_keeps_exhaustiveness_obligation(self): self.accept('R6','R7');self.assertEqual(self.st.route('COVERING')['minimal_open_sets'],[['COVERAGE']])
    def test_shared_gate_is_not_counted_twice(self):
        self.accept('FULL');self.assertEqual(self.st.options({'all':['R6','R7']}),[frozenset(['UNKNOWN:historical-scope-transfer','R6_OTHER','R7_OTHER'])])
    def test_scoped_evidence_is_not_boolean_parent_closure(self): self.assertEqual(self.st.options('M9'),[frozenset(['M9'])]);self.assertEqual(self.st.options('SCOPED'),[frozenset(['SCOPED'])])
    def test_research_links_never_change_open_sets(self):
        before=self.st.options('INVERSE_THEOREM');self.accept('HELPER');self.assertEqual(before,self.st.options('INVERSE_THEOREM'))
    def test_research_impact_is_typed_and_reaches_target(self):
        result=self.st.impact('HELPER');self.assertEqual(result['shortest_relevance_paths']['INVERSE_THEOREM'][0]['kind'],'research-only (NOT implication)');self.assertFalse(result['proof_certificate'])
    def test_evidence_impact_is_typed(self): self.assertEqual(self.st.impact('SCOPED')['direct_consumers'][0]['kind'],'evidence/context')
    def test_work_start_gate_is_not_a_proof_dependency(self):
        self.st.nodes['HELPER']['start_requires']=['ALG'];self.assertEqual(self.st.options('HELPER'),[frozenset(['HELPER'])]);self.assertTrue(any(e['kind']=='work-start-gate' for e in self.st.impact('ALG')['direct_consumers']))
    def test_counterexample_does_not_prove_inverse(self):
        self.accept('PAIR','VERIFY');self.assertEqual(self.st.options('EXACT_COUNTEREXAMPLE'),[frozenset()]);self.assertNotIn(frozenset(),self.st.options('INVERSE_THEOREM'));self.assertNotIn('INVERSE_THEOREM',self.st.impact('PAIR')['shortest_relevance_paths'])
    def test_cycle_through_route_goal_fails(self):
        self.st.routes['GEOMETRY']['requires']='FULL'
        with self.assertRaises(ValueError):self.st.options('FULL')
        with self.assertRaises(ValueError):self.st.proof_map('FULL')
    def test_bad_research_endpoint_fails_validation(self): self.st.data['research_links'][0]['to']='ABSENT';self.assertTrue(self.st.validate()['errors'])
    def test_duplicate_yaml_key_is_not_silently_discarded(self):
        p=self.root/'docs/proof-graph.yaml';p.write_text('nodes: []\nnodes: []\n')
        with self.assertRaisesRegex(ValueError,'Duplicate live YAML key'):pc.load_graph(p)
    def test_map_is_generated_from_logic_not_evidence(self):
        rendered=self.st.proof_map();self.assertIn('AND',rendered);self.assertIn('OR: registered candidate routes',rendered);self.assertIn('? historical-scope-transfer',rendered);self.assertIn('see above',rendered);self.assertNotIn('SCOPED [',rendered)
    def test_cli_map_and_impact(self):
        for args in (['--map'],['--impact','HELPER']):
            stream=io.StringIO()
            with contextlib.redirect_stdout(stream):self.assertEqual(pc.main(['--repo',str(self.root),*args]),0)
            self.assertTrue(stream.getvalue())
    def test_ambiguous_goal_logic_fails(self): self.st.nodes['FULL']['requires']='M7';self.assertRaises(ValueError,self.st.options,'FULL');self.assertTrue(self.st.validate()['errors'])
    def test_merged_method_is_not_copied_as_a_proof_edge(self):
        self.st.nodes['HELPER']['merged_into']=['M9'];self.assertTrue(any(e['kind']=='merged-method (NOT implication)' for e in self.st.impact('HELPER')['direct_consumers']));self.assertEqual(self.st.options('HELPER'),[frozenset(['HELPER'])])
    def test_new_relation_graph_validates(self): self.assertEqual(self.st.validate()['errors'],[])
if __name__=='__main__':unittest.main()

#!/usr/bin/env python3
"""Author regression tests, not an independent mathematics review."""
import unittest
from _proof_context_graph import index_nodes, diagnostics, dependency_closure, render_tree

class Integrity(unittest.TestCase):
    def node(self,name,status='OPEN',deps=None):
        return {'id':name,'status':status,'statement':name,'depends_on':deps or []}
    def test_misplaced_visible_without_promotion(self):
        b=self.node('B','INDEPENDENT-PASS-WITH-SCOPE')
        data={'nodes':[self.node('A',deps=['B'])],'blocked_inferences':[b,{'inference':'noetherian => bounded poles'}]}
        nodes=index_nodes(data)
        self.assertEqual(dependency_closure({'A'},nodes,-1),{'A','B'})
        self.assertEqual(nodes['B']['status'],'INDEPENDENT-PASS-WITH-SCOPE')
        self.assertEqual(diagnostics(data,nodes)['misplaced_node_records'],['B'])
        self.assertFalse(diagnostics(data,nodes)['dependency_certificate'])
    def test_unknown_dependency_fails(self):
        data={'nodes':[self.node('A',deps=['MISSING'])]}
        nodes=index_nodes(data)
        self.assertEqual(len(diagnostics(data,nodes)['unknown_dependencies']),1)
        with self.assertRaisesRegex(ValueError,'unknown dependency'):
            dependency_closure({'A'},nodes,1)
    def test_duplicate_fails(self):
        with self.assertRaisesRegex(ValueError,'duplicate'):
            index_nodes({'nodes':[self.node('A'),self.node('A')]})
    def test_cross_container_duplicate_fails(self):
        with self.assertRaisesRegex(ValueError,'duplicate'):
            index_nodes({'nodes':[self.node('A')],'blocked_inferences':[self.node('A')]})
    def test_missing_root_reported(self):
        data={'nodes':[self.node('A')],'metadata':{'primary_frontier':'ABSENT'}}
        self.assertEqual(diagnostics(data,index_nodes(data))['unknown_metadata_roots'],{'primary_frontier':'ABSENT'})
    def test_transitive_missing_not_silently_lost(self):
        nodes=index_nodes({'nodes':[self.node('A',deps=['B']),self.node('B',deps=['MISSING'])]})
        with self.assertRaisesRegex(ValueError,'MISSING'):
            dependency_closure({'A'},nodes,-1)
    def test_typed_dependencies_and_cycle_terminate(self):
        a=self.node('A'); a['applicability_depends_on']=['B']
        nodes=index_nodes({'nodes':[a,self.node('B',deps=['A'])]})
        self.assertEqual(dependency_closure({'A'},nodes,-1),{'A','B'})
    def test_bad_dependency_shape_rejected(self):
        a=self.node('A'); a['depends_on']='B'
        with self.assertRaisesRegex(ValueError,'list'):
            diagnostics({'nodes':[a]},index_nodes({'nodes':[a]}))
    def test_tree_marks_shared_subtree_and_depth_limit(self):
        # Hand-built DAG oracle: A has two routes to the same scoped source D.
        data={'nodes':[self.node('A','OPEN',['B','C']),
                       self.node('B','AUTHOR-PROOF',['D']),
                       self.node('C','CONDITIONAL',['D']),
                       self.node('D','INDEPENDENT-PASS-WITH-SCOPE')]}
        text=render_tree({'A'},index_nodes(data),2)
        self.assertIn('`D` [INDEPENDENT-PASS-WITH-SCOPE]',text)
        self.assertIn('↩ see `D`',text)
        shallow=render_tree({'A'},index_nodes(data),0)
        self.assertIn('2 direct / 3 total dependency node(s) omitted at depth limit',shallow)
    def test_tree_marks_cycles_and_rejects_hidden_unknown_dependency(self):
        cyclic=index_nodes({'nodes':[self.node('A',deps=['B']),self.node('B',deps=['A'])]})
        self.assertIn('↻ cycle to `A`',render_tree({'A'},cyclic,-1))
        self_cycle=index_nodes({'nodes':[self.node('A',deps=['A'])]})
        self.assertIn('↻ cycle to `A`',render_tree({'A'},self_cycle,-1))
        unknown=index_nodes({'nodes':[self.node('A',deps=['B']),self.node('B',deps=['MISSING'])]})
        with self.assertRaisesRegex(ValueError,'MISSING'):
            render_tree({'A'},unknown,0)
    def test_tree_prints_recorded_source_and_review(self):
        node=self.node('A')
        node.update(file='research/proof.md',review='research/review.md')
        text=render_tree({'A'},index_nodes({'nodes':[node]}),0)
        self.assertIn('source: `research/proof.md`',text)
        self.assertIn('review: `research/review.md`',text)

if __name__=='__main__': unittest.main()

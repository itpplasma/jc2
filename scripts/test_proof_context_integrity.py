#!/usr/bin/env python3
"""Run current query regressions and independent malformed-graph fixtures.

The former runner imported removed diagnostics/tree APIs and failed before any
check ran. Graph structure now belongs to proof_graph_integrity.inspect; query
behavior belongs to the temporary-Git suite in tests/test_proof_context.py.
These checks certify tool behavior, not mathematics.
"""
import importlib.util
from pathlib import Path
import unittest

from _proof_context_graph import index_nodes
from proof_graph_integrity import inspect, load

# Retain the standalone entry point while running the authoritative query suite.
QUERY_TESTS = Path(__file__).resolve().parents[1] / 'tests/test_proof_context.py'
SPEC = importlib.util.spec_from_file_location('current_query_tests', QUERY_TESTS)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
QueryTests = MODULE.QueryTests


class Integrity(unittest.TestCase):
    def node(self, name, deps=None):
        return {'id': name, 'status': 'OPEN', 'statement': name,
                'depends_on': deps or [], 'files': []}

    def test_misplaced_record_visible_but_rejected(self):
        data = {'nodes': [self.node('A', ['B'])],
                'blocked_inferences': [self.node('B')]}
        self.assertIn('B', index_nodes(data))
        audit = inspect(data)
        self.assertEqual(audit['misplaced_nodes'], ['B'])
        self.assertTrue(any('unresolved dependency' in e for e in audit['errors']))
        self.assertFalse(audit['mathematical_certification'])

    def test_unknown_dependency_rejected(self):
        audit = inspect({'nodes': [self.node('A', ['MISSING'])]})
        self.assertEqual(audit['errors'], ["A: unresolved dependency 'MISSING'"])

    def test_duplicate_node_rejected(self):
        data = {'nodes': [self.node('A'), self.node('A')]}
        with self.assertRaisesRegex(ValueError, '[Dd]uplicate'):
            index_nodes(data)
        self.assertIn('duplicate node id: A', inspect(data)['errors'])

    def test_cross_container_duplicate_rejected(self):
        data = {'nodes': [self.node('A')],
                'blocked_inferences': [self.node('A')]}
        with self.assertRaisesRegex(ValueError, '[Dd]uplicate'):
            index_nodes(data)
        self.assertIn('id in both nodes and blocked_inferences: A',
                      inspect(data)['errors'])

    def test_missing_root_rejected(self):
        data = {'nodes': [self.node('A')],
                'metadata': {'primary_frontier': 'ABSENT'}}
        self.assertIn('declared root is not a node: ABSENT', inspect(data)['errors'])

    def test_cycle_rejected(self):
        data = {'nodes': [self.node('A', ['B']), self.node('B', ['A'])]}
        self.assertTrue(any('dependency cycle' in e for e in inspect(data)['errors']))

    def test_bad_dependency_shape_rejected(self):
        node = self.node('A'); node['depends_on'] = 'B'
        self.assertIn('A: depends_on is not a list', inspect({'nodes': [node]})['errors'])

    def test_duplicate_yaml_key_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate YAML mapping key'):
            load('nodes: []\nnodes: []\n')

    def test_acyclic_shared_dependency_has_no_error(self):
        # A has two routes to D: this is a DAG, not a cycle or AND-proof claim.
        data = {'nodes': [self.node('A', ['B', 'C']), self.node('B', ['D']),
                          self.node('C', ['D']), self.node('D')]}
        audit = inspect(data)
        self.assertEqual(audit['errors'], [])
        self.assertEqual(audit['nodes'], 4)
        self.assertFalse(audit['mathematical_certification'])


if __name__ == '__main__':
    unittest.main()

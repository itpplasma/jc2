#!/usr/bin/env python3
"""Behavioral checks for bounded diagnostics and explicit context requests."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_evidence_consistency as evidence
import _proof_context_graph as context


def run_main(module, args):
    output = io.StringIO()
    with patch('sys.argv', [module.__file__, *args]), contextlib.redirect_stdout(output):
        status = module.main()
    return status, output.getvalue()


class ConciseOutput(unittest.TestCase):
    def test_evidence_samples_preserve_strict_failure_and_verbose_details(self):
        nodes = [{'id': f'CHECK_{i}', 'status': 'EXACT-COMPUTATION-SCOPED',
                  'checker': 'check.py'} for i in range(12)]
        nodes.append({'id': evidence.ACTIVE_CLOSURE_ROOT,
                      'depends_on': [n['id'] for n in nodes]})
        with patch.object(evidence, 'load_graph', return_value=({}, nodes)), \
                patch.object(evidence, 'load_frozen', return_value={}):
            status, default = run_main(evidence, [])
            strict, short = run_main(evidence, ['--strict'])
            full_status, full = run_main(evidence, ['--strict', '--verbose'])
        self.assertEqual(status, 0)
        self.assertEqual((strict, full_status), (1, 1))
        self.assertIn('active=12', default)
        self.assertEqual(short.count('WARNING [active]'), 3)
        self.assertEqual(full.count('WARNING [active]'), 12)
        self.assertIn('CHECK_9:', full)

    def test_review_errors_are_bounded_but_still_fail(self):
        nodes = [{'id': f'UNREVIEWED_{i}', 'status': 'INDEPENDENT-PASS'} for i in range(10)]
        with patch.object(evidence, 'load_graph', return_value=({}, nodes)), \
                patch.object(evidence, 'load_frozen', return_value={}):
            status, short = run_main(evidence, [])
            full_status, full = run_main(evidence, ['--verbose'])
        self.assertEqual((status, full_status), (1, 1))
        self.assertIn('ERRORS: 10', short)
        self.assertEqual(short.count('  ERROR '), 3)
        self.assertEqual(full.count('  ERROR '), 10)

    def test_tree_depth_and_file_list_are_explicit(self):
        data = {'metadata': {'primary_frontier': 'ROOT'}, 'nodes': [
            {'id': 'ROOT', 'statement': 'Full root statement', 'depends_on': ['CHILD'],
             'files': ['root.md']},
            {'id': 'CHILD', 'statement': 'Full child statement', 'files': ['child.md']}]}
        with patch.object(context, 'load_graph', return_value=data):
            _, short = run_main(context, ['--frontier', '--tree'])
            _, full = run_main(context, ['--frontier', '--tree', '1'])
            _, files = run_main(context, ['--node', 'ROOT', '--all-deps', '--list-files'])
            _, node = run_main(context, ['--node', 'CHILD'])
        self.assertNotIn('Full child statement', short)
        self.assertIn('1 direct / 1 total', short)
        self.assertIn('Full child statement', full)
        self.assertEqual(files, 'child.md\nroot.md\n')
        self.assertIn('Full child statement', node)

    def test_graph_defects_counted_and_full_details_opt_in(self):
        data = {'nodes': [{'id': 'ROOT', 'depends_on': [f'ABSENT_{i}' for i in range(10)]}]}
        with patch.object(context, 'load_graph', return_value=data):
            status, short = run_main(context, ['--validate'])
            full_status, full = run_main(context, ['--validate', '--verbose'])
        self.assertEqual((status, full_status), (2, 2))
        self.assertIn('count: 10', short)
        self.assertNotIn('ABSENT_9', short)
        self.assertIn('ABSENT_9', full)

    def test_safe_loader_rejects_object_construction(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'graph.yaml'
            path.write_text('!!python/object:builtins.object {}')
            with self.assertRaises(context.yaml.YAMLError):
                context.load_graph(path)


if __name__ == '__main__':
    unittest.main()

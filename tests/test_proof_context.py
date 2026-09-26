"""Regression tests use real temporary Git history, not network or model calls."""
import importlib.util
import json
import subprocess
import tempfile
import unittest
import contextlib
import io
from pathlib import Path
import yaml

SPEC = importlib.util.spec_from_file_location('proof_context', Path(__file__).parents[1]/'scripts/_proof_context_graph.py')
pc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pc)


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root/'docs').mkdir()
        def run(*args):
            return subprocess.check_output(['git','-C',str(self.root),*args], text=True).strip()
        self.run_git = run
        run('init','-q')
        run('config','user.email','test@example.invalid')
        run('config','user.name','Test')
        old = {'nodes':[{'id':'OLD','status':'OPEN','statement':'Archived test','files':['old.md']}]}
        (self.root/'docs/proof-graph.yaml').write_text(yaml.safe_dump(old))
        (self.root/'old.md').write_text('immutable evidence\n')
        run('add','docs/proof-graph.yaml','old.md')
        run('commit','-qm','archive')
        self.base = run('rev-parse','HEAD')
        self.data = {'metadata':{'archive':{'commit':self.base,'path':'docs/proof-graph.yaml'}},
          'nodes':[{'id':'A','status':'OPEN','sharpness':'L2','output':'research/a'},
                   {'id':'B','status':'OPEN','sharpness':'L4','output':'research/b'},
                   {'id':'DONE','status':'INDEPENDENT-PASS-WITH-SCOPE','gate_accepted':True,'review':'r.md'},
                   {'id':'SCOPED','status':'INDEPENDENT-PASS-WITH-SCOPE'},
                   {'id':'GOAL','status':'OPEN'}],
          'routes':{'R':{'goal':'GOAL','scope':'test','requires':{'all':['A',{'any':['B','DONE']}]}}}}
        (self.root/'old.md').unlink()
        (self.root/'PLAN.md').write_text('---\nactive: [A, B]\nreserve: []\n---\n')
        self.save()

    def tearDown(self):
        self.temp.cleanup()

    def save(self):
        (self.root/'docs/proof-graph.yaml').write_text(yaml.safe_dump(self.data))
        self.st = pc.State(self.root,self.root/'docs/proof-graph.yaml')

    def test_history_node_auto_load(self):
        self.assertEqual(self.st.get('OLD')['status'],'OPEN')
        self.assertEqual(self.st.origins['OLD'],self.base)
    def test_removed_evidence_resolves(self):
        text, ref = self.st.read('old.md')
        self.assertEqual((text,ref),('immutable evidence\n',self.base))

    def make_recent_archive(self):
        recent = {'nodes': [{'id': 'OLD', 'status': 'OPEN',
                             'statement': 'Newer archived statement'},
                            {'id': 'RECENT', 'status': 'OPEN'}]}
        (self.root/'docs/proof-graph.yaml').write_text(yaml.safe_dump(recent))
        (self.root/'old.md').write_text('newer evidence\n')
        self.run_git('add', 'docs/proof-graph.yaml', 'old.md')
        self.run_git('commit', '-qm', 'recent archive')
        commit = self.run_git('rev-parse', 'HEAD')
        (self.root/'old.md').unlink()
        self.data['metadata']['recent_archives'] = [
            {'commit': commit, 'path': 'docs/proof-graph.yaml'}]
        return commit

    def test_recent_archive_preserves_newer_node_and_old_fallback(self):
        commit = self.make_recent_archive()
        self.save()
        self.assertEqual(self.st.get('OLD')['statement'], 'Newer archived statement')
        self.assertEqual(self.st.origins['OLD'], commit)
        self.assertEqual(self.st.get('RECENT')['status'], 'OPEN')
        # File provenance remains canonical unless an exact file mapping changes it.
        self.assertEqual(self.st.read('old.md'), ('immutable evidence\n', self.base))

    def test_exact_file_archive_and_explicit_revision(self):
        commit = self.make_recent_archive()
        (self.root/'files.json').write_text(json.dumps({
            'archive_commit': commit, 'records': [{'path': 'old.md'}]}))
        self.data['metadata']['file_archive'] = {'commit': commit, 'manifest': 'files.json'}
        self.data['nodes'][0]['files'] = ['old.md']
        self.save()
        self.assertEqual(self.st.read('old.md'), ('newer evidence\n', commit))
        self.assertEqual(self.st.read('old.md', self.base), ('immutable evidence\n', self.base))
        self.assertIn(commit + ':old.md', self.st.working_set()['git_evidence'])
        (self.root/'old.md').write_text('working evidence\n')
        self.assertEqual(self.st.read('old.md'), ('working evidence\n', 'working-tree'))

    def test_file_archive_manifest_revision_must_match(self):
        commit = self.make_recent_archive()
        (self.root/'files.json').write_text(json.dumps({
            'archive_commit': self.base, 'records': [{'path': 'old.md'}]}))
        self.data['metadata']['file_archive'] = {'commit': commit, 'manifest': 'files.json'}
        with self.assertRaisesRegex(ValueError, 'commits disagree'):
            self.save()
    def test_and_or_minimal_sets(self):
        self.assertEqual(self.st.route('R')['minimal_open_sets'],[['A']])
    def test_or_does_not_require_all(self):
        self.assertEqual(set(self.st.options({'any':['A','B']})),{frozenset(['A']),frozenset(['B'])})
    def test_shared_obligation_deduplicated(self):
        self.assertEqual(self.st.options({'all':['A','A']}),[frozenset(['A'])])
    def test_status_alone_not_closure(self):
        self.assertEqual(self.st.options('SCOPED'),[frozenset(['SCOPED'])])
    def test_unknown_logic_not_success(self):
        self.assertEqual(self.st.options({'unknown':'scope'}),[frozenset(['UNKNOWN:scope'])])
    def test_dangling_not_success(self):
        with self.assertRaises(ValueError): self.st.options('ABSENT')
    def test_logical_cycle(self):
        self.st.nodes['A']['requires'] = 'B'
        self.st.nodes['B']['requires'] = 'A'
        with self.assertRaises(ValueError): self.st.options('A')
    def test_empty_and_rejected(self):
        with self.assertRaises(ValueError): self.st.options({'all':[]})
    def test_legacy_edges_not_inferred_logic(self):
        self.st.nodes['A']['depends_on']=['B']
        self.assertEqual(self.st.options('A'),[frozenset(['A'])])
    def test_serial_start_gate(self):
        self.st.nodes['B']['start_requires']=['A']
        self.assertFalse(self.st.ready()[1]['runnable'])
    def test_parallel_declared_independence(self):
        self.assertTrue(self.st.parallel()['pairs'][0]['parallel_by_declared_contract'])
    def test_output_overlap_not_parallel(self):
        self.st.nodes['B']['output']='research/a/nested'
        self.assertFalse(self.st.parallel()['pairs'][0]['parallel_by_declared_contract'])
    def test_duplicate_id_rejected(self):
        self.data['nodes'].append(dict(self.data['nodes'][0]))
        with self.assertRaises(ValueError): self.save()
    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError): pc.read_at(self.root,'../secret')
    def test_nonimmutable_ref_rejected(self):
        with self.assertRaises(ValueError): pc.read_at(self.root,'old.md','main')
    def test_validation(self):
        self.assertEqual(self.st.validate()['errors'],[])
    def test_no_terminal_certificate(self):
        self.assertFalse(self.st.route('R')['terminal_proof'])
    def test_scope_does_not_become_wall(self):
        self.assertEqual(self.st.ready()[1]['wall'],'unknown')

    def test_shared_dag_depth_keeps_shortest_access(self):
        self.st.nodes['A']['depends_on'] = ['B', 'MID']
        self.st.nodes['MID'] = {'id':'MID', 'depends_on':['B']}
        self.st.nodes['B']['depends_on'] = ['DONE']
        self.assertIn('DONE', self.st.closure(['A'], 2))
    def test_no_match_search_reports_zero(self):
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            rc = pc.main(['--repo', str(self.root), '--search', 'zzzz_never_matches'])
        self.assertEqual(rc, 0)
        self.assertEqual(yaml.safe_load(stream.getvalue())['matched'], 0)
    def test_pending_review_not_accepted(self):
        self.st.nodes['DONE']['review'] = 'pending'
        self.assertFalse(self.st.accepted('DONE'))
    def test_legacy_queue_format_fails_clearly(self):
        with self.assertRaises(ValueError): pc.parse_queue('# Old prose plan')
    def test_bad_queue_schema_rejected(self):
        with self.assertRaises(ValueError): pc.parse_queue('---\nactive: A\n---\n')
    def test_reserve_readiness_is_explicit(self):
        self.st.queue['active'] = ['A']
        self.st.queue['reserve'] = ['B']
        self.st.nodes['B']['start_requires'] = ['A']
        rows = self.st.ready(include_reserve=True)
        self.assertEqual(rows[1]['allocation'], 'reserve')
        self.assertFalse(rows[1]['runnable'])

if __name__ == '__main__': unittest.main()

"""Scheduling regressions use synthetic fixtures; live-bank tests assert invariants.

No test below verifies a mathematical theorem or treats a scoped result as
an unrestricted proof. The fixture is deliberately independent of live job
counts, lane ordering, and completion states.
"""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from lane_queue import LaneQueue, load_yaml, relative_path

LANES = ['W16', 'ROW8C_GEOMETRY', 'UFC', 'SOURCE_AUTOMORPHISM',
         'COVERING_GLOBAL', 'ROW8C_TOPOLOGY', 'B0', 'G14', 'OPEN_SURFACE',
         'VALUATIVE_DYNAMICS', 'NEWTON_LINK', 'POISSON', 'KALIMAN']
GATED = {'G14', 'B0', 'NEWTON_LINK', 'POISSON'}


class FixtureState:
    """Strict graph stub for scheduling only, not the production proof engine."""
    def __init__(self, root, policy, nodes):
        self.repo = root
        self.queue = {'execution': policy}
        self.nodes = nodes
    def get(self, key):
        if key not in self.nodes:
            raise ValueError('Unknown fixture node: ' + key)
        return self.nodes[key]
    def accepted(self, key):
        n = self.get(key)
        return bool(n.get('gate_accepted') and n.get('review')
                    and n.get('status') == 'INDEPENDENT-PASS-WITH-SCOPE')
    def compact(self, key):
        return self.get(key)


def write_yaml(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding='utf-8')


def make_fixture(root):
    nodes, paths = {}, {}
    for lane in LANES:
        goal = lane + '_GOAL'
        nodes[goal] = {'id': goal, 'status': 'OPEN', 'statement': 'Fixture only'}
        packages = []
        for p in range(7):
            jobs = {f'j{j}': {'task': f'Fixture {lane} package {p} job {j}: investigate its own named mathematical contract independently.',
                              'state': 'open'} for j in range(7)}
            pack = {'id': f'p{p}', 'target': 'Fixture target', 'consumer': goal,
                    'falsifier': 'Fixture falsifier', 'jobs': jobs}
            if lane in GATED and p == 6:
                gate = lane + '_INPUT'
                nodes[gate] = {'id': gate, 'status': 'OPEN', 'statement': 'Fixture gate'}
                pack.update(role='application', requires=[gate])
            packages.append(pack)
        data = {'id': lane, 'parents': [goal], 'goal': goal,
                'scope': 'Fixture scope', 'baseline': 'Fixture baseline',
                'boundary': 'Fixture boundary', 'packages': packages}
        if lane == 'KALIMAN':
            data['state'] = 'parked'
        path = 'docs/queue/' + lane.lower() + '.yaml'
        paths[lane] = path
        write_yaml(root / path, data)
    bank = {'version': 'fixture', 'evidence_ref': 'fixture-only',
            'output_prefix': 'research/lane-depth', 'contract': {'model': 'Luna'},
            'lanes': paths}
    write_yaml(root / 'docs/lane-queue.yaml', bank)
    policy = {'mode': 'lane-depth', 'bank': 'docs/lane-queue.yaml',
              'primary': 'W16', 'lane_order': LANES, 'model': 'Luna',
              'leads': 7, 'children_per_lead': 7}
    state = FixtureState(root, policy, nodes)
    return state, LaneQueue(state)


class QueuePolicyTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.st, self.q = make_fixture(self.root)
        self.first = next(iter(self.q.jobs))
    def tearDown(self):
        self.tmp.cleanup()
    def runtime(self, **kw):
        return {'observed': True, 'running': [], 'caps': {}, **kw}
    def primary_jobs(self):
        return [j for j in self.q.jobs.values() if j['lane'] == self.q.primary]
    def receipt(self):
        return {'residual': 'Named source residual', 'scope': 'same source',
                'sharpness_before': 'L2', 'sharpness_after': 'L3',
                'information_removed': 'Two mechanisms falsified',
                'alternatives_checked': ['other source mechanisms'],
                'reopen': 'New source invariant', 'review': 'review.md',
                'local_renewal_checked': True,
                'failed_mechanisms': [
                    {'mechanism': 'A', 'repair': 'A2', 'review': 'reviewA.md'},
                    {'mechanism': 'B', 'repair': 'B2', 'review': 'reviewB.md'}]}
    def exhaust(self, lid):
        self.q.lanes[lid].update(state='exhausted', exhaustion=self.receipt())
        for j in self.q.jobs.values():
            if j['lane'] == lid:
                j['state'] = 'blocked'
    def runtime_file(self, running=None, **kw):
        p = self.root / 'runtime.json'
        p.write_text(json.dumps({'observed_at': datetime.now(timezone.utc).isoformat(),
                                'running': running or [], **kw}))
        return p
    def test_fixture_counts_and_schema(self):
        c = self.q.validate()
        self.assertEqual((c['lanes'], c['packages'], c['jobs']), (13, 91, 637))
        self.assertEqual(c['errors'], [])
    def test_unique_owned_outputs(self):
        self.assertEqual(len({j['output'] for j in self.q.jobs.values()}), len(self.q.jobs))
    def test_primary_first_full_occupancy(self):
        d = self.q.dispatch()
        self.assertEqual(d['proposed_count'], 49)
        self.assertEqual({x['lane'] for x in d['proposed']}, {'W16'})
        self.assertEqual(set(Counter(x['lead'] for x in d['proposed']).values()), {7})
    def test_one_package_per_initial_lead(self):
        d = self.q.dispatch()
        for lead in {x['lead'] for x in d['proposed']}:
            self.assertEqual(len({x['package'] for x in d['proposed'] if x['lead'] == lead}), 1)
    def test_dry_run_is_not_observed_execution(self):
        d = self.q.dispatch()
        self.assertFalse(d['runtime_observed'])
        self.assertIsNone(d['observed_running'])
        self.assertEqual(d['agents_launched'], 0)
    def test_soft_spill_only_vacancies(self):
        for j in self.primary_jobs()[35:]:
            j['state'] = 'blocked'
        d = self.q.dispatch()
        self.assertEqual(Counter(x['lane'] for x in d['proposed']), {'W16': 35, 'ROW8C_GEOMETRY': 14})
        self.assertEqual(self.q.primary, 'W16')
    def test_running_preserved(self):
        r = self.runtime(running=[{'job': self.first, 'lead': 'actual', 'agent': 'a'}])
        d = self.q.dispatch(r)
        self.assertEqual(d['proposed_count'], 48)
        self.assertNotIn(self.first, {x['job'] for x in d['proposed']})
    def test_retired_inflight_still_occupies_slot(self):
        self.q.jobs[self.first]['state'] = 'retired'
        r = self.runtime(running=[{'job': self.first, 'lead': 'actual', 'agent': 'a'}])
        d = self.q.dispatch(r)
        self.assertEqual(d['proposed_count'], 48)
        self.assertNotIn(self.first, {x['job'] for x in d['proposed']})
    def test_legacy_running_consumes_slot(self):
        d = self.q.dispatch(self.runtime(running=[{'job': 'removed-positive-M', 'lead': 'old', 'agent': 'a'}]))
        self.assertEqual(d['proposed_count'], 48)
    def test_observed_cap(self):
        d = self.q.dispatch(self.runtime(caps={'leads': 3, 'children_per_lead': 2, 'children_total': 5}))
        self.assertEqual((d['proposed_count'], d['effective_child_ceiling']), (5, 5))
    def test_zero_capacity(self):
        self.assertEqual(self.q.dispatch(self.runtime(caps={'children_total': 0}))['proposed_count'], 0)
    def test_caps_above_target(self):
        d = self.q.dispatch(self.runtime(caps={'leads': 99, 'children_per_lead': 99, 'children_total': 999}))
        self.assertEqual(d['proposed_count'], 49)
    def test_overfull_runtime_never_cancelled(self):
        r = self.runtime(caps={'children_total': 1}, running=[{'job': 'old'+str(i), 'lead': 'l', 'agent': 'a'+str(i)} for i in range(2)])
        self.assertEqual(self.q.dispatch(r)['proposed_count'], 0)
    def test_application_gates(self):
        for lane in GATED:
            self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane'] == lane), 42)
    def test_scoped_pass_without_acceptance_stays_gated(self):
        self.st.nodes['G14_INPUT']['status'] = 'INDEPENDENT-PASS-WITH-SCOPE'
        self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane'] == 'G14'), 42)
    def test_scope_matched_acceptance_unlocks(self):
        self.st.nodes['G14_INPUT'].update(status='INDEPENDENT-PASS-WITH-SCOPE', gate_accepted=True, review='r.md')
        self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane'] == 'G14'), 49)
    def test_author_candidate_does_not_unlock(self):
        self.st.nodes['G14_INPUT'].update(status='AUTHOR-CANDIDATE', review='pending')
        self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane'] == 'G14'), 42)
    def test_parked_not_dispatchable(self):
        self.assertFalse(any(x['runnable'] for x in self.q.ready() if x['lane'] == 'KALIMAN'))
    def test_retired_done_and_blocked_not_dispatchable(self):
        for state in ('retired', 'done', 'blocked'):
            self.q.jobs[self.first]['state'] = state
            self.assertFalse(self.q.readiness(self.q.jobs[self.first])['runnable'])
    def test_done_negative_audit_cannot_release_blocked_consumer(self):
        ids = list(self.q.jobs)
        self.q.jobs[ids[0]].update(state='blocked', after=[ids[1]])
        self.q.jobs[ids[1]]['state'] = 'done'
        self.assertFalse(self.q.readiness(self.q.jobs[ids[0]])['runnable'])
    def test_initial_no_automatic_astra(self):
        self.assertFalse(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_one_lane_exhausted_no_astra(self):
        self.exhaust(self.q.primary)
        self.assertFalse(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_all_viable_lanes_exhausted_triggers(self):
        for lid, lane in self.q.lanes.items():
            if lane.get('state') != 'parked': self.exhaust(lid)
        self.assertTrue(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_no_runtime_no_automatic_astra(self):
        for lid, lane in self.q.lanes.items():
            if lane.get('state') != 'parked': self.exhaust(lid)
        self.assertFalse(self.q.health()['automatic_astra_replenishment'])
    def test_productive_work_defers_automatic_refill(self):
        for lid, lane in self.q.lanes.items():
            if lane.get('state') != 'parked': self.exhaust(lid)
        r = self.runtime(running=[{'job': 'old', 'lead': 'L', 'agent': 'a', 'productive': True}])
        self.assertFalse(self.q.health(r)['automatic_astra_replenishment'])
    def test_label_alone_is_not_exhaustion(self):
        self.q.lanes[self.q.primary].update(state='exhausted', exhaustion={'sharpness_after': 'L5'})
        self.assertTrue(self.q.validate()['errors'])
    def test_duplicate_failure_receipt_invalid(self):
        self.exhaust(self.q.primary)
        self.q.lanes[self.q.primary]['exhaustion']['failed_mechanisms'][1]['mechanism'] = 'A'
        self.assertTrue(self.q.validate()['errors'])
    def test_pending_failure_review_invalid(self):
        self.exhaust(self.q.primary)
        self.q.lanes[self.q.primary]['exhaustion']['failed_mechanisms'][1]['review'] = 'pending'
        self.assertTrue(self.q.validate()['errors'])
    def test_capsule_context_and_owned_output(self):
        c = self.q.capsule(self.first)
        self.assertEqual(c['package']['boundary'], 'Fixture boundary')
        self.assertTrue(c['current_graph_context'])
        self.assertTrue(c['job']['output'].endswith(self.first))
    def test_unknown_job(self):
        with self.assertRaises(ValueError): self.q.capsule('absent')
    def test_after_blocks_until_done(self):
        ids = list(self.q.jobs)
        self.q.jobs[ids[0]]['after'] = [ids[1]]
        self.assertFalse(self.q.readiness(self.q.jobs[ids[0]])['runnable'])
        self.q.jobs[ids[1]]['state'] = 'done'
        self.assertTrue(self.q.readiness(self.q.jobs[ids[0]])['runnable'])
    def test_after_cycle_rejected(self):
        ids = list(self.q.jobs)
        self.q.jobs[ids[0]]['after'] = [ids[1]]
        self.q.jobs[ids[1]]['after'] = [ids[0]]
        self.assertTrue(self.q.validate()['errors'])
    def test_duplicate_task_rejected(self):
        ids = list(self.q.jobs)
        self.q.jobs[ids[1]]['task'] = self.q.jobs[ids[0]]['task']
        self.assertTrue(self.q.validate()['errors'])
    def test_unknown_consumer_rejected(self):
        self.q.jobs[self.first]['_package']['consumer'] = 'MISSING'
        self.assertTrue(self.q.validate()['errors'])
    def test_path_escape_rejected(self):
        for path in ('../bad', '/tmp/bad', 'docs\\bad'):
            with self.assertRaises(ValueError): relative_path(self.root, path)
    def test_duplicate_yaml_rejected(self):
        p = self.root / 'duplicate.yaml'; p.write_text('a: 1\na: 2\n')
        with self.assertRaises(ValueError): load_yaml(p)
    def test_fresh_runtime(self):
        self.assertTrue(self.q.runtime(self.runtime_file())['observed'])
    def test_stale_runtime_rejected(self):
        p = self.runtime_file(observed_at=(datetime.now(timezone.utc)-timedelta(hours=1)).isoformat())
        with self.assertRaises(ValueError): self.q.runtime(p)
    def test_duplicate_runtime_job_rejected(self):
        row = {'job': 'x', 'lead': 'l', 'agent': 'a'}
        with self.assertRaises(ValueError): self.q.runtime(self.runtime_file([row, row]))
    def test_duplicate_runtime_agent_rejected(self):
        rows = [{'job': 'x', 'lead': 'l', 'agent': 'a'}, {'job': 'y', 'lead': 'l', 'agent': 'a'}]
        with self.assertRaises(ValueError): self.q.runtime(self.runtime_file(rows))
    def test_invalid_runtime_cap_rejected(self):
        for cap in (-1, True, '7'):
            with self.assertRaises(ValueError): self.q.runtime(self.runtime_file(caps={'children_total': cap}))
    def test_graph_allocations_do_not_overlap(self):
        a = self.q.graph_allocations()
        self.assertEqual(a['active'], self.q.lanes[self.q.primary]['parents'])
        self.assertFalse(set(a['active']) & set(a['reserve']))


class LiveBankTests(unittest.TestCase):
    """Full-checkout integration; counts/readiness deliberately track live data."""
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location('pc_live_queue_tests', ROOT/'scripts/proof_context.py')
        pc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pc)
        cls.pc = pc
    def setUp(self):
        self.state = self.pc.State(ROOT, ROOT/'docs/proof-graph.yaml')
        self.q = self.state.lane_queue
    def test_live_bank_schema(self):
        self.assertEqual(self.q.validate()['errors'], [])
    def test_minimum_concrete_bank_not_fixed_snapshot(self):
        for lane in self.q.lanes.values():
            self.assertGreaterEqual(len(lane['packages']), 7)
            for package in lane['packages']:
                self.assertGreaterEqual(len(package['jobs']), 7)
    def test_live_dispatch_only_ready_and_within_capacity(self):
        d = self.q.dispatch()
        ready = {x['id'] for x in self.q.ready() if x['runnable']}
        self.assertEqual(d['proposed_count'], min(49, len(ready)))
        self.assertTrue({x['job'] for x in d['proposed']} <= ready)
        self.assertEqual(d['agents_launched'], 0)
    def test_lane_order_and_primary_are_owned_by_plan(self):
        self.assertEqual(self.q.primary, self.q.policy['primary'])
        self.assertEqual(set(self.q.order), set(self.q.lanes))
        ranks = [self.q.order.index(x['lane']) for x in self.q.dispatch()['proposed']]
        self.assertEqual(ranks, sorted(ranks))
    def test_actual_job_references_including_job_level_gates(self):
        for j in self.q.jobs.values():
            for ref in self.q.gates(j) + j.get('covered_by', []):
                self.state.get(ref)
    def test_public_dispatch_matches_live_queue(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = self.pc.main(['--repo', str(ROOT), '--dispatch'])
        self.assertEqual(rc, 0)
        self.assertEqual(yaml.safe_load(out.getvalue())['proposed_count'], self.q.dispatch()['proposed_count'])


if __name__ == '__main__':
    unittest.main()

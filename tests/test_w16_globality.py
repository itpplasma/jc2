"""Admission and runtime tests; these certify no mathematical claim."""
import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import tempfile
import unittest
import yaml

sys.path.insert(0, str(Path(__file__).parents[1] / 'scripts'))
from lane_queue import LaneQueue

ROOT = Path(__file__).parents[1]


class State:
    def __init__(self, repo, nodes):
        self.repo = repo
        self.nodes = nodes
        self.queue = {'execution': {'bank': 'docs/lane-queue.yaml', 'model': 'Luna',
                                    'leads': 7, 'workers_per_lead': 7}}

    def get(self, key):
        if key not in self.nodes:
            raise ValueError('Unknown node ' + key)
        return self.nodes[key]

    def accepted(self, key):
        return False

    def compact(self, key):
        return self.get(key)


def write(root, path, data):
    p = root / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(yaml.safe_dump(data, sort_keys=False))


def fixture(root):
    """Real global capsules plus minimal old-owner records, not a live repo."""
    data = yaml.safe_load((ROOT / 'docs/queue/w16-global.yaml').read_text())
    write(root, 'docs/queue/w16-global.yaml', data)
    nodes = {key: {'id': key, 'status': 'OPEN'} for key in
             data['parents'] + [data['goal']] + [x for p in data['packages'] for x in p['inputs']]}
    old_jobs = {}
    for p in data['packages']:
        for j in p['jobs'].values():
            for owner in j.get('wait_for_runtime', []):
                lid, package, short = owner.split('/')
                assert lid == 'W16_BRIDGES' and package == 'global-constant-field-adapters'
                old_jobs[short] = {'state': 'open', 'task':
                    'Preserve the frozen existing worker ' + short + ' and its original source-scoped mathematical result.'}
    old = {'id': 'W16_BRIDGES', 'state': 'available', 'goal': data['goal'],
           'parents': data['parents'], 'scope': 'Original evidence', 'baseline': 'frozen',
           'boundary': 'No promotion', 'packages': [{'id': 'global-constant-field-adapters',
           'consumer': 'W16_SCOPE_ASSEMBLY', 'target': 'Original target',
           'falsifier': 'Original scope', 'jobs': old_jobs}]}
    write(root, 'docs/queue/w16-bridges.yaml', old)
    write(root, 'docs/lane-queue.yaml', {'output_prefix': 'research/jobs',
          'leverage_prior': {'W16_INTEGRALITY': 5, 'W16_SCOPE_ASSEMBLY': 5},
          'lanes': {'W16_GLOBAL': 'docs/queue/w16-global.yaml',
                    'W16_BRIDGES': 'docs/queue/w16-bridges.yaml'}})
    return LaneQueue(State(root, nodes))


class GlobalityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.q = fixture(self.root)
        self.key = 'W16_GLOBAL/ramified/well-founded-source-reduction'
        self.job = self.q.jobs[self.key]
        self.old = 'W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage'

    def tearDown(self):
        self.tmp.cleanup()

    def test_real_capsules_validate(self):
        self.assertEqual(self.q.validate()['errors'], [])

    def test_old_profiles_are_not_dispatched(self):
        self.assertIn('globality:lemma-library', self.q.readiness(self.q.jobs[self.old])['blocked_by'])
        self.assertTrue(all(x['lane'] == 'W16_GLOBAL' for x in self.q.dispatch()['proposed']))

    def test_case_review_bonus_does_not_bypass_gate(self):
        j = self.q.jobs[self.old]
        j.update(candidate='huge-proof.md', review_policy='fresh')
        self.assertFalse(self.q.readiness(j)['runnable'])

    def test_complete_global_bundles_and_no_padding(self):
        # This fixture imports live capsules. Completed jobs can legitimately
        # reduce available bundles; the invariant is coherence, not an old count.
        eligible = {}
        for job in self.q.jobs.values():
            consumer = self.q.consumer(job)
            if self.q.readiness(job)['runnable'] and self.q.priors[consumer] > 0:
                key = (consumer, self.q.globality.target(job))
                eligible[key] = eligible.get(key, 0) + 1
        size = self.q.workers_per_lead
        expected = min(self.q.leads, sum(n // size for n in eligible.values())) * size
        d = self.q.dispatch()
        self.assertEqual(d['proposed_count'], expected)
        self.assertEqual(d['unfilled_workers'], self.q.leads * size - expected)
        self.assertEqual(d['needs_replenishment'], expected < self.q.leads * size)
        self.assertEqual(len({p['job'] for p in d['proposed']}), expected)
        for lead in d['leaders']:
            rows = [p for p in d['proposed'] if p['lead'] == lead['lead']]
            self.assertEqual(len(rows), size)
            self.assertEqual(len({(p['consumer'], p['universal_target']) for p in rows}), 1)
            self.assertTrue(all(self.q.readiness(self.q.jobs[p['job']])['runnable'] for p in rows))
        self.assertEqual(d['agents_launched'], 0)

    def test_leads_have_one_target_and_consumer(self):
        d = self.q.dispatch()
        for lead in d['leaders']:
            rows = [x for x in d['proposed'] if x['lead'] == lead['lead']]
            self.assertEqual(len({x['universal_target'] for x in rows}), 1)
            self.assertEqual(len({x['consumer'] for x in rows}), 1)

    def test_incomplete_targets_cannot_be_mixed_to_fill_seven(self):
        for j in self.q.jobs.values():
            j['state'] = 'blocked'
        for target, count in [('boundary', 4), ('algebra', 3)]:
            rows = [j for j in self.q.jobs.values() if j['package'] == target][:count]
            for j in rows:
                j['state'] = 'open'
        self.assertEqual(self.q.dispatch()['proposed_count'], 0)

    def test_missing_contract_is_held(self):
        del self.job['globality']
        self.assertFalse(self.q.readiness(self.job)['runnable'])

    def test_unknown_target_rejected(self):
        self.job['_package']['universal_target'] = 'U4'
        self.assertFalse(self.q.readiness(self.job)['runnable'])
        self.assertTrue(self.q.validate()['errors'])

    def test_bad_target_type_rejected(self):
        self.job['_package']['universal_target'] = {}
        self.assertFalse(self.q.readiness(self.job)['runnable'])

    def test_contract_cannot_smuggle_priority(self):
        self.job['globality']['priority'] = 9
        self.assertTrue(self.q.validate()['errors'])

    def test_empty_gain_rejected(self):
        self.job['globality']['gain'] = 'More cases'
        self.assertFalse(self.q.readiness(self.job)['runnable'])

    def test_unknown_kind_rejected(self):
        self.job['globality']['kind'] = 'case-enumeration'
        self.assertTrue(self.q.validate()['errors'])

    def test_review_needs_frozen_candidate_path(self):
        j = self.q.jobs['W16_GLOBAL/algebra/full-algebra-interface-review']
        del j['candidate']
        self.assertFalse(self.q.readiness(j)['runnable'])

    def test_falsifier_needs_named_theorem(self):
        j = self.q.jobs['W16_GLOBAL/ramified/reduction-hostile-test']
        j['tests_claim'] = 'missing'
        self.assertFalse(self.q.readiness(j)['runnable'])

    def test_falsifier_cannot_target_itself(self):
        j = self.q.jobs['W16_GLOBAL/ramified/reduction-hostile-test']
        j['tests_claim'] = j['id']
        self.assertFalse(self.q.readiness(j)['runnable'])

    def test_falsifier_cannot_target_another_falsifier(self):
        j = self.q.jobs['W16_GLOBAL/ramified/reduction-hostile-test']
        j['tests_claim'] = 'W16_GLOBAL/boundary/budget-hostile-test'
        self.assertFalse(self.q.readiness(j)['runnable'])

    def test_falsifier_has_no_descendants(self):
        self.job['after'] = ['W16_GLOBAL/ramified/reduction-hostile-test']
        self.assertTrue(any('descendants' in x for x in self.q.validate()['errors']))

    def test_falsifier_cannot_become_a_runtime_prerequisite(self):
        self.job['wait_for_runtime'] = ['W16_GLOBAL/ramified/reduction-hostile-test']
        self.assertTrue(any('descendants' in x for x in self.q.validate()['errors']))

    def test_unknown_runtime_owner_rejected(self):
        self.job['wait_for_runtime'] = ['missing']
        self.assertTrue(self.q.validate()['errors'])

    def test_preserve_running_old_job_without_refill(self):
        runtime = {'observed': True, 'running': [{'job': self.old, 'lead': 'existing', 'agent': 'worker'}], 'caps': {}}
        d = self.q.dispatch(runtime)
        lead = next(x for x in d['leaders'] if x['lead'] == 'existing')
        self.assertEqual(lead['running'], 1)
        self.assertEqual(lead['proposed'], 0)
        self.assertTrue(lead['draining_frozen_work'])
        self.assertEqual(self.q.jobs[self.old]['state'], 'open')

    def test_runtime_owner_prevents_duplicate_global_assignment(self):
        runtime = {'observed': True, 'running': [{'job': self.old, 'lead': 'existing', 'agent': 'worker'}], 'caps': {}}
        d = self.q.dispatch(runtime)
        self.assertEqual(d['runtime_waits'][self.key], [self.old])
        self.assertNotIn(self.key, {x['job'] for x in d['proposed']})

    def test_running_global_lead_stays_in_target(self):
        keys = [k for k, j in self.q.jobs.items() if j['package'] == 'boundary']
        runtime = {'observed': True, 'running': [{'job': k, 'lead': 'existing', 'agent': str(i)} for i, k in enumerate(keys[:6])], 'caps': {}}
        d = self.q.dispatch(runtime)
        added = [x for x in d['proposed'] if x['lead'] == 'existing']
        self.assertEqual(len(added), 1)
        self.assertEqual(added[0]['universal_target'], 'U2')

    def test_runtime_total_cap_preserved(self):
        keys = [k for k, j in self.q.jobs.items() if j['package'] == 'boundary']
        runtime = {'observed': True, 'running': [{'job': k, 'lead': 'existing', 'agent': str(i)} for i, k in enumerate(keys[:6])], 'caps': {'workers_total': 6}}
        self.assertEqual(self.q.dispatch(runtime)['proposed_count'], 0)

    def test_mixed_target_runtime_rejected(self):
        keys = ['W16_GLOBAL/boundary/source-degree-upper-bound', 'W16_GLOBAL/algebra/source-preserving-character']
        p = self.root / 'runtime.json'
        p.write_text(json.dumps({'observed_at': datetime.now(timezone.utc).isoformat(), 'running':
            [{'job': k, 'lead': 'same', 'agent': str(i)} for i, k in enumerate(keys)]}))
        self.assertRaises(ValueError, self.q.runtime, p)

    def test_status_has_only_three_candidate_targets(self):
        before = copy.deepcopy(self.q.state.nodes)
        f = self.q.health()['universal_frontier']
        self.assertEqual(set(f['targets']), {'U1', 'U2', 'U3'})
        self.assertIn('candidate OR', f['relation'])
        self.assertEqual(f['proof_status_source'], 'docs/proof-graph.yaml')
        self.assertEqual(self.q.state.nodes, before)

    def test_held_job_capsule_is_still_resolvable(self):
        cap = self.q.capsule(self.old)
        self.assertFalse(cap['readiness']['runnable'])
        self.assertIn('frozen', cap['instruction'])


if __name__ == '__main__':
    unittest.main()

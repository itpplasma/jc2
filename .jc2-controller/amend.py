"""Controller corrections after the first isolated validation run.

Do not change theorem statuses. Make admission enforce readiness as well as
validation, remove a hard-coded current-campaign count from a regression, and
keep terminal composition open to any accepted closing route.
"""
from pathlib import Path

def replace_once(path, old, new):
    p=Path(path); text=p.read_text()
    assert text.count(old)==1,(path,old)
    p.write_text(text.replace(old,new,1))

replace_once('research/controller-20261003/implement_strategy.py',
    "    for key in ['trace-form-extension','whole-plane-extension-class']:",
    "    globaljobs['terminal-composition'].pop('requires',None)\n"
    "    globaljobs['terminal-composition'].update(state='blocked',note='Release only after an independently accepted closing law and its exact adapter from ANY of the three candidate routes; no compulsory upper-law or descent prerequisite for another closing route.')\n"
    "    for key in ['trace-form-extension','whole-plane-extension-class']:")

replace_once('research/controller-20261003/implement_strategy.py',
    "    write('scripts/lane_queue.py',scheduler)",
    "    scheduler=exactly_once(scheduler,'        why = self.globality.problems(job)', '        why = self.globality.problems(job)\\n        from structural_admission import problems as structural_problems\\n        why += structural_problems(self, job)')\n"
    "    write('scripts/lane_queue.py',scheduler)")

Path('scripts/structural_admission.py').write_text('''"""Structural admission for new B0 work; declarations are not proof certificates."""
from __future__ import annotations
FIELDS = {'kind', 'claim', 'quantifiers', 'gain', 'failure'}
KINDS = {'theorem', 'review', 'falsifier'}

def problems(queue, job, key=None):
    """Return per-job admission failures for both readiness and validation."""
    if (job.get('lane') != 'B0' or queue.consumer(job) != 'B0_NEW_GLOBAL_INPUT'
            or job.get('state', 'open') not in {'open', 'narrowed'}):
        return []
    key = key or job.get('id', '<unidentified B0 job>')
    contract = job.get('structural_contract')
    if not isinstance(contract, dict) or set(contract) != FIELDS:
        return [key + ': B0 work needs an exact structural_contract']
    errors=[]
    kind=contract['kind']
    if not isinstance(kind,str) or kind not in KINDS:
        errors.append(key + ': invalid structural kind')
    for name in FIELDS - {'kind'}:
        if not isinstance(contract[name], str) or not contract[name].strip():
            errors.append(key + ': empty structural ' + name)
    if kind == 'review' and not job.get('candidate'):
        errors.append(key + ': review needs an exact candidate path')
    if kind == 'falsifier':
        target_id=job.get('tests_claim')
        target=queue.jobs.get(target_id) if isinstance(target_id,str) else None
        if (not target or target.get('structural_contract', {}).get('kind') != 'theorem'
                or queue.consumer(target) != queue.consumer(job)):
            errors.append(key + ': finite probe must test a theorem in the same consumer')
    for dep in job.get('after', []):
        parent = queue.jobs.get(dep, {})
        if (kind == 'falsifier' and
                parent.get('structural_contract', {}).get('kind') == 'falsifier'):
            errors.append(key + ': a finite probe may not spawn another finite probe')
    return errors

def validate_b0(queue):
    return [error for key,job in queue.jobs.items() for error in problems(queue,job,key)]
''')

p=Path('tests/test_structural_admission.py')
s=p.read_text()
marker="if __name__ == '__main__': unittest.main()"
assert s.count(marker)==1
s=s.replace(marker,'''class StructuralReadinessTests(unittest.TestCase):
    def ready(self,job):
        from lane_queue import LaneQueue
        job=dict(job,id='B0/test/job',package='test',output='research/jobs/B0/test/job',_lane={'state':'available'},_package={'consumer':'B0_NEW_GLOBAL_INPUT'})
        queue=q({job['id']:job})
        queue.globality=SimpleNamespace(problems=lambda _: [])
        queue.gates=lambda _: []
        queue.state=SimpleNamespace(accepted=lambda _: False)
        return LaneQueue.readiness(queue,job)
    def test_missing_contract_blocks_actual_readiness(self):
        self.assertFalse(self.ready({'lane':'B0','state':'open'})['runnable'])
    def test_valid_contract_is_ready(self):
        self.assertTrue(self.ready(j())['runnable'])
    def test_unfrozen_review_blocks_actual_readiness(self):
        self.assertFalse(self.ready(j('review'))['runnable'])
    def test_unattached_probe_blocks_actual_readiness(self):
        self.assertFalse(self.ready(j('falsifier',tests_claim='absent'))['runnable'])
    def test_malformed_kind_is_a_validation_error(self):
        job=j(); job['structural_contract']['kind']={}
        self.assertTrue(validate_b0(q({'a':job})))

if __name__ == '__main__': unittest.main()
''')
p.write_text(s)

replace_once('tests/test_w16_globality.py', '''    def test_twenty_one_global_jobs_and_no_padding(self):
        d = self.q.dispatch()
        self.assertEqual(d['proposed_count'], 21)
        self.assertEqual(d['allocation_by_universal_target'], {'U3': 7, 'U1': 7, 'U2': 7})
        self.assertEqual(d['unfilled_workers'], 28)
        self.assertTrue(d['needs_replenishment'])
        self.assertEqual(d['agents_launched'], 0)
''', '''    def test_complete_global_bundles_and_no_padding(self):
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
''')
print('Applied readiness, alternative-terminal, and campaign-independent regression repairs')

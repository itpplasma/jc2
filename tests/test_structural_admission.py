"""Declaration tests, not mathematical certification."""
import sys
from pathlib import Path
from types import SimpleNamespace
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from structural_admission import validate_b0

def j(kind='theorem', **extra):
    out = {'lane':'B0','state':'open','structural_contract':dict(
        kind=kind, claim='A specified claim', quantifiers='All original sources',
        gain='A named missing implication', failure='A stated countercontrol')}
    out.update(extra); return out

def q(jobs):
    return SimpleNamespace(jobs=jobs, consumer=lambda job: job.get('consumer','B0_NEW_GLOBAL_INPUT'))

class StructuralAdmissionTests(unittest.TestCase):
    def test_theorem(self): self.assertEqual(validate_b0(q({'a':j()})), [])
    def test_library(self): self.assertEqual(validate_b0(q({'a':{'lane':'B0','state':'done'}})), [])
    def test_uncontracted(self): self.assertTrue(validate_b0(q({'a':{'lane':'B0','state':'open'}})))
    def test_review_missing_candidate(self): self.assertTrue(validate_b0(q({'a':j('review')})))
    def test_review_candidate(self): self.assertEqual(validate_b0(q({'a':j('review',candidate='proof.md')})), [])
    def test_probe_named_theorem(self): self.assertEqual(validate_b0(q({'a':j(),'b':j('falsifier',tests_claim='a')})), [])
    def test_probe_missing(self): self.assertTrue(validate_b0(q({'a':j('falsifier',tests_claim='none')})))
    def test_probe_parent(self): self.assertTrue(validate_b0(q({'a':j(),'b':j('falsifier',tests_claim='a'),'c':j('falsifier',tests_claim='a',after=['b'])})))
    def test_probe_wrong_consumer(self): self.assertTrue(validate_b0(q({'a':j(consumer='other'),'b':j('falsifier',tests_claim='a')})))
    def test_extra_contract(self):
        job=j(); job['structural_contract']['score']=5
        self.assertTrue(validate_b0(q({'a':job})))
    def test_empty_quantifier(self):
        job=j(); job['structural_contract']['quantifiers']=''
        self.assertTrue(validate_b0(q({'a':job})))
    def test_other_lane(self): self.assertEqual(validate_b0(q({'a':{'lane':'UFC','state':'open'}})), [])

class StructuralReadinessTests(unittest.TestCase):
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

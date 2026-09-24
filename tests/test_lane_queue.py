"""Execution tests use isolated graph fixtures, never claim mathematical verification."""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import yaml

ROOT = Path(__file__).parents[1]
SPEC = importlib.util.spec_from_file_location('pc_execution_tests', ROOT/'scripts/proof_context.py')
pc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pc)
from lane_queue import LaneQueue, load_yaml, relative_path


class LaneTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copytree(ROOT/'docs/queue', self.root/'docs/queue')
        shutil.copy(ROOT/'docs/lane-queue.yaml', self.root/'docs/lane-queue.yaml')
        shutil.copy(ROOT/'PLAN.md', self.root/'PLAN.md')
        refs = set()
        for f in (self.root/'docs/queue').glob('*.yaml'):
            x = load_yaml(f); refs.update(x['parents']); refs.add(x['goal'])
            for p in x['packages']:
                refs.add(p['consumer']); refs.update(p.get('requires', [])); refs.update(p.get('inputs', []))
        data = {'nodes': [{'id': x, 'status':'OPEN', 'statement':'Fixture only: '+x} for x in sorted(refs)], 'routes':{}}
        (self.root/'docs/proof-graph.yaml').write_text(yaml.safe_dump(data))
        self.st = pc.State(self.root, self.root/'docs/proof-graph.yaml')
        self.q = self.st.lane_queue
        self.first = next(iter(self.q.jobs))

    def tearDown(self): self.tmp.cleanup()
    def primary_jobs(self): return [j for j in self.q.jobs.values() if j['lane']==self.q.primary]
    def runtime(self, **kw): return {'observed':True,'running':[],'caps':{},**kw}
    def receipt(self):
        return {'residual':'Named unsolved source residual','scope':'same original source',
          'sharpness_before':'L2','sharpness_after':'L3','information_removed':'Two exact mechanisms ruled out',
          'alternatives_checked':['all admitted siblings'],'reopen':'New source invariant',
          'review':'review.md','local_renewal_checked':True,
          'failed_mechanisms':[{'mechanism':'A','repair':'A2','review':'reviewA.md'},
                               {'mechanism':'B','repair':'B2','review':'reviewB.md'}]}
    def exhaust(self, lid):
        self.q.lanes[lid].update(state='exhausted',exhaustion=self.receipt())
        for j in self.q.jobs.values():
            if j['lane']==lid: j['state']='blocked'

    def test_bank_counts(self):
        self.assertEqual((len(self.q.lanes),len(self.q.jobs)),(13,637))
        self.assertEqual(self.q.validate()['packages'],91)
    def test_every_lane_seven_by_seven(self):
        for l in self.q.lanes.values():
            self.assertEqual(len(l['packages']),7)
            self.assertTrue(all(len(p['jobs'])==7 for p in l['packages']))
    def test_schema(self): self.assertEqual(self.q.validate()['errors'],[])
    def test_unique_outputs(self): self.assertEqual(len({j['output'] for j in self.q.jobs.values()}),637)
    def test_primary_first_49(self):
        d=self.q.dispatch(); self.assertEqual(d['proposed_count'],49)
        self.assertEqual({x['lane'] for x in d['proposed']},{'ROW8C_GEOMETRY'})
        self.assertEqual(set(Counter(x['lead'] for x in d['proposed']).values()),{7})
    def test_one_package_per_initial_lead(self):
        d=self.q.dispatch()
        for lead in {x['lead'] for x in d['proposed']}:
            self.assertEqual(len({x['package'] for x in d['proposed'] if x['lead']==lead}),1)
    def test_dry_run_not_observed(self):
        d=self.q.dispatch(); self.assertFalse(d['runtime_observed']); self.assertIsNone(d['observed_running'])
        self.assertEqual(d['agents_launched'],0)
    def test_soft_spill_only_vacancies(self):
        for j in self.primary_jobs()[35:]: j['state']='blocked'
        d=self.q.dispatch(); self.assertEqual(d['proposed_count'],49)
        self.assertEqual(Counter(x['lane'] for x in d['proposed']),{'ROW8C_GEOMETRY':35,'W16':14})
        self.assertEqual(self.q.primary,'ROW8C_GEOMETRY')
    def test_running_preserved(self):
        r=self.runtime(running=[{'job':self.first,'lead':'actual','agent':'a'}])
        d=self.q.dispatch(r); self.assertEqual(d['proposed_count'],48)
        self.assertNotIn(self.first,{x['job'] for x in d['proposed']})
    def test_legacy_running_consumes_slot(self):
        d=self.q.dispatch(self.runtime(running=[{'job':'legacy-packet','lead':'legacy-lead','agent':'a'}]))
        self.assertEqual(d['proposed_count'],48)
    def test_observed_cap(self):
        d=self.q.dispatch(self.runtime(caps={'leads':3,'children_per_lead':2,'children_total':5}))
        self.assertEqual(d['proposed_count'],5); self.assertEqual(d['effective_child_ceiling'],5)
    def test_zero_capacity(self): self.assertEqual(self.q.dispatch(self.runtime(caps={'children_total':0}))['proposed_count'],0)
    def test_caps_above_target(self):
        self.assertEqual(self.q.dispatch(self.runtime(caps={'leads':99,'children_per_lead':99,'children_total':999}))['proposed_count'],49)
    def test_overfull_running_not_cancelled(self):
        r=self.runtime(caps={'children_total':1},running=[{'job':'old'+str(i),'lead':'l','agent':'a'+str(i)} for i in range(2)])
        self.assertEqual(self.q.dispatch(r)['proposed_count'],0)
    def test_g14_application_gated(self):
        rows=[x for x in self.q.ready() if x['lane']=='G14']; self.assertEqual(sum(x['runnable'] for x in rows),42)
    def test_b0_application_gated(self):
        rows=[x for x in self.q.ready() if x['lane']=='B0']; self.assertEqual(sum(x['runnable'] for x in rows),42)
    def test_newton_application_gated(self):
        rows=[x for x in self.q.ready() if x['lane']=='NEWTON_LINK']; self.assertEqual(sum(x['runnable'] for x in rows),42)
    def test_poisson_application_gated(self):
        rows=[x for x in self.q.ready() if x['lane']=='POISSON']; self.assertEqual(sum(x['runnable'] for x in rows),42)
    def test_scoped_pass_not_gate(self):
        self.st.nodes['G14_GLOBAL_INPUT']['status']='INDEPENDENT-PASS-WITH-SCOPE'
        self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane']=='G14'),42)
    def test_exact_accepted_gate_unlocks(self):
        self.st.nodes['G14_GLOBAL_INPUT'].update(status='INDEPENDENT-PASS-WITH-SCOPE',gate_accepted=True,review='r.md')
        self.assertEqual(sum(x['runnable'] for x in self.q.ready() if x['lane']=='G14'),49)
    def test_parked_not_dispatchable(self):
        self.assertFalse(any(x['runnable'] for x in self.q.ready() if x['lane']=='KALIMAN'))
    def test_initial_health_ready_count(self): self.assertEqual(sum(x['runnable'] for x in self.q.ready()),560)
    def test_initial_health_no_astra(self): self.assertFalse(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_one_lane_exhausted_no_astra(self):
        self.exhaust(self.q.primary); self.assertFalse(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_all_lanes_exhausted_triggers(self):
        for lid,l in self.q.lanes.items():
            if l.get('state')!='parked': self.exhaust(lid)
        self.assertTrue(self.q.health(self.runtime())['automatic_astra_replenishment'])
    def test_no_runtime_no_automatic_astra(self):
        for lid,l in self.q.lanes.items():
            if l.get('state')!='parked': self.exhaust(lid)
        self.assertFalse(self.q.health()['automatic_astra_replenishment'])
    def test_productive_running_defers_astra(self):
        for lid,l in self.q.lanes.items():
            if l.get('state')!='parked': self.exhaust(lid)
        r=self.runtime(running=[{'job':'legacy','lead':'L','agent':'a','productive':True}])
        self.assertFalse(self.q.health(r)['automatic_astra_replenishment'])
    def test_label_alone_not_exhaustion(self):
        self.q.lanes[self.q.primary].update(state='exhausted',exhaustion={'sharpness_after':'L5'})
        self.assertTrue(self.q.validate()['errors'])
    def test_duplicate_failures_invalid(self):
        self.exhaust(self.q.primary); r=self.q.lanes[self.q.primary]['exhaustion'];r['failed_mechanisms'][1]['mechanism']='A'
        self.assertTrue(self.q.validate()['errors'])
    def test_pending_failure_review_invalid(self):
        self.exhaust(self.q.primary);self.q.lanes[self.q.primary]['exhaustion']['failed_mechanisms'][1]['review']='pending'
        self.assertTrue(self.q.validate()['errors'])
    def test_capsule_inherits_boundary(self):
        c=self.q.capsule(self.first);self.assertEqual(c['package']['boundary'],self.q.lanes[self.q.primary]['boundary'])
    def test_capsule_has_current_graph(self):
        self.assertTrue(self.q.capsule(self.first)['current_graph_context'])
    def test_capsule_output_owned(self): self.assertTrue(self.q.capsule(self.first)['job']['output'].endswith(self.first))
    def test_unknown_job(self):
        with self.assertRaises(ValueError): self.q.capsule('absent')
    def test_after_blocks(self):
        ids=list(self.q.jobs);self.q.jobs[ids[0]]['after']=[ids[1]]
        self.assertFalse(self.q.readiness(self.q.jobs[ids[0]])['runnable'])
        self.q.jobs[ids[1]]['state']='done'
        self.assertTrue(self.q.readiness(self.q.jobs[ids[0]])['runnable'])
    def test_after_cycle_rejected(self):
        ids=list(self.q.jobs);self.q.jobs[ids[0]]['after']=[ids[1]];self.q.jobs[ids[1]]['after']=[ids[0]]
        self.assertTrue(self.q.validate()['errors'])
    def test_duplicate_task_rejected(self):
        ids=list(self.q.jobs);self.q.jobs[ids[1]]['task']=self.q.jobs[ids[0]]['task'];self.assertTrue(self.q.validate()['errors'])
    def test_missing_consumer_rejected(self):
        self.q.jobs[self.first]['_package']['consumer']='MISSING';self.assertTrue(self.q.validate()['errors'])
    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError): relative_path(self.root,'../bad')
    def test_duplicate_yaml_rejected(self):
        p=self.root/'duplicate.yaml';p.write_text('a: 1\na: 2\n')
        with self.assertRaises(ValueError): load_yaml(p)
    def test_fresh_runtime(self):
        p=self.root/'runtime.json';p.write_text(json.dumps({'observed_at':datetime.now(timezone.utc).isoformat(),'running':[]}))
        self.assertTrue(self.q.runtime(p)['observed'])
    def test_stale_runtime_rejected(self):
        p=self.root/'runtime.json';p.write_text(json.dumps({'observed_at':(datetime.now(timezone.utc)-timedelta(hours=1)).isoformat(),'running':[]}))
        with self.assertRaises(ValueError): self.q.runtime(p)
    def test_duplicate_runtime_job_rejected(self):
        row={'job':'x','lead':'l','agent':'a'};p=self.root/'runtime.json'
        p.write_text(json.dumps({'observed_at':datetime.now(timezone.utc).isoformat(),'running':[row,row]}))
        with self.assertRaises(ValueError): self.q.runtime(p)
    def test_derived_allocation(self):
        self.assertEqual(self.st.queue['active'],self.q.lanes[self.q.primary]['parents'])
        self.assertEqual(set(self.st.queue['active']) & set(self.st.queue['reserve']),set())
    def test_state_validation_includes_queue(self): self.assertEqual(self.st.validate()['execution_queue']['jobs'],637)
    def test_public_dispatch(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): rc=pc.main(['--repo',str(self.root),'--dispatch'])
        self.assertEqual(rc,0); self.assertEqual(yaml.safe_load(out.getvalue())['proposed_count'],49)
    def test_public_job(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out): rc=pc.main(['--repo',str(self.root),'--job',self.first])
        self.assertEqual(rc,0);self.assertEqual(yaml.safe_load(out.getvalue())['job']['id'],self.first)
    def test_public_map_unchanged(self):
        self.st.nodes['X']={'id':'X','status':'OPEN','requires':{'any':['INVERSE_THEOREM','EXACT_COUNTEREXAMPLE']}}
        self.assertIn('OR',self.st.proof_map('X'))

if __name__=='__main__': unittest.main()

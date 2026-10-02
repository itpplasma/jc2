import json, sys, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path
import yaml
sys.path.insert(0,str(Path(__file__).parents[1]/'scripts'))
from lane_queue import LaneQueue
class State:
 def __init__(self,root,policy,nodes):self.repo=root;self.queue={'execution':policy};self.nodes=nodes
 def get(self,k):
  if k not in self.nodes:raise ValueError('Unknown '+k)
  return self.nodes[k]
 def accepted(self,k):
  n=self.get(k);return bool(n.get('gate_accepted') and n.get('review') and n.get('status')=='INDEPENDENT-PASS-WITH-SCOPE')
 def compact(self,k):return self.get(k)
def write(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(yaml.safe_dump(d,sort_keys=False))
def fixture(root):
 nodes={};paths={};priors={};
 for n,prior in [('A',5),('B',4),('C',3),('D',2),('E',2),('F',1),('G',1),('H',1)]:
  c=n+'_C';g=n+'_G';nodes[c]={'id':c,'status':'OPEN'};nodes[g]={'id':g,'status':'OPEN'};priors[c]=prior
  jobs={f'j{i}':{'task':f'Investigate consumer {c} exact source mechanism {i} and return a scoped mathematical result.'} for i in range(14)}
  if n=='A':jobs['j0'].update(candidate='c.md',review_policy='fresh')
  data={'id':n,'parents':[c],'goal':g,'scope':'s','baseline':'b','boundary':'b','packages':[{'id':'p0','target':'t','consumer':c,'falsifier':'f','jobs':jobs}]}
  paths[n]=f'docs/queue/{n}.yaml';write(root/paths[n],data)
 write(root/'docs/lane-queue.yaml',{'output_prefix':'research/jobs','leverage_prior':priors,'lanes':paths})
 policy={'bank':'docs/lane-queue.yaml','model':'Luna','leads':7,'workers_per_lead':7};return State(root,policy,nodes),priors
class T(unittest.TestCase):
 def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.st,self.priors=fixture(self.root);self.q=LaneQueue(self.st)
 def tearDown(self):self.tmp.cleanup()
 def test_valid(self):self.assertEqual(self.q.validate()['errors'],[])
 def test_sol_dispatch(self):
  self.q.policy['model']='Sol';self.assertEqual(self.q.validate()['errors'],[])
  d=self.q.dispatch();self.assertTrue(all(x['model']=='Sol' and x['lead'].startswith('sol-lead-') for x in d['proposed']))
 def test_parked_consumers_never_fill_capacity(self):
  self.q.priors={c:0 for c in self.q.priors};d=self.q.dispatch()
  self.assertEqual(d['proposed'],[]);self.assertEqual(d['unfilled_workers'],49)
 def test_exact_7x7(self):
  d=self.q.dispatch();self.assertEqual((len(d['leaders']),d['proposed_count'],d['unfilled_workers']),(7,49,0));self.assertTrue(all(x['proposed']==7 for x in d['leaders']))
 def test_each_lead_one_consumer(self):
  d=self.q.dispatch();
  for lead in {x['lead'] for x in d['proposed']}:self.assertEqual(len({x['consumer'] for x in d['proposed'] if x['lead']==lead}),1)
 def test_prior_drives_bundle(self):self.assertEqual(self.q.dispatch()['leaders'][0]['consumer'],'A_C')
 def test_second_lead_penalty_spreads(self):self.assertGreaterEqual(len({x['consumer'] for x in self.q.dispatch()['leaders']}),5)
 def test_review_wins_inside_consumer(self):self.assertIn('A/p0/j0',{x['job'] for x in self.q.dispatch()['proposed'] if x['consumer']=='A_C'})
 def test_only_manual_input_is_prior(self):
  self.q.policy['primary']='A';self.assertTrue(self.q.validate()['errors'])
 def test_prior_complete(self):
  del self.q.priors['A_C'];self.assertTrue(self.q.validate()['errors'])
 def test_running_lead_stays_one_consumer(self):
  r={'observed':True,'running':[{'job':'A/p0/j1','lead':'L','agent':'x'}],'caps':{}};d=self.q.dispatch(r);self.assertTrue(all(x['consumer']=='A_C' for x in d['proposed'] if x['lead']=='L'))
 def test_mixed_runtime_rejected(self):
  p=self.root/'r.json';p.write_text(json.dumps({'observed_at':datetime.now(timezone.utc).isoformat(),'running':[{'job':'A/p0/j1','lead':'L','agent':'x'},{'job':'B/p0/j1','lead':'L','agent':'y'}]}));self.assertRaises(ValueError,self.q.runtime,p)
 def test_underfill_requests_replenishment(self):
  for k,j in self.q.jobs.items():
   idx=int(k.rsplit('j',1)[1])
   if j['lane'] in {'G','H'} or idx>=7:j['state']='blocked'
  d=self.q.dispatch();self.assertGreater(d['unfilled_workers'],0);self.assertTrue(d['needs_replenishment'])
if __name__=='__main__':unittest.main()

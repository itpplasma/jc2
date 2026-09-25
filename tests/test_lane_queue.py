"""Scheduler tests: allocation policy only, never mathematical certification."""
import json, sys, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path
import yaml
ROOT=Path(__file__).parents[1]; sys.path.insert(0,str(ROOT/'scripts'))
from lane_queue import LaneQueue

class State:
    def __init__(self, root, policy, nodes, routes): self.repo=root; self.queue={'execution':policy}; self.nodes=nodes; self.routes=routes
    def get(self,k):
        if k not in self.nodes: raise ValueError('Unknown '+k)
        return self.nodes[k]
    def accepted(self,k):
        n=self.get(k); return bool(n.get('gate_accepted') and n.get('review') and n.get('status')=='INDEPENDENT-PASS-WITH-SCOPE')
    def compact(self,k): return self.get(k)
    def goal_routes(self,k): return [(n,r) for n,r in self.routes.items() if r['goal']==k]
    def impact(self,k):
        path=[{}] if k.startswith(('W16','UFC','COVER')) else ([{},{},{}] if k.startswith('ROW8C') else [])
        return {'shortest_relevance_paths':{'INVERSE_THEOREM':path} if path else {},'direct_consumers':[{}] if path else []}

def write(path,data): path.parent.mkdir(parents=True,exist_ok=True); path.write_text(yaml.safe_dump(data,sort_keys=False))

def fixture(root,jobs=14):
    ids=['JC2_RESOLUTION','INVERSE_THEOREM','EXACT_COUNTEREXAMPLE','W16_A','W16_B','UFC_A','UFC_B','COVER_A','COVER_B','ROW8C_A','ROW8C_B','PAIR','VERIFY']
    nodes={k:{'id':k,'status':'OPEN','statement':'fixture'} for k in ids}; nodes['JC2_RESOLUTION']['requires']={'any':['INVERSE_THEOREM','EXACT_COUNTEREXAMPLE']}
    routes={'W16':{'goal':'INVERSE_THEOREM','requires':{'all':['W16_A','W16_B']}},'UFC':{'goal':'INVERSE_THEOREM','requires':{'all':['UFC_A','UFC_B']}},'COVER':{'goal':'INVERSE_THEOREM','requires':{'all':['COVER_A','COVER_B']}},'ROW8C':{'goal':'COVER_A','requires':{'all':['ROW8C_A','ROW8C_B']}},'POISSON':{'goal':'EXACT_COUNTEREXAMPLE','requires':{'all':['PAIR','VERIFY']}}}
    lanes={'W16':('W16_A','W16_B'),'UFC':('UFC_A','UFC_B'),'ROW8C_GEOMETRY':('ROW8C_A','ROW8C_B'),'COVERING_GLOBAL':('COVER_A','COVER_B'),'POISSON':('PAIR','VERIFY'),'KALIMAN':('COVER_B','COVER_B')}; paths={}
    for lane,cons in lanes.items():
        packs=[]
        for p,c in enumerate(cons):
            js={f'j{i}':{'task':f'Investigate {lane} package {p} mechanism {i} with exact source hypotheses and return a scoped result.'} for i in range(jobs)}
            if lane=='W16' and p==0: js['j0'].update(candidate='candidate.md',review_policy='fresh review')
            packs.append({'id':f'p{p}','target':'target','consumer':c,'falsifier':'falsifier','jobs':js})
        data={'id':lane,'parents':list(dict.fromkeys(cons)),'goal':cons[0],'scope':'scope','baseline':'baseline','boundary':'boundary','packages':packs}
        if lane=='KALIMAN': data['state']='parked'
        paths[lane]=f'docs/queue/{lane.lower()}.yaml'; write(root/paths[lane],data)
    write(root/'docs/lane-queue.yaml',{'version':'marginal-gain-v1','output_prefix':'research/jobs','lanes':paths})
    policy={'mode':'marginal-gain','bank':'docs/lane-queue.yaml','objective':'maximize_jc2_marginal_gain','model':'Luna','leads':7,'children_per_lead':7}
    st=State(root,policy,nodes,routes); return st,LaneQueue(st)

class Tests(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); self.st,self.q=fixture(self.root)
    def tearDown(self): self.tmp.cleanup()
    def test_valid_and_full(self): self.assertEqual(self.q.validate()['errors'],[]); self.assertEqual(self.q.dispatch()['proposed_count'],49)
    def test_no_manual_lane_priority(self):
        self.assertNotIn('primary',self.q.policy); self.assertNotIn('lane_order',self.q.policy); self.q.policy['primary']='W16'; self.assertTrue(self.q.validate()['errors'])
    def test_direct_route_beats_nested_sector_before_diversity(self): self.assertGreater(self.q._base_score(self.q.jobs['W16/p1/j0']),self.q._base_score(self.q.jobs['ROW8C_GEOMETRY/p0/j0']))
    def test_review_option_value(self): self.assertGreater(self.q._base_score(self.q.jobs['W16/p0/j0']),self.q._base_score(self.q.jobs['W16/p0/j1']))
    def test_diminishing_returns_diversify(self):
        a=self.q.dispatch()['allocation_by_lane']; self.assertGreaterEqual(len(a),3); self.assertGreater(a.get('W16',0),0); self.assertLess(a.get('W16',0),49)
    def test_retired_history_penalizes_package(self):
        before=self.q._base_score(self.q.jobs['ROW8C_GEOMETRY/p0/j0'])
        for i in range(1,10): self.q.jobs[f'ROW8C_GEOMETRY/p0/j{i}']['state']='retired'
        self.assertLess(self.q._base_score(self.q.jobs['ROW8C_GEOMETRY/p0/j0']),before)
    def test_runtime_preserved(self):
        r={'observed':True,'running':[{'job':'W16/p0/j0','lead':'L','agent':'a'}],'caps':{'leads':3,'children_per_lead':2,'children_total':5}}
        d=self.q.dispatch(r); self.assertEqual(d['proposed_count'],4); self.assertNotIn('W16/p0/j0',{x['job'] for x in d['proposed']})
    def test_replenishment_needs_observed_underfill(self):
        _,small=fixture(self.root/'small',1); self.assertFalse(small.health()['automatic_replenishment']); self.assertTrue(small.health({'observed':True,'running':[],'caps':{}})['automatic_replenishment'])
    def test_runtime_file_freshness(self):
        p=self.root/'runtime.json'; p.write_text(json.dumps({'observed_at':datetime.now(timezone.utc).isoformat(),'running':[]})); self.assertTrue(self.q.runtime(p)['observed'])

if __name__=='__main__': unittest.main()

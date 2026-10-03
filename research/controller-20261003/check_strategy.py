#!/usr/bin/env python3
"""Check migrated authority and scoped author receipts; not mathematical review."""
from pathlib import Path
import hashlib, json, subprocess, sys
import yaml
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
from proof_context import State
BASE='7dcd70f46911753896720f2d26113434ca90ac86'
def old(p): return subprocess.check_output(['git','show',BASE+':'+p],cwd=ROOT,text=True)
def main():
 s=State(ROOT,ROOT/'docs/proof-graph.yaml')
 validation=s.validate()
 baseline_path=Path('/tmp/jc2-baseline-validation.json')
 baseline=json.loads(baseline_path.read_text()) if baseline_path.exists() else {'errors':[]}
 fresh=[e for e in validation['errors'] if e not in baseline.get('errors',[])]
 if fresh: raise AssertionError('New graph/queue errors: '+json.dumps(fresh))
 oldg=yaml.safe_load(old('docs/proof-graph.yaml'))
 new=s.data; oldidx={n['id']:n for n in oldg['nodes']}; newidx={n['id']:n for n in new['nodes']}
 assert all(newidx[k]['status']==v['status'] for k,v in oldidx.items())
 assert s.live['JC2_RESOLUTION']['status']=='OPEN'
 assert s.live['INVERSE_THEOREM']['status']=='OPEN'
 assert (ROOT/'docs/target.md').read_text()==old('docs/target.md')
 assert s.lane_queue.priors==yaml.safe_load(old('docs/lane-queue.yaml'))['leverage_prior']
 routes=['B0_DIRECT_GLOBAL_UPPER_20261003','B0_RAMIFICATION_VANISHING_20261003','B0_FINITE_STRUCTURAL_COVER_20261003']
 for key in routes:
  assert s.route(key)['terminal_proof'] is False
 # Review jobs are not proofs. All seven new gates remain unaccepted.
 for k,n in s.live.items():
  if k.startswith('B0_REVIEW_') and k not in oldidx: assert not s.accepted(k)
 parent=ROOT/'research/jobs/B0/structural-global-20261003/ramification-dictionary'
 freeze=json.loads((parent/'freeze.json').read_text())
 for p,digest in freeze['author_files_sha256'].items():
  assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==digest,p
 replay=subprocess.check_output([sys.executable,str(parent/'verify.py')],text=True,timeout=45)
 assert json.loads(replay)==json.loads((parent/'checks.json').read_text())
 dispatch=s.lane_queue.dispatch()
 assert dispatch['agents_launched']==0
 assert dispatch['runtime_observed'] is False
 simulated=State(ROOT,ROOT/'docs/proof-graph.yaml')
 for key,n in simulated.live.items():
  if key.startswith('B0_REVIEW_') and key not in oldidx:
   n.update(status='INDEPENDENT-PASS-WITH-SCOPE',gate_accepted=True,review='synthetic-scheduler-test-only')
 for candidate in simulated.lane_queue.jobs.values():
  if candidate.get('lane')=='B0' and candidate.get('package')=='structural-reviews-20261003': candidate['state']='done'
 post_review=simulated.lane_queue.dispatch()
 assert post_review['proposed_count']>=7, 'Reviewed-source phase would deadlock before a complete meaningful bundle'
 assert all(not s.accepted(key) for key in s.live if key.startswith('B0_REVIEW_') and key not in oldidx)

 result={'base_commit':BASE,'graph_and_queue_errors':validation['errors'],
         'new_graph_and_queue_errors':fresh,'baseline_errors':baseline.get('errors',[]),
         'old_mathematical_statuses_preserved':True,'old_target_unchanged':True,
         'new_candidate_routes_checked':routes,'seven_review_gates_unaccepted':True,
         'finite_author_control_checks':json.loads(replay)['checks'],
         'source_hash_replay':'PASS','dispatch_proposed_count':dispatch['proposed_count'],
         'dispatch_unfilled_workers':dispatch['unfilled_workers'],
         'agents_launched':0,'synthetic_post_review_dispatch_count':post_review['proposed_count'],
         'synthetic_acceptance_written_to_repository':False,'independent_mathematical_review':'NOT RUN',
         'unrestricted_proof_obtained':False}
 print(json.dumps(result,indent=2))
 (ROOT/'research/controller-20261003/validation.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__': main()

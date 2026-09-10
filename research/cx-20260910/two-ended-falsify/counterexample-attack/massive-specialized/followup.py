"""Expand exact specialization survivors without changing the frozen campaign.

Each original tuple has a canonical ID; persistent per-cell records allow
restart. A genuine full-equation candidate creates HIT.json immediately.
"""
import argparse,json,itertools,os,subprocess,sys,time,fcntl,hashlib
from pathlib import Path
from oracle import decode
from run import atomic,weight

def tuples(cell):
    high,sx,sy=decode(cell)
    for x in itertools.product(range(-4,5),repeat=3):
        fourth=sx-sum(x)
        if not -4<=fourth<=4:continue
        for y in range(-4,5):
            xy=sy-y
            if -4<=xy<=4:yield high+list(x)+[fourth,y,xy]
def tuple_id(c):return sum((v+4)*9**i for i,v in enumerate(c))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('run_directory');ap.add_argument('--output',default='followup');ap.add_argument('--seconds-per-tuple',type=int,default=60);args=ap.parse_args()
    source=Path(args.run_directory);spec=json.loads((source/'spec.json').read_text());root=Path(args.output)/str(spec['shard']);root.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    lock=(root/'followup.lock').open('a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    manifest={'source_spec_sha256':spec['spec_sha256'],'sources':{name:hashlib.sha256((here/name).read_bytes()).hexdigest() for name in ('followup.py','verify_tuple.py')}}
    if (root/'spec.json').exists():
        if json.loads((root/'spec.json').read_text())!=manifest:raise RuntimeError('follow-up source manifest changed; choose a new output root')
    else:atomic(root/'spec.json',manifest)
    counts={'exact_excluded_tuples':0,'unresolved_tuples':0,'plane_keller_candidates':0}
    for pending in sorted(source.glob('*.unresolved.json')):
        for cell_result in json.loads(pending.read_text()):
            cell=cell_result['cell']
            if not any(decode(cell)[0]):
                print(json.dumps({'event':'CONTROLLER_APPROVED_PREDICATE_SKIP','cell':cell,'predicate':'linear-remainder-beta-at-least3-v1','tuple_weight':weight(cell),'review':'independent mathematical review pending'}),flush=True)
                continue
            out=root/f'cell-{cell}.jsonl';done={}
            if out.exists():
                for line in out.read_text().splitlines():
                    result=json.loads(line);done[result['tuple_id']]=result
            with out.open('a',buffering=1) as stream:
                for c in tuples(cell):
                    if (Path(args.output)/'HIT.json').exists():
                        print(json.dumps({'event':'GLOBAL_CANDIDATE_STOP','path':str(Path(args.output)/'HIT.json')}),flush=True);return
                    tid=tuple_id(c)
                    if tid in done:result=done[tid]
                    else:
                        cmd=[sys.executable,str(here/'verify_tuple.py'),*(str(spec[k]) for k in ('alpha','beta','a','b')),json.dumps(c),'--seconds',str(args.seconds_per_tuple)]
                        try:
                            ret=subprocess.run(cmd,capture_output=True,text=True,check=True,timeout=args.seconds_per_tuple+5);result=json.loads(ret.stdout)
                        except subprocess.TimeoutExpired:result={'status':'UNRESOLVED_TIMEOUT'}
                        result.update({'tuple_id':tid,'config':spec['config'],'cell':cell,'coefficients':c,'source_spec_sha256':spec['spec_sha256']})
                        stream.write(json.dumps(result)+'\n');stream.flush();os.fsync(stream.fileno())
                    if result['status']=='EXACT_PLANE_KELLER_CANDIDATE':
                        counts['plane_keller_candidates']+=1
                        hit=Path(args.output)/'HIT.json'
                        # An atomic creation preserves the first candidate across workers.
                        try:
                            fd=os.open(hit,os.O_WRONLY|os.O_CREAT|os.O_EXCL)
                            with os.fdopen(fd,'w') as h:h.write(json.dumps(result,indent=2)+'\n')
                        except FileExistsError:pass
                        print(json.dumps({'event':'EXACT_PLANE_KELLER_CANDIDATE_STOP','path':str(hit),'config':spec['config'],'tuple_id':tid}),flush=True)
                        return
                    if result['status']=='EXACT_TUPLE_EXCLUDED':counts['exact_excluded_tuples']+=1
                    else:counts['unresolved_tuples']+=1
            assert len(list(tuples(cell)))==weight(cell)
            atomic(root/'status.json',{'counts':counts,'last_cell':cell,'source_spec_sha256':spec['spec_sha256'],'note':'A candidate requires a separate noninvertibility certificate. Timeouts remain unresolved.'})
            print(json.dumps({'cell':cell,'counts':counts}),flush=True)
if __name__=='__main__':main()

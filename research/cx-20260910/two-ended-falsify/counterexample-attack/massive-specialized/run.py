"""Immutable interval runner. Durable chunks, exact weights, survivor preservation."""
import argparse,array,gzip,hashlib,json,os,platform,signal,subprocess,sys,time
from pathlib import Path
from oracle import CELLS,HIGH,SECTORS,matrix,independent_rank

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def atomic(path,obj):
    tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n');tmp.replace(path)
def multiplicities(k):
    values=[1]
    for _ in range(k):
        nxt=[0]*(len(values)+8)
        for i,v in enumerate(values):
            for j in range(9):nxt[i+j]+=v
        values=nxt
    return values
W4,W2=multiplicities(4),multiplicities(2)
def weight(cell):
    low=cell//HIGH;return W4[low%33]*W2[low//33]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--kernel',default='./kernel');ap.add_argument('--shard',type=int,required=True);ap.add_argument('--shards-per-config',type=int,default=16);ap.add_argument('--limit',type=int);ap.add_argument('--chunk',type=int,default=100000);ap.add_argument('--output',default='runs');ap.add_argument('--seconds',type=int,default=6800);ap.add_argument('--refine-seconds',type=int,default=20)
    args=ap.parse_args();total_shards=16*args.shards_per_config
    if not 0<=args.shard<total_shards:raise ValueError('shard outside immutable domain partition')
    config,part=divmod(args.shard,args.shards_per_config);sector,sign=divmod(config,4);alpha,beta=SECTORS[sector];a,b=(-1 if sign<2 else 1),(-1 if sign%2==0 else 1)
    lo=CELLS*part//args.shards_per_config;hi=CELLS*(part+1)//args.shards_per_config
    if args.limit is not None:hi=min(hi,lo+args.limit)
    root=Path(args.output)/str(args.shard);root.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    spec={'schema':'jc2-tail-minor-run/1','domain':'tail-minor-integer-v1','config':config,'alpha':alpha,'beta':beta,'a':a,'b':b,'shard':args.shard,'shards_per_config':args.shards_per_config,'start':lo,'end':hi,'kernel_sha256':sha(args.kernel),'sources':{p:sha(here/p) for p in ('kernel.cpp','DESIGN.md','oracle.py','refine.py','run.py')},'prime':65521}
    spec_hash=hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest();spec['spec_sha256']=spec_hash
    if (root/'spec.json').exists():
        if json.loads((root/'spec.json').read_text())!=spec:raise RuntimeError('immutable run specification mismatch; choose another output root')
    else:atomic(root/'spec.json',spec)
    lock=root/'runner.lock'
    try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError:raise RuntimeError('runner lock exists: do not duplicate intervals; inspect stale owner explicitly')
    os.write(fd,f'{platform.node()} {os.getpid()}\n'.encode());os.close(fd)
    started=time.monotonic();next_id=lo;counts={'tested_cells':0,'modular_excluded_cells':0,'exact_excluded_cells':0,'unresolved_cells':0,'weighted_excluded_tuples':0,'weighted_unresolved_tuples':0}
    provenance={'host':platform.node(),'python':sys.version,'slurm_job_id':os.getenv('SLURM_ARRAY_JOB_ID',os.getenv('SLURM_JOB_ID')),'slurm_task_id':os.getenv('SLURM_ARRAY_TASK_ID'),'started_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
    try:
        while next_id<hi:
            if time.monotonic()-started>args.seconds:break
            stop=min(hi,next_id+args.chunk);prefix=root/f'{next_id}-{stop}';record=prefix.with_suffix('.json')
            if record.exists():
                previous=json.loads(record.read_text())
                if previous['start']!=next_id or previous['end']!=stop or previous['spec_sha256']!=spec_hash:raise RuntimeError('chunk identity mismatch')
                for name,digest in previous['artifacts'].items():
                    if sha(root/name)!=digest:raise RuntimeError('completed chunk artifact corrupted')
                for k,v in previous['counts'].items():counts[k]+=v
                next_id=stop;continue
            raw=prefix.with_suffix('.bin.tmp');survivors=prefix.with_suffix('.survivors.jsonl.tmp');log=prefix.with_suffix('.kernel.log')
            with survivors.open('w') as out,log.open('w') as err:
                subprocess.run([args.kernel,str(alpha),str(beta),str(a),str(b),str(next_id),str(stop),str(raw)],stdout=out,stderr=err,check=True)
            data=raw.read_bytes();masks=array.array('H');masks.frombytes(data)
            if sys.byteorder!='little':masks.byteswap()
            if len(masks)!=stop-next_id:raise RuntimeError('truncated interval certificate')
            summary=json.loads(log.read_text().splitlines()[-1]);assert summary['event']=='complete'
            delta={k:0 for k in counts};delta['tested_cells']=len(masks);unresolved=[];exact=[]
            # Every certificate is structurally checked; one exclusion per chunk
            # is independently reconstructed by binomial products.
            sampled=False
            for offset,mask in enumerate(masks):
                cell=next_id+offset;w=weight(cell)
                if mask:
                    if mask.bit_count()!=8 or mask>> (beta-1):raise RuntimeError('invalid minor row mask')
                    if not sampled:
                        mm=matrix(alpha,beta,a,b,cell);minor=[row for i,row in enumerate(mm) if mask>>i&1]
                        if independent_rank(minor)!=8:raise RuntimeError('independent minor check failed')
                        sampled=True
                    delta['modular_excluded_cells']+=1;delta['weighted_excluded_tuples']+=w
                else:
                    try:
                        cmd=[sys.executable,str(here/'refine.py'),str(alpha),str(beta),str(a),str(b),str(cell)]
                        ret=subprocess.run(cmd,text=True,capture_output=True,check=True,timeout=args.refine_seconds);result=json.loads(ret.stdout)
                    except subprocess.TimeoutExpired:result={'status':'UNRESOLVED_TIMEOUT','cell':cell}
                    if result['status']=='EXACT_CELL_EXCLUDED':
                        exact.append(result);delta['exact_excluded_cells']+=1;delta['weighted_excluded_tuples']+=w
                    else:
                        unresolved.append(result);delta['unresolved_cells']+=1;delta['weighted_unresolved_tuples']+=w
                        print(json.dumps({'event':'NEEDS_FULL_BRANCH_FOLLOWUP','config':config,**result}),flush=True)
            assert delta['modular_excluded_cells']==summary['excluded_cells']
            cert=prefix.with_suffix('.masks.bin.gz')
            with gzip.open(cert,'wb',compresslevel=6) as out:out.write(data)
            raw.unlink();survivors.unlink()
            certs=prefix.with_suffix('.exact.jsonl.gz')
            with gzip.open(certs,'wt') as out:
                for result in exact:out.write(json.dumps(result)+'\n')
            pending=prefix.with_suffix('.unresolved.json');atomic(pending,unresolved)
            record_data={'spec_sha256':spec_hash,'start':next_id,'end':stop,'counts':delta,'artifacts':{p.name:sha(p) for p in (cert,certs,pending,log)},'verification':'all certificate masks structurally checked; one modular exclusion per chunk independently replayed; exact row functionals directly checked; exhaustive independent replay pending'}
            atomic(record,record_data)
            for k,v in delta.items():counts[k]+=v
            next_id=stop
            status={**provenance,'next':next_id,'end':hi,'counts':counts,'seconds':time.monotonic()-started,'enumeration_complete':next_id==hi,'spec_sha256':spec_hash}
            atomic(root/'status.json',status);print(json.dumps(status),flush=True)
        status={**provenance,'next':next_id,'end':hi,'counts':counts,'seconds':time.monotonic()-started,'enumeration_complete':next_id==hi,'spec_sha256':spec_hash}
        atomic(root/'status.json',status)
    finally:lock.unlink(missing_ok=True)
if __name__=='__main__':main()

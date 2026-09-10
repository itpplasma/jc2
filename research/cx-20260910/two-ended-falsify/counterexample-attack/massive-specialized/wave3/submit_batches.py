"""Controller submission: few allocations; explicit immutable task manifests."""
import subprocess,json,shlex,pathlib,hashlib
HERE=pathlib.Path(__file__).resolve().parent
ROOT='/home/ert/jc2-runs/20260910-continuation'
def main():
 if (HERE/"batch-launch.json").exists():raise RuntimeError("Launch receipt exists; reconcile jobs instead of duplicate submission")
 receipts=[]
 for host,lane,shards,workers,cpus,mem in [('scluster','planes',2,16,32,'16G'),('acluster','planes',2,16,32,'16G'),('scluster','lines',1,8,8,'64G')]:
  manifest=HERE/f'{host}-{lane}.json'
  for shard in range(shards):
   remote=f'{ROOT}/wave3';state=f'{remote}/batch-state/{host}-{lane}-{shard}'
   command=[f'{ROOT}/venv/bin/python',f'{remote}/batch/batch.py',f'{remote}/{manifest.name}','--state',state,'--workers',str(workers),'--shard',str(shard),'--shards',str(shards)]
   sbatch=['sbatch','--parsable','--job-name',f'jc2-big-{lane}','--cpus-per-task',str(cpus),'--mem',mem,'--time','08:00:00','--output',f'{remote}/{host}-{lane}-{shard}-%j.log','--wrap',shlex.join(command)]
   job=subprocess.check_output(['ssh',f'ert@{host}.tugraz.at',shlex.join(sbatch)],text=True).strip()
   receipts.append({'host':host,'lane':lane,'shard':shard,'shards':shards,'workers':workers,'cpus':cpus,'memory':mem,'job_id':job,'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),'command':sbatch})
   (HERE/'batch-launch.json').write_text(json.dumps(receipts,indent=2)+'\n')
   print(host,lane,shard,job,flush=True)
if __name__=='__main__':main()

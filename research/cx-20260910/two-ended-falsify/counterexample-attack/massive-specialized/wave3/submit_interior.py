import pathlib,json,subprocess,shlex,hashlib
p=pathlib.Path('research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave3');root='/home/ert/jc2-runs/20260910-continuation';launch=[]
assert not (p/'interior-launch.json').exists()
for host,alpha,name in [('scluster',5,'line-axis5'),('acluster',7,'line-53')]:
 tasks=[]
 for j in range(2,47):
  i=max(1,j-6*(9-alpha));out=f'{root}/wave3/interior-runs/{name}-{i}-{j}.json'
  tasks.append({'id':f'{name}-{i}-{j}','argv':[f'{root}/venv/bin/python',f'{root}/wave3/interior/deform.py',f'{root}/wave2/proof-miner/compact/{name}.json','--x-power',str(i),'--y-power',str(j),'--seconds','1800','--output',out],'timeout_seconds':1900,'completion':{'json':out+'.receipt.json','statuses':['NONCONSTANT_FIXED_MINOR_ON_REDUCED_PARAMETER_ALGEBRA','CONSTANT_MOD_PRIME_INCONCLUSIVE'],'hashes':[{'path':out,'field':'output_sha256'}],'equals':{'script_sha256':hashlib.sha256((p/'interior/deform.py').read_bytes()).hexdigest()}}})
 manifest=f'{host}-interior.json';(p/manifest).write_text(json.dumps({'tasks':tasks},indent=2)+'\n')
 subprocess.run(['rsync','-az','--exclude=__pycache__',str(p)+'/',f'ert@{host}.tugraz.at:{root}/wave3/'],check=True)
 subprocess.run(['ssh',f'ert@{host}.tugraz.at',f'mkdir -p {root}/wave3/interior-runs {root}/wave2/proof-miner/compact'],check=True)
 subprocess.run(['rsync','-az',str(p.parent/'wave2/proof-miner/compact')+'/',f'ert@{host}.tugraz.at:{root}/wave2/proof-miner/compact/'],check=True)
 argv=[f'{root}/venv/bin/python',f'{root}/wave3/batch/batch.py',f'{root}/wave3/{manifest}','--state',f'{root}/wave3/batch-state/{host}-interior','--workers','8']
 cmd=['sbatch','--parsable','--job-name','jc2-interior','--cpus-per-task','8','--mem','16G','--time','04:00:00','--output',f'{root}/wave3/{host}-interior-%j.log','--wrap',shlex.join(argv)]
 job=subprocess.check_output(['ssh',f'ert@{host}.tugraz.at',shlex.join(cmd)],text=True).strip();launch.append({'host':host,'job':job,'tasks':45,'cpus':8,'command':cmd,'manifest_sha256':hashlib.sha256((p/manifest).read_bytes()).hexdigest()});(p/'interior-launch.json').write_text(json.dumps(launch,indent=2)+'\n');print(host,job)

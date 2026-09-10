import subprocess,json,pathlib,re
p=pathlib.Path('research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave3');s=json.loads((p/'rebatch-snapshot.json').read_text());root='/home/ert/jc2-runs/20260910-continuation'
for host,d in s.items():
 ids='2601139,2601197' if host=='scluster' else '21750168'
 accounting=subprocess.check_output(['ssh',f'ert@{host}.tugraz.at',f'sacct -n -X -j {ids} -o JobID%100,State -P'],text=True)
 cancelled=set()
 for row in accounting.splitlines():
  jid,state=row.split('|')[:2]
  if not state.startswith('CANCELLED'):continue
  if '_[' in jid:
   job,ranges=jid.split('_[');ranges=ranges.split('%')[0].rstrip(']')
   for part in ranges.split(','):
    ends=list(map(int,part.split('-')))
    for i in range(ends[0],ends[-1]+1):cancelled.add(f'{job}_{i}')
  else:cancelled.add(jid)
 tasks={'planes':[],'lines':[]};prime=8191 if host=='scluster' else 8209
 for oldid in d['pending_before']:
  if oldid not in cancelled:continue
  job,idx=map(int,oldid.split('_'))
  if job in (2601197,21750168):
   out=f'{root}/wave3/plane-runs/{oldid}';argv=['python3',f'{root}/wave2/planes/run.py','--config',str(idx//15),'--plane',str(idx%15),'--prime',str(prime),'--seconds','1500','--output',out]
   completion={'json':out+'/status.json','statuses':['INTERVAL_COMPLETE','BOUNDED_PREFIX_COMPLETE'],'hashes':[{'path':out+'/charts.bin.gz','field':'bitmap_sha256_uncompressed','gzip':True}],'provenance':[{'json':out+'/spec.json','equals':{'config':idx//15,'plane':idx%15,'prime':prime}}]};lane='planes'
  else:
   out=f'{root}/wave3/line-runs';pilot=json.loads(pathlib.Path('research/cx-20260910/two-ended-falsify/counterexample-attack/massive-specialized/wave2/resume/pilot-240.json').read_text());case=pilot['cases'][idx]['case'];key=f'line-{case:09d}'
   argv=[f'{root}/venv/bin/python',f'{root}/wave2/resume/run_task.py','--mode','line','--index',str(idx),'--pilot-index','--output',out,'--budget','1800']
   completion={'json':out+'/'+key+'.receipt.json','statuses':['PROJECTED_LOCUS_COMPUTED'],'hashes':[{'path':out+'/'+key+'.json','field':'output_sha256'}]};lane='lines'
  tasks[lane].append({'id':oldid,'argv':argv,'timeout_seconds':1900,'cwd':root,'completion':completion})
 for lane,ts in tasks.items():
  if ts:(p/f'{host}-{lane}.json').write_text(json.dumps({'tasks':ts},indent=2)+'\n')
 print(host,{k:len(v) for k,v in tasks.items()})
 (p/f'{host}-accounting.txt').write_text(accounting)

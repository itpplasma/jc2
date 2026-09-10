"""Apply the reviewed full-tail classifier to completed wave2 checkpoints."""
import argparse,json,sys
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT.parents[1]/'exceptional-locus'))
import postprocess
ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);ap.add_argument('--budget',type=int,default=60);args=ap.parse_args()
for path in sorted(args.directory.glob('*.json')):
 if path.name.count('.')!=1 or not path.name.startswith(('resume-','line-')):continue
 try:
  data=json.loads(path.read_text())
  if data.get('status')!='PROJECTED_LOCUS_COMPUTED' or data.get('pending'):
   print(json.dumps({'input':path.name,'status':'UNRESOLVED_INCOMPLETE'}),flush=True);continue
  print(json.dumps(postprocess.process(path,args.budget)),flush=True)
 except Exception as e:print(json.dumps({'input':path.name,'status':'UNRESOLVED_PROCESS_ERROR','error':repr(e)}),flush=True)

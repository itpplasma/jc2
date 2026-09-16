"""Verify lossless node-schema migration and no hidden dependency omission."""
import argparse,hashlib,json,subprocess,yaml,importlib.util
from pathlib import Path
root=Path(__file__).resolve().parents[4]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--baseline',type=Path,help='Exact baseline graph for connector-only materialization; otherwise git show is used')
args=ap.parse_args()
if args.baseline:
 baseline=args.baseline.read_bytes()
else:
 baseline=subprocess.check_output(['git','show','4e547206fa4cb54efb3dbe521851959da1bd8575:docs/proof-graph.yaml'],cwd=root)
blob=hashlib.sha1(b'blob '+str(len(baseline)).encode()+b'\0'+baseline).hexdigest()
assert blob=='af8b1e0f89d2bb395d554a907426a6b20a31f2bd','Unreviewed baseline graph'
old=yaml.safe_load(baseline)
new=yaml.safe_load((root/'docs/proof-graph.yaml').read_text())
assert isinstance(new['nodes'],list)
ids=[n['id'] for n in new['nodes']]
assert len(ids)==len(set(ids))
by={n['id']:n for n in new['nodes']}
count=0
for id,node in old['nodes'].items():
 for key,value in node.items():
  assert by[id].get(key)==value or by[id].get('inherited_fields',{}).get(key)==value,(id,key)
  count+=1
for key in old['metadata']:assert new['metadata'][key]==old['metadata'][key]
for item in old['blocked_inferences']:
 n=next(n for n in new['blocked_inferences'] if n['id']==item['id'])
 assert all(n[k]==v for k,v in item.items())
for item in old['candidate_bypass_edges']:assert item in new['candidate_bypass_edges']
for item in old['formalization_policy']['forbidden_shortcuts']:assert item in new['formalization_policy']['forbidden_shortcuts']
for n in new['nodes']:
 assert all(d in by for d in n.get('depends_on',[])),n['id']
for path in new['critical_paths'].values():assert all(i in by for i in path)
def visit(i,active,done):
 assert i not in active,'cycle: '+i
 if i in done:return
 active.add(i)
 for d in by[i].get('depends_on',[]):visit(d,active,done)
 active.remove(i);done.add(i)
done=set()
for i in by:visit(i,set(),done)
spec=importlib.util.spec_from_file_location('gate',root/'scripts/gate.py')
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
loaded=gate.load_graph_nodes()
assert 'R14-C0-REPLAY' in loaded
print(json.dumps({'schema':'PASS','old_nodes':len(old['nodes']),'new_nodes':len(new['nodes']),'preserved_node_fields':count,'all_old_blocked_inferences_retained':True,'all_dependencies_resolved':True,'cycle_free':True,'unmodified_gate_loader_nodes':sorted(loaded),'gate_freeze_pending':True},indent=2))

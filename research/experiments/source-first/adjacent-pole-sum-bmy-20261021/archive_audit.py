#!/usr/bin/env python3
"""Read-only live/archive retrieval; write bounded provenance locally."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import yaml

HERE=Path(__file__).resolve().parent
REPO=HERE.parents[3]
BASE='d049f3e744e17f74bf5d9bbdcf51e023feeeb16d'
ARCHIVE='c63b7036'
pattern=re.compile(r'BMY|Miyaoka|Kodaira|Kawamata|Sakai|Suzuki|Euler.characteristic',re.I)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def gitfile(rev,path):
    return subprocess.check_output(['git','show',rev+':'+path],cwd=REPO)

def nodes(data):
    found=[]
    def walk(a):
        if isinstance(a,dict):
            if 'id' in a and pattern.search(str(a)):
                found.append({k:a[k] for k in ['id','status','statement','boundary','review','files'] if k in a})
            for v in a.values(): walk(v)
        elif isinstance(a,list):
            for v in a:walk(v)
    walk(yaml.safe_load(data))
    return found

graphs=[]
for label,data in [('live',(REPO/'docs/proof-graph.yaml').read_bytes()),(ARCHIVE,gitfile(ARCHIVE,'docs/proof-graph.yaml'))]:
    graphs.append({'version':label,'sha256':sha(data),'matches':nodes(data)})
paths=[
 'research/coord-20260922/w4r1-bmy-target-slack-oracle/proof.md',
 'research/coord-20260922/w4r1-keller-orbifold-bmy/proof.md',
 'research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md',
]
packets=[]
for path in paths:
    data=gitfile(ARCHIVE,path)
    packets.append({'revision':ARCHIVE,'path':path,'sha256':sha(data),'read':'whole proof.md retrieved and read; no theorem promotion',
                    'relevant_lines':[{'line':i,'text':line[:500]} for i,line in enumerate(data.decode().splitlines(),1) if re.search(r'chi.source|invisible|First gap|first gap|Verdict|Lhat_x = \(b-a\)|Status:',line)][:8]})
inputs=[]
for path in [
 'docs/target.md','docs/agent/mathematical-contract.md','docs/agent/rules.md',
 'PLAN.md','docs/obstructions.md','docs/literature-statements.yaml',
 'research/experiments/source-first/parshin-infinity-ledger-20261021/result.md',
 'research/experiments/source-first/parshin-infinity-ledger-20261021/G0-sheared.json',
 'research/experiments/source-first/parshin-infinity-ledger-20261021/polar-degree-eight.json',
 'research/experiments/cross-library/polar-unit-realizability-20261007/result.md',
 'docs/control-normalization.md']:
    data=(REPO/path).read_bytes()
    inputs.append({'path':path,'sha256':sha(data)})
out={'status':'VERIFIED retrieval only; not a novelty or theorem acceptance oracle',
     'read_base':BASE,'archive_revision':subprocess.check_output(['git','rev-parse',ARCHIVE],cwd=REPO,text=True).strip(),
     'claim':'No new exclusion. Existing BMY packets explicitly credited; graphs need not index every archived packet.',
     'graphs':graphs,'archived_packets':packets,'read_inputs':inputs}
(HERE/'archive-audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'graphs':len(graphs),'matched_nodes':[len(g['matches']) for g in graphs],'archived_packets':len(packets)}))

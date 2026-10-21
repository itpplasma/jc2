#!/usr/bin/env python3
"""Freeze this worker's owned artifacts and the read-only archive comparison."""
from pathlib import Path
import hashlib
import json
import subprocess
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
BASE='3d36234b3e951ed398cc4c7fac2bf6577b51497f'
def sha(data): return hashlib.sha256(data).hexdigest()
def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT)
patterns=['orbifold','BMY','w4r1-keller-orbifold','w4r2-bmy-interpolated','retained sheets']
audit=[]
for revision in ['live','c63b7036']:
    path='docs/proof-graph.yaml'
    data=(ROOT/path).read_bytes() if revision=='live' else git('show',revision+':'+path)
    matches=[{'line':i+1,'text':line[:240]} for i,line in enumerate(data.decode().splitlines())
             if any(p.lower() in line.lower() for p in patterns)]
    audit.append({'revision':revision,'path':path,'sha256':sha(data),'matched_lines':matches})
for path in ['research/coord-20260922/w4r1-keller-orbifold-bmy/proof.md',
             'research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md',
             'research/coord-20260922/w4r1-bmy-target-slack-oracle/proof.md']:
    data=git('show','c63b7036:'+path)
    same=data==(ROOT/path).read_bytes()
    assert same, 'Changed archive packet requires a separate read: '+path
    audit.append({'revision':'c63b7036','path':path,'sha256':sha(data),
                  'live_identical':same,'read_depth':'whole live packet; archive identical'})
(HERE/'archive-audit.json').write_text(json.dumps(audit,indent=2)+'\n')
files=['check.py','zariski.py','freeze.py','checks.json','archive-audit.json','literature.md','result.md']
external=['literature/langer-2000-math0012180v1.pdf',
          'literature/external/bmy/langer-math0012180v1.txt']
freeze={'read_base':BASE,'observed_head_at_freeze':git('rev-parse','HEAD').decode().strip(),
        'status':'OPEN; unchanged surviving Keller class; author-only',
        'files':{x:sha((HERE/x).read_bytes()) for x in files},
        'primary_sources':{x:sha((ROOT/x).read_bytes()) for x in external},
        'self_hash_policy':'freeze.json and handoff.md excluded to avoid circular hashes'}
(HERE/'freeze.json').write_text(json.dumps(freeze,indent=2)+'\n')
print(json.dumps({'read_base':BASE,'files':freeze['files'],
                  'freeze.json':sha((HERE/'freeze.json').read_bytes())},indent=2))

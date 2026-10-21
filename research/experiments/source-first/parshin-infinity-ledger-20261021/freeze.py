#!/usr/bin/env python3
"""Freeze exact evidence; excludes this manifest and its handoff to avoid cycles."""
from pathlib import Path
import hashlib
import json
import subprocess

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[3]
BASE = '1e859988ad1ac5a1b9f508359e59d15786f1316d'
READ = [
    'PLAN.md', 'docs/target.md', 'docs/agent/mathematical-contract.md',
    'docs/agent/rules.md', 'docs/agent/repo-safety.md', 'docs/obstructions.md',
    'docs/discovery-queue.json', 'docs/global-mechanism-ideas-20261021.md',
    'docs/control-normalization.md',
    'research/coord-20260926/idea-bank/B0.jsonl',
    'research/experiments/source-first/reciprocity-ledger-20261021/result.md',
    'research/experiments/source-first/boundary-defect-transport-20261021/result.md',
    'research/experiments/cross-library/polar-unit-realizability-20261007/result.md',
    'research/experiments/cross-library/parshin-polynomial-residue-no-go-20261021/result.md',
]

def sha(data):
    return hashlib.sha256(data).hexdigest()

files = {p.name: sha(p.read_bytes()) for p in sorted(OWN.iterdir())
         if p.is_file() and p.name not in {'freeze.json', 'handoff.md'}}
inputs = {}
for name in READ:
    base_read = subprocess.run(['git','show',f'{BASE}:{name}'],cwd=ROOT,check=False,capture_output=True)
    old = base_read.stdout if base_read.returncode==0 else None
    now = (ROOT/name).read_bytes()
    inputs[name] = {'base_sha256':sha(old) if old is not None else None,
                    'present_at_base':old is not None,'final_snapshot_sha256':sha(now),'unchanged':old==now}
manifest = {
    'read_base':BASE,
    'final_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    'scope':'author-only exact QQ controls and complete written residue/index derivations; not independent review',
    'commands': [f'/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/parshin-infinity-ledger-20261021/{name}'
                 for name in ['check.py','logarithmic.py']],
    'coefficient_field':'QQ, with the universal written arguments over C',
    'variable_order':'(x,y) original source; (u,v) local charts, u transverse; (s,y) inverse-shear source; (t,z) residue chart',
    'denominators':'rational function computations in QQ(u,v); homogeneous tuples cleared and divided by their full gcd',
    'exceptional_cases':'dicritical CS is undefined; missing e=1 retained; no finite bound is universalized',
    'files_sha256':files,
    'read_sources':inputs,
    'excluded_manifest_files':['freeze.json','handoff.md'],
    'exclusion_reason':'handoff records freeze.json hash; including it would create a circular digest',
}
(OWN/'freeze.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'files':len(files),'all_read_sources_unchanged':all(a['unchanged'] for a in inputs.values()),
                  'read_base':BASE,'final_head':manifest['final_head']},indent=2))

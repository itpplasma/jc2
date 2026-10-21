"""Freeze/verify packet bytes without changing any shared repository state."""
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE/'freeze.json'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

if '--verify' in sys.argv:
    data = json.loads(MANIFEST.read_text())
    for name, expected in data['files_sha256'].items():
        assert digest(HERE/name)==expected, name
    for name, expected in data['inputs_sha256'].items():
        assert digest(ROOT/name)==expected, name
    print('VERIFIED: all packet and read-input SHA-256 digests match')
else:
    inputs = ['docs/target.md','docs/agent/mathematical-contract.md',
              'docs/agent/rules.md','PLAN.md','docs/literature-statements.yaml',
              'research/experiments/source-first/surviving-profile-census-20261021/result.md']
    files = sorted(p for p in HERE.rglob('*') if p.is_file()
                   and p.name not in {'freeze.json','handoff.md'}
                   and '__pycache__' not in p.parts)
    data = {'read_base':'6e8a7e5ecdbdf45956d9a2a689fa23077ff9eff3',
            'status':'ALREADY-KNOWN; cited external conditional exclusion',
            'external_revision':'c530fe44e5f53b17840110931803e7c7c5a24cde',
            'files_sha256':{str(p.relative_to(HERE)):digest(p) for p in files},
            'inputs_sha256':{name:digest(ROOT/name) for name in inputs},
            'excluded':'freeze.json excludes itself and handoff.md to avoid circular hashes',
            'scope':'No full external certificate replay or independent theorem review'}
    MANIFEST.write_text(json.dumps(data,indent=2)+'\n')
    for name in ['result.md','check.py','acquire.py','freeze.py']:
        print(name,data['files_sha256'][name])
    print('freeze.json',digest(MANIFEST))

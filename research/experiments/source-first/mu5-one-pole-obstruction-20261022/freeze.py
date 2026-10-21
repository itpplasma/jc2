"""Freeze or verify this worker's exact evidence; writes only freeze.json here."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

import sympy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = '7e1f0083297f1ebe4b9e3ca6ead774023ff82ca4'
INPUTS = [
    'docs/target.md', 'docs/agent/mathematical-contract.md',
    'docs/agent/rules.md', 'docs/agent/repo-safety.md',
    'docs/early-rejection-20261005.md', 'PLAN.md',
    'docs/discovery-queue.json', 'docs/proof-graph.yaml',
    'docs/restriction-library.md', 'docs/literature-statements.yaml',
    'literature/external/zoladek-2008.txt',
    'literature/zoladek-2008-newton-puiseux-jacobian-topology47.pdf',
    'literature/external/heitmann-1990.txt',
    'research/experiments/source-first/zoladek-one-pole-repair-20261022/result.md',
    'research/experiments/source-first/zoladek-612-audit-20261021/full-text-20261022/result.md',
]
ARTIFACTS = ['check.py', 'checks.json', 'result.md', 'handoff.md', 'freeze.py']


def sha(data):
    return hashlib.sha256(data).hexdigest()


archive = subprocess.check_output(
    ['git', 'show', 'c63b7036:docs/proof-graph.yaml'], cwd=ROOT)
inputs = {p: sha((ROOT/p).read_bytes()) for p in INPUTS}
inputs['git:c63b7036:docs/proof-graph.yaml'] = sha(archive)
artifacts = {p: sha((HERE/p).read_bytes()) for p in ARTIFACTS}
path = HERE/'freeze.json'
if '--verify' in sys.argv:
    recorded = json.loads(path.read_text())
    assert recorded['inputs_sha256'] == inputs, 'input revision/hash mismatch'
    assert recorded['artifacts_sha256'] == artifacts, 'artifact hash mismatch'
    assert recorded['read_base_revision'] == BASE
    print('VERIFIED: all input and artifact hashes match freeze.json')
else:
    data = {'read_base_revision': BASE,
            'finish_revision': subprocess.check_output(
                ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
            'frozen_at_utc': datetime.now(timezone.utc).isoformat(),
            'python': sys.version.split()[0], 'sympy': sympy.__version__,
            'coefficient_field': 'Q(lambda), lambda=1 in the independent w-series oracle',
            'variable_order': ['V', 'T', 'z', 'w', 'x', 'y'],
            'localizations': 'rational controls in C(x,y); U={y!=0} = {T!=0}; no polynomial Keller claim',
            'scope': 'author-only exact reconstruction; BEFORE/AFTER unchanged',
            'inputs_sha256': inputs, 'artifacts_sha256': artifacts}
    path.write_text(json.dumps(data, indent=2)+'\n')
    print('FROZEN: 5 artifacts and 16 inputs; no shared files written')

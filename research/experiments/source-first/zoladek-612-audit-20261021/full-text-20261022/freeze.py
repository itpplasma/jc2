#!/usr/bin/env python3
"""Freeze this worker packet and the exact read-only local source inputs."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
BASE = 'f0db0d82fc87d6e67f612f3039343535e9328c91'
INPUTS = [
    'literature/zoladek-2008-newton-puiseux-jacobian-topology47.pdf',
    'literature/external/zoladek-2008.txt',
    'research/experiments/source-first/zoladek-612-audit-20261021/result.md',
    'research/experiments/source-first/mu4-exclusion-20261021/result.md',
    'docs/target.md', 'docs/agent/mathematical-contract.md',
    'docs/agent/rules.md', 'docs/literature-statements.yaml', 'PLAN.md',
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot():
    return {
        'read_base_revision': BASE,
        'status': 'VERIFIED exact checks; author-only proof audit',
        'verdict': 'GAP FOUND: independent one-pole scope gap; no 4.10 dependency',
        'sympy': sympy.__version__,
        'inputs': {name: digest(ROOT/name) for name in INPUTS},
        'files': {str(path.relative_to(HERE)): digest(path)
                  for path in sorted(HERE.rglob('*'))
                  if path.is_file() and path.name != 'freeze.json'},
        'scope': 'No global Keller counterexample, no accepted mu>=6 import, no finite-search universalization.',
    }


parser = argparse.ArgumentParser()
parser.add_argument('--verify', action='store_true')
args = parser.parse_args()
current = snapshot()
if args.verify:
    saved = json.loads((HERE/'freeze.json').read_text())
    assert current == saved, 'Frozen inputs or owned packet changed'
    print(f'VERIFIED: {len(current["files"])} owned files and {len(INPUTS)} local inputs match SHA256 freeze')
else:
    (HERE/'freeze.json').write_text(json.dumps(current, indent=2)+'\n')
    print(json.dumps(current['files'], indent=2))

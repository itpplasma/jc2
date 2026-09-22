#!/usr/bin/env python3
"""Independent finite fibre evaluation oracle, not a universal proof."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import sympy as sp

root = Path(__file__).resolve().parent.parent
freeze = json.loads((root / 'freeze.json').read_text())
for name, digest in freeze['files'].items():
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
patch = root / 'candidate.patch'
assert hashlib.sha256(patch.read_bytes()).hexdigest() == freeze['patch_sha256']
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(['git', 'apply', str(patch)], cwd=tmp, check=True)
    for name in freeze['files']:
        matches = list(Path(tmp).rglob(name))
        assert len(matches) == 1 and matches[0].read_bytes() == (root / name).read_bytes()

p = 2521
assert sp.isprime(p)
cases = [(2,2),(2,5),(3,2),(3,4),(4,3),(4,5),(5,6),(6,4),(6,7)]

def rank(rows, width):
    pivots = {}
    for row in rows:
        row = list(row)
        for i in range(width):
            if not row[i]:
                continue
            if i in pivots:
                scale = row[i]
                row = [(v-scale*w) % p for v,w in zip(row,pivots[i])]
            else:
                inv = pow(row[i], -1, p)
                pivots[i] = [(v*inv) % p for v in row]
                break
        if len(pivots) == width:
            return width
    return len(pivots)

records = []
X,Z,U = sp.symbols('X Z U')
for d,j in cases:
    # A resultant sees the finite branch divisor directly from the equation.
    f = X*Z**d-U-X**j  # b=-1
    disc = sp.discriminant(f,Z)
    expected = (-1)**((d-1)*(d-2)//2)*d**d*X**(d-1)*(U+X**j)**(d-1)
    assert sp.expand(disc-expected) == 0
    roots = {}
    for z in range(p):
        roots.setdefault(pow(z,d,p), []).append(z)
    for n in (1,2):
        exponents = [(n+1+k,d-1-h) for h in range(d)
                     for k in range(-1,h*(j-1)//d)]
        for c in (0,1,2):
            rows = []
            for x in range(1,p):
                value = (c+pow(x,j,p))*pow(x,-1,p) % p
                for z in roots.get(value,[]):
                    y = (z+1)*pow(pow(x,n,p),-1,p) % p
                    # Original plane fibre equation, not quotient normal forms.
                    assert (x*pow((pow(x,n,p)*y-1)%p,d,p)-pow(x,j,p)-c) % p == 0
                    rows.append([pow(x,A,p)*pow((pow(x,n,p)*y-1)%p,B,p)%p
                                 for A,B in exponents])
            observed = rank(rows,len(exponents))
            assert observed == len(exponents)
            # Negative control: a duplicate section must lose independence.
            mutated = [row+[row[0]] for row in rows]
            assert rank(mutated,len(exponents)+1) == len(exponents)
            records.append({'d':d,'j':j,'n':n,'c':c,'rank':observed})

result = {'status':'PASS', 'frozen_packet':'hashes and exact patch replay match',
          'field':f'F_{p}', 'parameters':'a=1,b=-1',
          'fibre_evaluation_cases':len(records), 'discriminants':len(cases),
          'negative_control':'duplicated section rejected in every case',
          'scope':'finite exact rank checks only; no all-parameter inference',
          'cases':records}
(root/'review-astra'/'oracle-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='cases'}))

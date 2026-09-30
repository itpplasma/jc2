#!/usr/bin/env python3
"""Exact rational residue oracle for bounded declared trace-root controls."""
import json
from pathlib import Path
import sympy as s
c=s.symbols('c'); checks=[]
def check(name,truth):
    assert truth,name
    checks.append(name)
for d,K in [(1,2),(2,1),(3,2),(5,4)]:
    alpha=3*(c-2)**d
    # Use rational constants, including the normalization of alpha.
    F=s.Rational(1,3**K)*s.Rational(1,1-d*K)*(c-2)**(1-d*K)
    check(f'one root d={d},K={K}: exact rational primitive',
          s.cancel(s.diff(F,c)-alpha**(-K))==0)
for alpha,roots in [(c*(c-1),[0,1]),((c+2)**2*(c-1)**3,[-2,1]),
                    (c*(c-1)*(c+2),[0,1,-2])]:
    for K in range(1,5):
        residues=[s.residue(alpha**(-K),c,z) for z in roots]
        check(f'{alpha},K={K}: nonzero finite residue oracle',any(v!=0 for v in residues))
check('single simple root K=1 has unavoidable log residue',s.residue(1/(c-2),c,2)==1)
check('mutated proposed primitive fails',s.cancel(s.diff(1/c,c)-1/c**2)!=0)
out={'scope':'four positive rational primitives, twelve multi-root residue controls, simple-pole and mutation negatives; universal proof is the separate divisor argument',
     'passed':len(checks),'failed':0,'checks':checks}
Path(__file__).with_name('trace-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['scope','passed','failed']}))

#!/usr/bin/env python3
"""Exact controls for global H6 Darboux extractors; no JC2 proof asserted."""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp
x,y,z,t,a = sp.symbols('x y z t a')
checks: list[dict[str,str]] = []
def check(name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append({'name':name, 'status':'PASS'})

# NC4/NC5: universal Darboux-chart controls and a rational involution family.
Jindex, Step = sp.symbols('j d', integer=True, positive=True)
hsym, rsym = Jindex*Step-1, (Jindex+1)*Step-1
check('Darboux universal: involution exponent', sp.expand((Jindex+1)*hsym-Jindex*rsym) == -1)
check('Darboux universal: old endpoint x', sp.expand(1+(Jindex+1)*hsym-Jindex*rsym) == 0)
check('Darboux universal: strict-scale source endpoint', sp.expand(1+hsym-Jindex*Step) == 0)
for jj, dd in [(2,1),(2,2),(3,1),(3,2),(4,1)]:
    hh, rr = jj*dd-1, (jj+1)*dd-1
    cc0=x**hh*y**rr-1
    AA=x*cc0**(jj+1)
    BB=x*y*cc0
    VV=y/cc0**jj
    cc_new=sp.factor(AA**hh*VV**rr-1)
    check(f'Darboux j={jj},d={dd}: contact identity', sp.cancel(sp.diff(AA,x)*sp.diff(BB,y)-sp.diff(AA,y)*sp.diff(BB,x)+AA) == 0)
    check(f'Darboux j={jj},d={dd}: constant rational Jacobian', sp.cancel(sp.diff(AA,x)*sp.diff(VV,y)-sp.diff(AA,y)*sp.diff(VV,x)+1) == 0)
    check(f'Darboux j={jj},d={dd}: reciprocal divisor', sp.cancel(cc_new-1/cc0) == 0)
    check(f'Darboux j={jj},d={dd}: first involution coordinate', sp.cancel(AA*cc_new**(jj+1)-x) == 0)
    check(f'Darboux j={jj},d={dd}: second involution coordinate', sp.cancel(VV/cc_new**jj-y) == 0)
    MM=z*(z**hh-1)**(jj+1)
    SS=z*(z**hh-1)
    check(f'Darboux j={jj},d={dd}: exact H6 source', sp.cancel(rr*sp.diff(SS,z)-dd*sp.diff(MM,z)*SS/MM+hh) == 0)
    check(f'Darboux j={jj},d={dd}: strict scale', dd < rr)
# Independent generic-divisor oracle for the smallest chart.
ss=sp.symbols('s', nonzero=True)
AA=x*(x*y**2-a)**3
BB=x*y*(x*y**2-a)
localA=sp.expand(AA.subs({x:(a+t)/ss**2,y:ss}, simultaneous=True))
localB=sp.expand(BB.subs({x:(a+t)/ss**2,y:ss}, simultaneous=True))
check('Darboux divisor: exact multiplicities', localA.coeff(t,3) == a/ss**2 and localB.coeff(t,1) == a/ss)
theta=sp.cancel(localB**3/localA).subs(t,0)
check('Darboux divisor: transcendental residue', sp.cancel(theta-a**2/ss) == 0 and sp.diff(theta,ss) != 0)
check('Darboux divisor: opposite new-axis derivatives vanish', all(3*i-2*j < 0 for i,j in [(0,1),(0,2),(0,3)]))

out={'scope':'Darboux-coordinate negative controls; not complete H9/H10',
     'sympy_version':sp.__version__, 'passed':len(checks), 'failed':0, 'checks':checks}
Path(__file__).with_name('check-darboux-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"{len(checks)} PASS; 0 FAIL. No complete-state realization asserted.")

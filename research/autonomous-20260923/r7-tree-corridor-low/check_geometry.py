#!/usr/bin/env python3
"""Exact implicit-equation oracle; no claim to certify topology or Keller data."""
import json
import sympy as s
from pathlib import Path
x,y,t=s.symbols('x y t', real=True)
e=s.Rational(1,16)
f=[y*y-x**3,(y-1)**2-e**2*(x-1)**3,(y+s.I)**2+e**2*(x+1)**3]
checks=[]
def test(name,condition):
    if not bool(condition): raise AssertionError(name)
    checks.append(name)
def real_roots(poly,lo,hi):
    z=s.expand(poly)
    re,im=s.expand_complex(z).as_real_imag()
    p=s.Poly(re,x,domain=s.QQ);q=s.Poly(im,x,domain=s.QQ)
    g=s.gcd(p,q)
    if g.is_zero: raise AssertionError('identically zero resultant')
    # Remove endpoints before exact Sturm count on closed interval.
    for endpoint in (lo,hi):
        while g.degree()>0 and g.eval(endpoint)==0:
            g=g.exquo(s.Poly(x-endpoint,x,domain=s.QQ))
    return int(g.count_roots(lo,hi))
params=[(t*t,t**3),(1+t*t,1+e*t**3),(-1+t*t,-s.I+s.I*e*t**3)]
for j in range(3):
    test(f'normalization_{j}',s.expand(f[j].subs({x:params[j][0],y:params[j][1]},simultaneous=True))==0)
    d=s.discriminant(f[j],y)
    for lo,hi in [(-1,0),(0,1)]:
        test(f'discriminant_{j}_{lo}_{hi}',real_roots(d,lo,hi)==0)
for j in range(3):
    for k in range(j+1,3):
        r=s.resultant(f[j],f[k],y)
        for lo,hi in [(-1,0),(0,1)]:
            test(f'no_intersection_{j}_{k}_{lo}_{hi}',real_roots(r,lo,hi)==0)
points=[(0,0),(1,1),(-1,-s.I)]
for q,(xx,yy) in enumerate(points):
    expected={0} if q==0 else {0,q}
    for j in range(3):
        val=s.simplify(f[j].subs({x:xx,y:yy}))
        test(f'incidence_{q}_{j}',(val==0)==(j in expected))
for j in (1,2):
    xx,yy=points[j]
    test(f'root_smooth_attachment_{j}',any(s.simplify(s.diff(f[0],v).subs({x:xx,y:yy}))!=0 for v in (x,y)))
    pull=s.Poly(s.expand(f[0].subs({x:params[j][0],y:params[j][1]},simultaneous=True)),t)
    order=min(m[0] for m,c in pull.terms() if c)
    test(f'contact_order_{j}',order==2)
    test(f'child_cusp_{j}',all(s.diff(p,t).subs(t,0)==0 for p in params[j]))
# A translated child no longer passes through the marked attachment.
mut=(y-s.Rational(17,16))**2-e**2*(x-1)**3
test('reject_detached_child_mutation',mut.subs({x:1,y:1})!=0)
# Independent squared rational bounds used for the small bridge and unused disks.
test('semicircle_child_radius',e**2*s.Rational(17,16)**3<s.Rational(1,8)**2)
test('unused_disk_radius',8*e**2<(s.Rational(1,4)-s.Rational(1,100))**2)
result={'status':'PASS','checks':len(checks),'epsilon':'1/16','names':checks,
        'scope':'Exact implicit geometry on the two real corridors; does not certify isotopy, source applicability, or realization.'}
Path(__file__).with_name('oracle.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'checks':len(checks)}))

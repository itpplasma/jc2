"""Independent finite behavioral checks in both actual plane charts.
QQ coefficients; no localization or floating point. Nonunit Groebner ideals
certify an actual complex critical point by Nullstellensatz. These samples
corroborate, but do not prove, the unbounded theorem in proof.md.
"""
import json
from pathlib import Path
import sympy as s
x,w,t=s.symbols('x w t')
cases=[('k0',w*w+w+1,0),('r0-m1',w*w+w+1,1),
       ('r1-m1',w*w+w,1),('r0-m3',w*w+w+1,2),
       ('r1-m3',w*w+w,2),('repeated-root',(w-1)**2,1),
       ('large-m',w*w+w+1,4),('boundary',w*w,1)]
records=[]
for name,p,k in cases:
    f=(1+4*x*x*w)*p+x*w**k
    degrees=[]
    for r in (0,1):
        wc=t*(x*x*t+2*r-1)
        fc=s.expand(f.subs(w,wc))
        gb=s.groebner([s.diff(fc,x),s.diff(fc,t)],t,x)
        assert not gb.contains(s.Integer(1)),(name,r)
        degrees.append([int(s.total_degree(g.as_expr())) for g in gb.polys])
    records.append(dict(case=name,p=str(p),k=k,proper_chart_ideal_degrees=degrees))
    print(name,'both chart critical ideals proper',flush=True)
# Positive controls: w and x+x²w are plane-submersions whose branch
# restrictions are nonconstant monomials; their chart critical ideals are 1.
for name,f in [('w',w),('x+x²w',x+x*x*w)]:
    for r in (0,1):
        fc=s.expand(f.subs(w,t*(x*x*t+2*r-1)))
        gb=s.groebner([s.diff(fc,x),s.diff(fc,t)],t,x)
        assert gb.contains(s.Integer(1)),(name,r)
    print(name,'positive submersion control',flush=True)
# Deliberate mutation: dropping the D multiplier can create a submersion
# with quadratic retained restriction, but the branch condition then fails.
f=w*w+x
assert s.groebner([s.diff(f,x),s.diff(f,w)],x,w).contains(s.Integer(1))
R=s.expand(f.subs(w,-1/(4*x*x)))
assert len(s.Add.make_args(s.expand(s.diff(R,x))))==2
print('w²+x mutation: plane submersion, branch obstruction survives',flush=True)
Path(__file__).with_name('results.json').write_text(json.dumps(records,indent=2)+'\n')

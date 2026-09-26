#!/usr/bin/env python3
"""Exact fork controls; no passport enumeration or source-existence test."""
from pathlib import Path
import json
import sympy as s
N=11
identity=tuple(range(N))
def cycle(*labels):
    p=list(identity)
    for i,j in zip(labels,labels[1:]+labels[:1]):
        p[i-1]=j-1
    return tuple(p)
def compose(p,q):
    return tuple(p[q[i]] for i in range(N))
def product(perms):
    out=identity
    for p in perms:
        out=compose(out,p)
    return out
def cycles(p):
    used=set();out=[]
    for i in range(N):
        if i in used:continue
        row=[];j=i
        while j not in used:
            used.add(j);row.append(j+1);j=p[j]
        out.append(row)
    return out
a=compose(cycle(1,2,3),cycle(4,5,6))
b=compose(cycle(2,7,5),cycle(3,4,8))
assert product([a,b,a])==product([b,a,b])
base=[a,b,cycle(1,9),cycle(1,10),cycle(1,11),cycle(1,2)]
assert cycles(product(base))==[[1,7,6,4,8],[2,11,10,9],[3,5]]
results=[]
for name,last,expected_g,expected_k in [
        ('rational four-polar',cycle(1,7),0,4),
        ('elliptic two-polar',cycle(1,2),1,2)]:
    gens=base+[last]
    # Independent orbit check on the generators, not on their product.
    reached={0};frontier=[0]
    while frontier:
        x=frontier.pop()
        for p in gens:
            y=p[x]
            if y not in reached:reached.add(y);frontier.append(y)
    assert len(reached)==11
    finite_ram=sum(N-len(cycles(p)) for p in gens)
    infinity=cycles(product(gens));k=len(infinity)
    rhs=-2*N+finite_ram+(N-k)
    assert finite_ram==13 and rhs==2*expected_g-2 and k==expected_k
    results.append(dict(control=name,finite_ramification=finite_ram,
                        infinity_product_cycles=infinity,genus=expected_g,poles=k))
assert [(g,k) for g in range(3) for k in range(1,5) if 2*g+k==4]==[(0,4),(1,2)]

# Independent rational-function controls for the cross-ratio bound's premises.
u=s.symbols('u')
def boundary_control(num,den):
    num,den=s.Poly(num,u),s.Poly(den,u)
    assert s.gcd(num,den).degree()==0
    fibres=[num,num-den,den]
    simple=all(p.degree()<=0 or s.gcd(p,p.diff()).degree()==0 for p in fibres)
    finite=sum(p.degree() for p in fibres)
    degree=max(num.degree(),den.degree())
    return dict(degree=degree,finite_boundary_degree=finite,
                infinity_boundary_degree=3*degree-finite,simple=simple)
controls={
    'linear':boundary_control(u,1),
    'quadratic_four_finite':boundary_control(u*u+s.Rational(1,2),1),
    'quadratic_five_finite':boundary_control(u*u+u+1,u),
    'cubic_exceeds_five':boundary_control(u**3+s.Rational(1,2),1),
    'double_zero_mutation':boundary_control(u*u,1),
}
assert controls['linear']['finite_boundary_degree']==2
assert controls['quadratic_four_finite']['finite_boundary_degree']==4
assert controls['quadratic_five_finite']['finite_boundary_degree']==5
assert all(controls[k]['simple'] for k in ('linear','quadratic_four_finite','quadratic_five_finite'))
assert controls['cubic_exceeds_five']['finite_boundary_degree']==6
assert not controls['double_zero_mutation']['simple']
# Local balanced-node cross-ratio plumbing: points a,b on the x side and
# x=s/c,s/d on the y side of xy=s. The boundary value is simple.
a0,b0,c0,d0,t=s.symbols('a b c d t',nonzero=True)
cross=((t/c0-t/d0)*(a0-b0))/((t/c0-a0)*(t/d0-b0))
first=s.factor(s.limit(cross/t,t,0))
assert s.simplify(first-(a0-b0)*(d0-c0)/(a0*b0*c0*d0))==0
out={'status':'PASS controls only','line_cover_controls':results,
     'cross_ratio_controls':controls,
     'scope':'No original-plane source, no relative mate, no special-fibre census constructed.'}
Path(__file__).with_name('check-output.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: exact degree-11 controls realize both numerical genus/polar alternatives.')
print('PASS: simple-boundary cross-ratio controls, degree-three rejection and repeated-zero mutation.')
print('PASS: local balanced-node cross-ratio has first-order boundary parameter.')

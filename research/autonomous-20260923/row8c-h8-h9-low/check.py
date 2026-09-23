"""Exact finite feasibility and Laurent-arc behavioral oracle; standard library."""
import json
from fractions import Fraction

rows=[]
for h in (8,9):
    data=[]
    for a in range(h):
        for b in range(h):
            c=h-3-7*a-4*b
            if c<0: continue
            p2=2+2*a; p3=2*p2-2+2*b; pn=4*p3-p2+2*c
            q2=3+3*a; q3=2*q2-3+3*b; qn=4*q3-q2+3*c
            assert (pn,qn)==(2*h,3*h)
            alive=max(min(p3//5,pn//19),min(q3//5,qn//19))>0
            # If 4i-19j=-pn and i-5j>=-p3, then j<=4p3-pn.
            # Thus this search is exhaustive, without a degree cutoff.
            allowed=[(i,j) for j in range(max(0,4*p3-pn+1))
                     for i in [(19*j-pn)//4]
                     if i>=0 and 4*i-19*j==-pn and i-5*j>=-p3]
            data.append(dict(m=[a,b,c],p3=p3,q3=q3,Q1_survives=alive,allowed_P_face=allowed))
            if alive: assert not allowed
    rows.append(dict(h=h,data=data))

# Behavioral oracle: evaluate actual Laurent polynomials on independent
# N arc (f,u)=(t^4,2t^-19), E3 arc (f,u)=(t,3t^-5).
def order(poly,a,b,c):
    out={}
    for (i,j),v in poly.items():
        k=a*i+b*j
        out[k]=out.get(k,Fraction(0))+v*Fraction(c)**j
    return min(k for k,v in out.items() if v)
controls=[]
for name,poly,expected in [
    ('h7 permitted support',{(6,2):1},(-14,-4)),
    ('h8 nearest support',{(15,4):1},(-16,-5)),
    ('h9 nearest support',{(5,2):1},(-18,-5)),
    ('larger permitted support',{(9,3):1},(-21,-6)),
    ('nonmonomial h8',{(15,4):1,(34,8):2},(-16,-6)),
    ('nonmonomial h9',{(5,2):1,(24,6):2},(-18,-6)),
]:
    got=(order(poly,4,-19,2),order(poly,1,-5,3))
    assert got==expected,(name,got)
    controls.append(dict(name=name,orders=got))
# Mutating E3 budget from 4 to 5 admits the h8/h9 nearest monomials.
assert all(-r['orders'][1]==5 for r in controls[1:3])
print(json.dumps(dict(twigs=rows,arc_controls=controls,status='PASS'),indent=2))

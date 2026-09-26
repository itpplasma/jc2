#!/usr/bin/env python3
"""Exact Laurent-polynomial controls; not a Keller-source verification."""
from math import comb, gcd
import json
from pathlib import Path

# Laurent monomials have exponent pair (t,z); coefficients are integers.
def add(a,b):
    c=a.copy()
    for p,v in b.items(): c[p]=c.get(p,0)+v
    return {p:v for p,v in c.items() if v}
def scale(a,c): return {p:c*v for p,v in a.items() if c*v}
def mul(a,b):
    c={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():
            p=(i+k,j+l); c[p]=c.get(p,0)+v*w
    return {p:v for p,v in c.items() if v}
def power(a,n):
    b={(0,0):1}
    for _ in range(n): b=mul(b,a)
    return b
def diff(a,j):
    out={}
    for p,v in a.items():
        if p[j]:
            q=list(p); q[j]-=1; out[tuple(q)]=p[j]*v
    return out
def orbit(e,k):
    x=0
    for length in range(1,e+1):
        x=(x+k)%e
        if x==0: return length
    raise AssertionError('nonclosing translation')

records=[]
for e,r,s in [(3,2,3),(2,3,5)]:
    d=r+s-1; c=(r-1)*(s-1)
    P={(r,0):1,(1-s,e):1}; Q={(s,0):1}
    jac=add(mul(diff(P,0),diff(Q,1)),scale(mul(diff(P,1),diff(Q,0)),-1))
    assert jac=={(0,e-1):-e*s}
    G=add(power(P,s),scale(power(Q,r),-1))
    assert min(j for i,j in G)==e
    assert {(i,j):v for (i,j),v in G.items() if j==e}=={(c,e):s}
    # Full factor product, independently expanded from z^e+t^d.
    factor_product=add(power({(0,e):1,(d,0):1},s),{(d*s,0):-1})
    assert G==mul({(s*(1-s),0):1},factor_product)
    # Retained quotient: Phi_s(1+z^e/t^d), s=3 or 5 prime.
    H={}
    base={(0,0):1,(-d,e):1}
    for j in range(s): H=add(H,power(base,j))
    product_from_cyclotomic=mul({(d*(s-1),e):1},H)
    assert product_from_cyclotomic==factor_product
    eta=add(mul({(-r,0):1},P),{(0,0):-1})
    assert eta=={(-d,e):1}
    transition=mul({(r*s,0):1},add(power(add({(0,0):1},eta),s),{(0,0):-1}))
    assert G==transition
    h=gcd(e,d); count=(s-1)*h; f=e//h
    assert e+count*f==e*s
    measured=orbit(e,d)
    assert measured>1
    records.append(dict(e=e,r=r,s=s,degree=e*s,Jacobian_coefficient=-e*s,
        missing_prime=[e,1],retained_prime_count=count,retained_residue_degree=f,
        places_per_normalized_prime=2,a_G_t_exponent=c,a_eta_t_exponent=-d,
        target_frame_t_exponent=-r*s,measured_fibre_order=measured,
        a_G_is_eth_power_over_Ct=(c%e==0),a_eta_is_eth_power_over_Ct=(d%e==0)))
# Positive and negative framing controls, independent by permutation iteration.
assert orbit(3,3)==1 and orbit(3,4)==3
assert orbit(2,8)==1 and orbit(2,8-15)==2
# Deliberate mutation: treating the G normal frame as the eta frame is rejected.
assert records[1]['a_G_is_eth_power_over_Ct'] != records[1]['a_eta_is_eth_power_over_Ct']
# Exact complete-P1 criterion examples: the omitted valuation is minus the sum.
for e,finite in [(2,[2,-4,6]),(3,[3,-6,9]),(5,[5,10,-20])]:
    assert all(v%e==0 for v in finite) and (-sum(finite))%e==0
out={'status':'PASS','controls':records,'mutated_frame_inference':'REJECTED',
     'scope':'Two exact localized finite maps and framed Kummer controls; not source admission.'}
Path(__file__).with_name('check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

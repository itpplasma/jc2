#!/usr/bin/env python3
"""Exact identity controls; never JC2 or independent-review certification."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as F
import json
import random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from transport import canonical_center, clean, complexity, flag, predicted_complexity, transport, validate

def lie_oracle(phi,d,e,a,b):
    """Exponentiate the triangular derivation without binomial()."""
    term=validate(phi,d,e)
    out=dict(term)
    step=0
    while True:
        step+=1
        term=clean({j-d:value*F(j,d)*F(a)/step for j,value in term.items() if j-d>=1-d})
        if not term:
            break
        for j,value in term.items():
            out[j]=out.get(j,F(0))+value
    out[0]=out.get(0,F(0))-F(b)
    return clean(out)

def run_checks():
    counts=Counter()
    def check(category,condition):
        if not condition:
            raise AssertionError(category)
        counts[category]+=1
    rng=random.Random(20261003)
    for d in range(2,13):
        for e in range(d+1,d+9):
            cases=[{e:F(2),2-d:F(3),1-d:F(5)},{e:F(1),1-d:F(1)},{e:F(1),e-d:F(2),0:F(7)}]
            for _ in range(3):
                phi={j:F(rng.randint(-4,4),rng.randint(1,3)) for j in range(1-d,e+1) if rng.randrange(4)==0}
                phi[e]=F(rng.randint(1,4))
                cases.append(phi)
            for phi in cases:
                phi=clean(phi)
                a,b,c,f=(F(rng.randint(-3,3),rng.randint(1,3)) for _ in range(4))
                moved=transport(phi,d,e,a,b)
                check('independent_lie_oracle',moved==lie_oracle(phi,d,e,a,b))
                check('group_law',transport(moved,d,e,c,f)==transport(phi,d,e,a+c,b+f))
                check('inverse_transport',transport(moved,d,e,-a,-b)==phi)
                check('full_characteristic_flag',flag(phi,d,e)==flag(moved,d,e))
                check('precritical_characteristic_flag',flag(phi,d,e,precritical=True)==flag(moved,d,e,precritical=True))
                a0,b0=canonical_center(phi,d,e)
                check('center_covariance',canonical_center(moved,d,e)==(a0-a,b0-b))
                canonical=transport(phi,d,e,a0,b0)
                check('canonical_coefficients',canonical.get(e-d,0)==0 and canonical.get(0,0)==0)
                for aa,bb in [(a0,b0),(a0+1,b0),(a0,b0+1),(a,b)]:
                    n=complexity(transport(phi,d,e,aa,bb),d,e)
                    check('complete_center_stratification',n==predicted_complexity(phi,d,e,aa,bb))
                    check('isolated_low_N_center',n>=d or (aa,bb)==(a0,b0))
    for d,e in [(6,9),(8,12),(10,15),(12,18)]:
        phi={e:F(1),2-d:F(3),1-d:F(5)}
        check('N_is_not_translation_invariant',complexity(phi,d,e)==2 and complexity(transport(phi,d,e,1,0),d,e)==e)
        check('three_center_strata',{complexity(transport(phi,d,e,a,b),d,e) for a,b in [(0,0),(0,1),(1,0)]}=={2,d,e})
    # These formal coefficients are not realizations of RNS Keller sources.
    import sympy as sp
    z=sp.Symbol('z')
    for d,e in [(2,3),(3,5),(4,7),(6,9),(8,12)]:
        phi={e:F(2),e-d:F(3),1-d:F(5),0:F(-1)}
        a,b=F(2,3),F(5,7)
        expr=sum(sp.Rational(v.numerator,v.denominator)*z**(-j)*(1+sp.Rational(a.numerator,a.denominator)*z**d)**sp.Rational(j,d) for j,v in phi.items())-sp.Rational(b.numerator,b.denominator)
        series=sp.expand(sp.series(expr,z,0,d).removeO())
        expected=sp.expand(sum(sp.Rational(v.numerator,v.denominator)*z**(-j) for j,v in transport(phi,d,e,a,b).items()))
        check('sympy_formal_series',sp.simplify(series-expected)==0)
    # Genuine automorphisms test only W transport and inverse identities.
    x,y,A,B,u,v=sp.symbols('x y A B u v')
    for k in range(2,6):
        for ell in range(2,5):
            P=x+y**k; Q=y+P**ell
            n,m=sp.degree(P,y),sp.degree(Q,y)
            J=sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x))
            W=n*P*sp.diff(Q,y)-m*Q*sp.diff(P,y)
            movedW=n*(P-A)*sp.diff(Q-B,y)-m*(Q-B)*sp.diff(P-A,y)
            check('Keller_W_translation',J==1 and sp.expand(movedW-W+n*A*sp.diff(Q,y)-m*B*sp.diff(P,y))==0)
            iy=v-u**ell; ix=u-iy**k
            forward=[sp.expand(P.subs({x:ix,y:iy},simultaneous=True)-u),sp.expand(Q.subs({x:ix,y:iy},simultaneous=True)-v)]
            backward=[sp.expand(ix.subs({u:P,v:Q},simultaneous=True)-x),sp.expand(iy.subs({u:P,v:Q},simultaneous=True)-y)]
            check('four_inverse_controls',all(t==0 for t in forward+backward))
            check('actual_Euler_degree_jump',sp.degree(sp.expand(movedW.subs({A:1,B:0})),y)==m-1)
    phi={9:F(1),-4:F(3),-5:F(5)}
    check('reject_N_invariance',complexity(phi,6,9)!=complexity(transport(phi,6,9,1,0),6,9))
    check('reject_integral_binomial',transport(phi,6,9,1,0)[3]==F(3,2)!=F(9))
    return {'status':'PASS','checks':sum(counts.values()),'categories':dict(sorted(counts.items())),
            'scope':'Finite identity and mutation controls; written theorem is author-only; independent mathematical review NOT RUN; JC2 OPEN'}

if __name__=='__main__':
    print(json.dumps(run_checks(),indent=2,sort_keys=True))

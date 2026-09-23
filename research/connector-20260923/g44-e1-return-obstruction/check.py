#!/usr/bin/env python3
"""Exact diagnostics for the G44 E1-return proof, not a proof review."""
from __future__ import annotations
from itertools import product
from math import comb
import hashlib
import json
from pathlib import Path
import sympy as sp

z, L, X, Y, x, y = sp.symbols('z L X Y x y')

def laurent_dict(expr: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> dict[tuple[int,int], sp.Expr]:
    out: dict[tuple[int,int], sp.Expr] = {}
    for term in sp.Add.make_args(sp.expand(expr)):
        powers = term.as_powers_dict()
        i,j = int(powers.get(a,0)),int(powers.get(b,0))
        c = sp.cancel(term/a**i/b**j)
        assert not c.has(a,b), (term,c)
        out[i,j]=sp.expand(out.get((i,j),0)+c)
    return {ij:c for ij,c in out.items() if c != 0}

def chart_checks() -> int:
    count=0
    for b3,lam,b2,b1 in product([sp.Rational(-2,3),sp.Integer(1),sp.Rational(5,2)],
                               [sp.Integer(0),sp.Integer(2),sp.Rational(-3,5)],
                               [sp.Integer(-1),sp.Rational(3,7)], [0,2]):
        b0=sp.Rational(4,5)
        xx=1/z+lam
        yy=-b3*z**2+(L-b2)*z**3-b1*z**4-b0*z**5
        root=-b3
        returned=sp.expand(xx**3*yy-root*xx)
        dd=laurent_dict(returned,z,L)
        assert min(i for i,j in dd)>=0
        assert sp.expand(returned.subs(z,0)-(L-b2-2*b3*lam))==0
        assert sp.limit((1/xx)/z,z,0)==1
        count+=1
    return count

def matrix_checks() -> list[dict[str,int]]:
    records=[]
    # A separate finite-support oracle: solve polynomiality constraints
    # coefficientwise after the reciprocal map, then directly substitute
    # the original, translated E1 chart in each solution family.
    for D,root,lam in product([2,3,4],[sp.Integer(1),sp.Rational(-2,3)],[0,2]):
        monomials=[(i,j) for j in range(D+1) for i in range(D+2*j)]
        cc=sp.symbols(f'c0:{len(monomials)}')
        face=X**D*(X**2*Y-root)**D
        H=face+sum(c*X**i*Y**j for c,(i,j) in zip(cc,monomials))
        # Construct the negative-x coefficient constraints by an independent
        # binomial monomial image, not a valuation inequality.
        image={}
        for (i,j),c in laurent_dict(H,X,Y).items():
            for k in range(j+1):
                ij=(-i+2*j+k,k)
                image[ij]=image.get(ij,0)+c*comb(j,k)*root**(j-k)
        equations=[sp.expand(c) for (i,j),c in image.items() if i<0 and c!=0]
        sol=sp.linsolve(equations,cc)
        assert sol != sp.EmptySet
        subs=dict(zip(cc,next(iter(sol))))
        Hfamily=sp.expand(H.subs(subs,simultaneous=True))
        # Actual E1 chart has nonzero translation, lower corrections and
        # independent residual variable; it is not the reciprocal chart.
        U=root*z**2+(L-sp.Rational(3,7))*z**3-2*z**4-sp.Rational(4,5)*z**5
        actual=sp.expand(Hfamily.subs({X:1/z+lam,Y:U},simultaneous=True))
        dd=laurent_dict(actual,z,L)
        assert all(i>=0 for i,j in dd), (D,root,lam)
        # Deliberately use a wrong root in the actual source: its top
        # z^-D coefficient must survive independently of lower weights.
        wrong=sp.expand(H.subs({X:1/z+lam,Y:(root+1)*z**2+L*z**3},simultaneous=True))
        ww=laurent_dict(wrong,z,L)
        assert ww.get((-D,0),0)==1
        assert all(i>=-D for i,j in ww)
        records.append({'D':D,'unknowns':len(cc),'constraints':len(equations),
                        'translation':lam,'root_numerator':int(sp.numer(root)),
                        'root_denominator':int(sp.denom(root))})
    return records

def controls() -> int:
    n=0
    for D,p in [(2,1),(3,2),(6,2),(22,2),(33,3)]:
        root=sp.Rational(2,3)
        H=X**D*(X**2*Y-root)**D+X**p
        transformed=sp.expand(H.subs({X:1/x,Y:x**3*y+root*x**2},simultaneous=True))
        assert sp.expand(transformed-y**D-x**(-p))==0
        assert min(i for i,j in laurent_dict(transformed,x,y))==-p
        Hregular=H-X**p+1
        good=sp.expand(Hregular.subs({X:1/x,Y:x**3*y+root*x**2},simultaneous=True))
        assert good==y**D+1
        # Wrong root introduces the highest pole rather than removing it.
        bad=sp.expand(H.subs({X:1/x,Y:x**3*y+(root+1)*x**2},simultaneous=True))
        assert laurent_dict(bad,x,y).get((-D,0),0)==1
        n+=3
    # Without G3, the f^4 correction makes Y have order 1, outside the lemma.
    beta4=3
    raw_u=-beta4*z+z**3*L
    assert min(i for i,j in laurent_dict(raw_u,z,L))==1
    assert min(i for i,j in laurent_dict(sp.expand(z**-3*raw_u-z**-1),z,L))==-2
    return n+1

if __name__=='__main__':
    ans={'status':'PASS (exact diagnostics, not independent mathematical review)',
         'chart_cases':chart_checks(),
         'finite_support_matrix_cases':matrix_checks(),
         'control_checks':controls(),
         'arithmetic':{'G44_u_degrees':[22,33], 'after_exclusion_min_even_d':24,
                       'NQ_min_m1':11,'NQ_lower_bound':3+7*11},
         'sympy_version':sp.__version__,
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(ans,indent=2))

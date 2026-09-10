#!/usr/bin/env python3
"""Replay finite dual certificates against ALL monomial ideal multiples.

Independent of the modular search and its Macaulay matrix enumeration.
No external code reused. Requires SymPy; run without Python -O.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sympy as sp


def main() -> None:
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    base=Path(__file__).resolve().parent
    data=json.loads((base/'quartic-functionals.json').read_text())
    x,y,e=sp.symbols('x y e')
    a={};b={}
    for n in range(2,5):
        for i in range(n,-1,-1):
            a[i,n-i]=sp.Symbol(f'a{i}{n-i}')
            b[i,n-i]=sp.Symbol(f'b{i}{n-i}')
    variables=tuple(a.values())+tuple(b.values())
    symbols={str(v):v for v in variables}
    H={n:sp.Matrix([sum(c[i,j]*x**i*y**j for i,j in c if i+j==n) for c in (a,b)]) for n in range(2,5)}
    F=sp.Matrix([x,y])+H[2]+H[3]+H[4]
    original=list(sp.Poly(sp.expand(F.jacobian([x,y]).det()-1),x,y).terms())
    assert len(original)==27
    # Taylor expansion of the vector inverse at (0,t), independently of the
    # search script's truncated-series convolution implementation.
    origin={x:0,y:1}
    A=H[2].jacobian([x,y]).subs(origin)
    B=H[3].jacobian([x,y]).subs(origin)
    h2=H[2].subs(origin)
    v2=-h2
    v3=A*h2-H[3].subs(origin)
    v4=-A*v3-H[2].subs({x:v2[0],y:v2[1]},simultaneous=True)+B*h2-H[4].subs(origin)
    r=sp.expand((A*v4)[1]+2*b[2,0]*v2[0]*v3[0]+b[1,1]*(v2[0]*v3[1]+v2[1]*v3[0])+2*b[0,2]*v2[1]*v3[1]+(B*v3)[1]+b[2,1]*v2[0]**2+2*b[1,2]*v2[0]*v2[1]+3*b[0,3]*v2[1]**2+b[1,3]*v2[0]+4*b[0,4]*v2[1])
    assert len(sp.Poly(r,*variables).terms())==22
    reports=[]
    for record in data['certificates']:
        functional={}
        for monomial,value in record['functional']:
            terms=sp.Poly(sp.sympify(monomial,locals=symbols),*variables).terms()
            assert len(terms)==1 and terms[0][1]==1
            powers=terms[0][0]
            assert powers not in functional
            functional[powers]=sp.Rational(value)
        checked=0
        for _,generator in original:
            terms=sp.Poly(generator,*variables).as_dict()
            # If Lambda(m*J) can be nonzero, one monomial of J must divide
            # a monomial in Lambda's finite support. Enumerate exactly those
            # quotients; every other multiple has pairing zero by support.
            multipliers=set()
            for dest in functional:
                for term in terms:
                    if all(i<=j for i,j in zip(term,dest)):
                        multipliers.add(tuple(j-i for i,j in zip(term,dest)))
            for multiplier in multipliers:
                value=sum(coeff*functional.get(tuple(i+j for i,j in zip(term,multiplier)),0) for term,coeff in terms.items())
                assert value==0, ('nonzero ideal pairing',multiplier,value)
                checked+=1
        target=sp.Poly(sp.expand(r**record['exponent']),*variables).as_dict()
        pairing=sum(c*functional.get(term,0) for term,c in target.items())
        assert pairing==record['pairing'] and pairing!=0
        reports.append({'exponent':record['exponent'],'functional_terms':len(functional),'possibly_nonzero_generator_multiples':checked,'pairing':str(pairing),'status':'FULL_IDEAL_NONMEMBERSHIP'})
    # A genuine degree-four Keller family over a nonreduced Q-algebra.
    P=x+y*y-3*e*x*y*y+sp.Rational(27,4)*e*e*x*x*y*y
    Q=y+e*y**3-sp.Rational(9,2)*e*e*x*y**3
    determinant=sp.expand(sp.Matrix([P,Q]).jacobian([x,y]).det()-1)
    assert sp.expand(determinant+sp.Rational(27,2)*e**3*x*y**4*(9*e*x-4))==0
    substitution={v:0 for v in variables}
    substitution.update({a[0,2]:1,a[1,2]:-3*e,a[2,2]:sp.Rational(27,4)*e*e,b[0,3]:e,b[1,3]:-sp.Rational(9,2)*e*e})
    assert sp.expand(r.subs(substitution)-sp.Rational(3,2)*e*e)==0
    print(json.dumps({'status':'EXACT_QUARTIC_REPLAY_PASS','certificates':reports,'all_original_generators':27,'nonreduced_control':'det=1 mod e^3; r=3e^2/2 nonzero','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'data_sha256':hashlib.sha256((base/'quartic-functionals.json').read_bytes()).hexdigest(),'scope':'Nonmembership for powers 1 and 2, not failure of radical membership; self-replay, not independent review.'},indent=2))

if __name__=='__main__':
    main()

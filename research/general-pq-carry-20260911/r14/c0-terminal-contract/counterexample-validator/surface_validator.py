#!/usr/bin/env python3
"""X2 B4 sufficient-construction validator; no single-bracket pair is known here.

Input: {field, F, G}. Each surface term has powers [q,w,r] with nonnegative
integers and w exponent <=1, plus an exact coefficient. Field syntax is the
same as validate.py. Output includes the decoded native coefficient lists,
full bracket residual and two-evaluator native collision verdict. Exit 0 is
reserved for an actual terminal certificate, never a sum of brackets.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import sympy as s
from validate import Field, validate

q,w,r,x,y=s.symbols('q w r x y')
N=4


def surface_bracket(F,G,n=N):
    return s.expand((2*w-1)*(s.diff(F,q)*s.diff(G,r)-s.diff(F,r)*s.diff(G,q))
        +q**n*(s.diff(F,q)*s.diff(G,w)-s.diff(F,w)*s.diff(G,q))
        +n*r*q**(n-1)*(s.diff(F,w)*s.diff(G,r)-s.diff(F,r)*s.diff(G,w)))


def normal_form(expr,field,n=N):
    expr=field.reduce_expr(expr,q,w,r)
    domain=s.QQ.poly_ring(q,r,field.a)
    return s.rem(s.Poly(expr,w,domain=domain),s.Poly(w*w-w-q**n*r,w,domain=domain)).as_expr().expand()


def parse_surface(rows,field):
    if not isinstance(rows,list):
        raise ValueError('Surface polynomial must be a coefficient list')
    used=set();out=s.Integer(0)
    for term in rows:
        if not isinstance(term,dict) or set(term)!={'powers','coefficient'}:
            raise ValueError('Surface terms need powers and coefficient only')
        p=term['powers']
        if not isinstance(p,list) or len(p)!=3 or any(type(i) is not int or i<0 for i in p) or p[1]>1:
            raise ValueError('Use nonnegative [q,w,r] exponents in monic normal form w<=1')
        if tuple(p) in used:
            raise ValueError('Duplicate surface monomial')
        used.add(tuple(p))
        out+=field.expr(field.coeff(term['coefficient']))*q**p[0]*w**p[1]*r**p[2]
    return s.expand(out)


def native_rows(expr,field):
    poly=s.Poly(field.reduce_expr(s.expand(expr),x,y),x,y,domain=s.QQ.poly_ring(field.a))
    out=[]
    for powers,coef in poly.terms():
        cc=s.Poly(coef,field.a,domain=s.QQ)
        if cc.is_zero:
            continue
        vector=[str(cc.nth(i)) for i in range(field.n)]
        if any(cc.nth(i)!=0 for i in range(field.n,cc.degree()+1)):
            raise ValueError('Nonreduced coefficient outside the declared number field')
        coefficient=vector[0] if field.n==1 else vector
        out.append({'powers':list(powers),'coefficient':coefficient})
    return out


def phi(n=N):
    D=1+x**n*y
    return {q:s.expand(x*D),w:s.expand(D**n),
            r:sum(s.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))}


def validate_surface(payload):
    if not isinstance(payload,dict) or set(payload)!={'field','F','G'}:
        raise ValueError('Input fields must be field,F,G')
    field=Field(payload['field'])
    FF,GG=(parse_surface(payload[name],field) for name in ('F','G'))
    residual=normal_form(surface_bracket(FF,GG)-1,field)
    image=phi()
    P=s.expand(FF.subs(image,simultaneous=True)/N)
    Q=s.expand(GG.subs(image,simultaneous=True))
    native={'field':payload['field'],'P':native_rows(P,field),'Q':native_rows(Q,field),'kappa':'1',
            'witness':{'type':'collision','points':[['1','0'],['-1','-2']]}}
    verdict=validate(native)
    accepted=bool(residual==0 and verdict['terminal_certificate'])
    return {'status':'VERIFIED_COUNTEREXAMPLE' if accepted else 'REJECTED',
            'terminal_certificate':accepted,'bracket_one':residual==0,'bracket_residual':str(residual),
            'native':native,'native_validation':verdict,
            'scope':'B4 sufficient family only; no universal coverage claim'}


def bounded_coefficient_system(f_support,g_support):
    """Every coefficient of the full normal-form bracket, no H6 constraints."""
    def polynomial(support,label):
        support=list(support)
        if not support or len(support)!=len(set(support)):
            raise ValueError('Need a nonempty support without duplicates')
        if any(len(m)!=3 or any(type(i) is not int or i<0 for i in m) or m[1]>1 for m in support):
            raise ValueError('Normal-form support [q,w,r] with w<=1 required')
        cs=s.symbols(f'{label}0:{len(support)}')
        return sum(c*q**i*w**j*r**k for c,(i,j,k) in zip(cs,support)),cs
    F,fc=polynomial(f_support,'f');G,gc=polynomial(g_support,'g')
    domain=s.QQ.poly_ring(q,r,*fc,*gc)
    residual=s.rem(s.Poly(surface_bracket(F,G)-1,w,domain=domain),
                   s.Poly(w*w-w-q**N*r,w,domain=domain)).as_expr().expand()
    rows=dict(s.Poly(residual,q,w,r).terms())
    rows.setdefault((0,0,0),s.Integer(0))
    return F,G,fc,gc,rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path)
    args=ap.parse_args()
    try:
        result=validate_surface(json.loads(args.input.read_text()))
    except (ValueError,TypeError,KeyError,ZeroDivisionError,s.PolynomialError) as exc:
        result={'status':'UNVERIFIED','terminal_certificate':False,'reason':str(exc)}
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if result['terminal_certificate'] else 2

if __name__=='__main__':sys.exit(main())

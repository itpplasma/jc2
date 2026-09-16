#!/usr/bin/env python3
"""Fail-closed exact collision validator. Supports QQ and explicit number fields.

No eval/sympify on user strings. Coefficients are rational strings, or rational
coefficient vectors in an explicitly presented monic irreducible number field.
Generic-degree certificates are NOT implemented: they return UNVERIFIED.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys
import sympy as s


class Field:
    def __init__(self, spec: dict):
        self.a = s.Symbol('a')
        if spec == {'type': 'QQ'}:
            self.mod = None
            self.n = 1
        elif spec.get('type') == 'number_field' and set(spec) == {'type', 'minimal_polynomial'}:
            self.mod = tuple(self.rational(v) for v in spec['minimal_polynomial'])
            if len(self.mod) < 3 or self.mod[-1] != 1:
                raise ValueError('Need a monic minimal polynomial of degree >=2')
            self.n = len(self.mod) - 1
            mp = s.Poly(sum(self.symq(c)*self.a**i for i,c in enumerate(self.mod)), self.a, domain=s.QQ)
            if not mp.is_irreducible:
                raise ValueError('Number-field polynomial must be irreducible over QQ')
        else:
            raise ValueError('Unsupported or ambiguous exact field')
        self.zero = (F(0),)*self.n
        self.one = (F(1),)+(F(0),)*(self.n-1)

    @staticmethod
    def rational(v):
        if isinstance(v, bool) or not isinstance(v, (int, str)):
            raise ValueError('Exact rational integer/string required; floats prohibited')
        if isinstance(v, str) and any(c not in '+-0123456789/' for c in v):
            raise ValueError('Rational syntax is integer or numerator/denominator')
        return F(v)

    @staticmethod
    def symq(v):
        return s.Rational(v.numerator, v.denominator)

    def coeff(self, value):
        if isinstance(value, list):
            if len(value) > self.n:
                raise ValueError('Noncanonical number-field coefficient vector')
            out = tuple(self.rational(v) for v in value)
            return out+(F(0),)*(self.n-len(out))
        return (self.rational(value),)+(F(0),)*(self.n-1)

    def add(self, a, b):
        return tuple(x+y for x,y in zip(a,b))

    def scale(self, a, k):
        return tuple(k*x for x in a)

    def mul(self, a, b):
        v = [F(0)]*(2*self.n-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                v[i+j] += x*y
        if self.mod is not None:
            for i in range(len(v)-1, self.n-1, -1):
                c = v[i]
                for j in range(self.n):
                    v[i-self.n+j] -= c*self.mod[j]
        return tuple(v[:self.n])

    def power(self, a, n):
        out = self.one
        while n:
            if n & 1:
                out = self.mul(out,a)
            a = self.mul(a,a)
            n //= 2
        return out

    def expr(self, a):
        return sum(self.symq(v)*self.a**i for i,v in enumerate(a))

    def reduce_expr(self, expr, *variables):
        # Independent SymPy reduction, not the manual field multiplication.
        expr = s.expand(expr)
        if self.mod is None:
            return expr
        domain = s.QQ.poly_ring(*variables) if variables else s.QQ
        mp = s.Poly(sum(self.symq(v)*self.a**i for i,v in enumerate(self.mod)), self.a, domain=domain)
        return s.rem(s.Poly(expr,self.a,domain=domain),mp).as_expr().expand()


def parse_poly(rows, field):
    out = {}
    if not isinstance(rows,list):
        raise ValueError('Polynomial must be a coefficient list')
    for row in rows:
        if not isinstance(row,dict) or set(row) != {'powers','coefficient'}:
            raise ValueError('A term must have powers and coefficient only')
        powers = row['powers']
        if not isinstance(powers,list) or len(powers) != 2 or any(type(e) is not int or e < 0 for e in powers):
            raise ValueError('Polynomial exponents must be two nonnegative integers')
        key = tuple(powers)
        if key in out:
            raise ValueError('Duplicate monomial; normalize coefficient list first')
        out[key] = field.coeff(row['coefficient'])
    return {m:c for m,c in out.items() if c != field.zero}


def native_jacobian(p,q,k):
    """Evaluator 1: sparse coefficient convolution, no differentiation CAS."""
    out = {}
    for (i,j),a in p.items():
        for (h,l),b in q.items():
            scalar = i*l-j*h
            if scalar:
                mon = i+h-1,j+l-1
                out[mon] = k.add(out.get(mon,k.zero),k.scale(k.mul(a,b),scalar))
    return {m:c for m,c in out.items() if c != k.zero}


def evaluate(p,point,k):
    out = k.zero
    for (i,j),c in p.items():
        out = k.add(out,k.mul(c,k.mul(k.power(point[0],i),k.power(point[1],j))))
    return out


def expression(p,k,x,y):
    return sum((k.expr(c)*x**i*y**j for (i,j),c in p.items()), s.Integer(0))


def validate(payload):
    if set(payload) != {'field','P','Q','kappa','witness'}:
        raise ValueError('Top-level fields must be field,P,Q,kappa,witness')
    k = Field(payload['field'])
    p,q = parse_poly(payload['P'],k),parse_poly(payload['Q'],k)
    kap = k.coeff(payload['kappa'])
    x,y = s.symbols('x y')
    pe,qe = expression(p,k,x,y),expression(q,k,x,y)
    j1 = native_jacobian(p,q,k)
    j2 = k.reduce_expr(s.diff(pe,x)*s.diff(qe,y)-s.diff(pe,y)*s.diff(qe,x),x,y)
    j1e = expression(j1,k,x,y)
    agree = k.reduce_expr(j1e-j2,x,y) == 0
    keller = kap != k.zero and j1 == {(0,0):kap} and k.reduce_expr(j2-k.expr(kap),x,y) == 0
    result = {'status':'REJECTED','field_verified':True,'jacobian_evaluators_agree':agree,'constant_nonzero_jacobian':keller,'jacobian':str(j2),'collision_evaluators_agree':None,'distinct_points':None,'equal_images':None,'terminal_certificate':False}
    w = payload['witness']
    if w.get('type') != 'collision':
        result.update(status='UNVERIFIED',reason='Only exact collision witnesses are implemented; generic-degree certificates need independent elimination review')
        return result
    if set(w) != {'type','points'} or not isinstance(w['points'],list) or len(w['points']) != 2 or any(not isinstance(pt,list) or len(pt)!=2 for pt in w['points']):
        raise ValueError('Need exactly two exact source points')
    points = [tuple(k.coeff(c) for c in pt) for pt in w['points']]
    vals1 = [tuple(evaluate(f,pt,k) for f in (p,q)) for pt in points]
    vals2 = [tuple(k.reduce_expr(f.subs({x:k.expr(pt[0]),y:k.expr(pt[1])},simultaneous=True)) for f in (pe,qe)) for pt in points]
    collision_agree = all(k.reduce_expr(k.expr(vals1[i][j])-vals2[i][j]) == 0 for i in range(2) for j in range(2))
    distinct = points[0] != points[1]
    equal = vals1[0] == vals1[1] and all(k.reduce_expr(vals2[0][j]-vals2[1][j]) == 0 for j in range(2))
    accepted = bool(agree and keller and collision_agree and distinct and equal)
    result.update(status='VERIFIED_COUNTEREXAMPLE' if accepted else 'REJECTED',collision_evaluators_agree=collision_agree,distinct_points=distinct,equal_images=equal,terminal_certificate=accepted)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path)
    args = ap.parse_args()
    try:
        result = validate(json.loads(args.input.read_text()))
    except (ValueError,TypeError,KeyError,ZeroDivisionError,s.PolynomialError) as exc:
        result = {'status':'UNVERIFIED','terminal_certificate':False,'reason':str(exc)}
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0 if result['terminal_certificate'] else 2

if __name__ == '__main__':
    sys.exit(main())

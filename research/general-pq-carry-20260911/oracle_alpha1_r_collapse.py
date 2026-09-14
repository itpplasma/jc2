"""Independent exact Laurent-polynomial oracle; standard library only.

This file imports neither SymPy nor the proof/checker implementation.  Negative
exponents are allowed in both variables. Coefficients are rational numbers.
"""
from fractions import Fraction
from typing import Dict, Tuple

Exponent = Tuple[int, int]
Poly = Dict[Exponent, Fraction]


def clean(p: Poly) -> Poly:
    return {e: Fraction(c) for e, c in p.items() if c}


def add(*ps: Poly) -> Poly:
    out: Poly = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, Fraction(0)) + c
    return clean(out)


def scale(p: Poly, c: Fraction) -> Poly:
    return clean({e: Fraction(c) * v for e, v in p.items()})


def mul(p: Poly, q: Poly, min_w=None) -> Poly:
    out: Poly = {}
    for (i,j), a in p.items():
        for (k,l), b in q.items():
            if min_w is not None and j+l < min_w:
                continue
            e = (i+k, j+l)
            out[e] = out.get(e, Fraction(0)) + a*b
    return clean(out)


def power(p: Poly, n: int) -> Poly:
    if n < 0:
        raise ValueError('Polynomial power must be nonnegative.')
    out: Poly = {(0,0): Fraction(1)}
    while n:
        if n & 1:
            out = mul(out, p)
        p = mul(p,p)
        n //= 2
    return out


def derivative(p: Poly, axis: int) -> Poly:
    out: Poly = {}
    for e, a in p.items():
        i = e[axis]
        if i:
            f = list(e)
            f[axis] -= 1
            out[tuple(f)] = a*i
    return clean(out)


def jacobian(p: Poly, q: Poly) -> Poly:
    return add(mul(derivative(p,0),derivative(q,1)),
               scale(mul(derivative(p,1),derivative(q,0)), -1))


def monomial(i: int, j: int, c=1) -> Poly:
    return clean({(i,j): Fraction(c)})


def fractional_projection(f: Poly, b: int, m: int, k: int,
                          epsilon: int = 1, min_w: int = 0) -> Poly:
    """Finite binomial extraction of F^(k/m), retaining w >= min_w.

    Uses only independent dictionary arithmetic. The caller supplies the
    literal unique leading term epsilon^m r^m w^(bm).
    """
    if not f or max(j for _,j in f) != b*m:
        raise ValueError('Wrong w degree.')
    top = {e:c for e,c in f.items() if e[1] == b*m}
    if top != monomial(m,b*m,epsilon**m):
        raise ValueError('Wrong highest w row.')
    root_top = monomial(k,b*k,Fraction(epsilon)**k)
    limit = b*k-min_w
    if limit < 0:
        return {}
    unit = mul(f, monomial(-m,-b*m,Fraction(1,epsilon**m)))
    e = add(unit,monomial(0,0,-1))
    if any(j >= 0 for _,j in e):
        raise ValueError('Not a strictly negative-w unit.')
    out: Poly = {}
    term: Poly = monomial(0,0)
    coef = Fraction(1)
    exponent = Fraction(k,m)
    for h in range(limit+1):
        out = add(out,scale(mul(root_top,term),coef))
        if not term:
            break
        term = mul(term,e,min_w=-limit)
        coef *= (exponent-h)/Fraction(h+1)
    return {e:c for e,c in out.items() if e[1] >= min_w}


def weight(p: Poly, a: int, c: int):
    return max((a*i+c*j for i,j in p), default=None)


def face(p: Poly, a: int, c: int) -> Poly:
    d = weight(p,a,c)
    return {e:q for e,q in p.items() if a*e[0]+c*e[1] == d}


def rational_rank(rows):
    """Gauss elimination over Fraction, independent of symbolic libraries."""
    if not rows:
        return 0
    a = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank,len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank],a[pivot] = a[pivot],a[rank]
        z = a[rank][col]
        a[rank] = [x/z for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                z = a[i][col]
                a[i] = [x-z*y for x,y in zip(a[i],a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank

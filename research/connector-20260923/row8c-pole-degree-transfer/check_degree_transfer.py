#!/usr/bin/env python3
"""Exact rational checks; the general degree theorem is proved in proof.md.

No mate cutoff or sampled equality is used as mathematical evidence of JC2.
The linear oracle substitutes generic source polynomials directly into E1.
"""
from __future__ import annotations
from collections import defaultdict
from math import comb, gcd
import json
import sympy as sp


def mul(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    out: dict[int, int] = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i+j] += x*y
    return {i: x for i,x in out.items() if x}


def oracle(a: int, r: int, beta: dict[int, int]) -> dict:
    # Include polynomial coefficients above the claimed degree ceiling.
    cap = a + 3*r + 3
    columns = [(i,j) for j in range(r+1) for i in range(cap+1)]
    powers = [{0: 1}]
    for _ in range(r):
        powers.append(mul(powers[-1], beta))
    eq: dict[tuple[int,int], dict[int,int]] = {}
    for col,(i,j) in enumerate(columns):
        for k in range(j+1):
            for b,c in powers[j-k].items():
                # f^i u^j at f=z^-1,u=z^3 L-z^5 beta(z^-1).
                z = -i + 3*k + 5*(j-k) - b
                if z < -a:
                    row = eq.setdefault((z,k), {})
                    row[col] = row.get(col,0) + comb(j,k)*(-1)**(j-k)*c
    matrix = sp.MutableSparseMatrix(len(eq),len(columns),{})
    for row, entries in enumerate(eq.values()):
        for col,value in entries.items():
            matrix[row,col] = value
    rr,pivots = matrix.rref()
    free = sorted(set(range(len(columns)))-set(pivots))
    pivot_rows = {p:i for i,p in enumerate(pivots)}
    forbidden = [j for j,(i,k) in enumerate(columns) if i+k > a+4*r]
    for j in forbidden:
        assert j in pivot_rows, (a,r,beta,columns[j],'free forbidden coefficient')
        assert all(rr[pivot_rows[j],k] == 0 for k in free), (a,r,beta,columns[j])
    return {'a':a,'r':r,'beta':beta,'columns':len(columns),
            'constraints':len(eq),'dimension':len(free),
            'forbidden_coefficients_vanish':True}


def main() -> None:
    cases = []
    for a in (2,3):
        for r in range(1,6):
            for beta in ({}, {2:1}, {4:1}, {1:1,3:2,4:-3}):
                cases.append(oracle(a,r,beta))
    f,u,z,L = sp.symbols('f u z L')
    corrected = (f**3*u+f**2).subs({f:1/z,u:z**3*L-z}, simultaneous=True)
    assert sp.expand(corrected) == L
    # Genuine polynomial automorphisms with arbitrarily selectable mate degree.
    positives = []
    P = f + u**2
    for n in (2,17,61):
        Q = u + P**n
        J = sp.diff(P,f)*sp.diff(Q,u)-sp.diff(P,u)*sp.diff(Q,f)
        assert sp.expand(J) == 1
        assert sp.expand(Q-P**n) == u
        positives.append({'mate_power':n,'jacobian':1,'after_shear':'u'})
    # Arithmetic sanity oracle, not a replacement for the divisor proof.
    for m in range(1,32):
        for n in range(1,501):
            if gcd(m,n) >= 16:
                assert n % m == 0
    degree = lambda a,p: a + 4*((p+4*a)//7)
    assert degree(2,38)==26 and degree(3,57)==39
    assert degree(2,47)==30 and degree(2,48)==34
    assert degree(3,43)==31 and degree(3,44)==35
    assert degree(2,180)==106 and degree(3,176)==107
    assert degree(2,181)==110 and degree(3,177)==111
    for h in range(3,59):
        assert max(degree(2,2*h),degree(3,3*h)) < 108
    assert (degree(2,116),degree(3,174)) == (70,107)
    assert (degree(2,118),degree(3,177)) == (74,111)
    cubic = f+u**3+u
    assert sp.diff(cubic,f) == 1
    assert sp.discriminant(cubic-sp.Symbol('t'),u) == -27*f**2+54*f*sp.Symbol('t')-27*sp.Symbol('t')**2-4
    assert 23*((72-2+3)//4)-4*72 == 126
    assert 23*((108-3+3)//4)-4*108 == 189
    out = {'rational_kernel_cases':len(cases),'cases':cases,
           'corrected_beta4_parameter':'L','positive_controls':positives,
           'bounds':{'pN38':26,'pN47':30,'pN48':34,'qN57':39,'pN180':106,'qN176':107,'h58':[70,107],'h59':[74,111]},
           'status':'PASS; exact checks only, not an independent review'}
    print(json.dumps(out,indent=2))

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Layer-1 (t-order n=-14) Keller consistency test for the section-5 control.
m=2, c=1. Leading: a_{-6}=B^6(B-1)^4 (r_P=6), b_{-9}=B^9(B-1)^6 (r_Q=9).
Next layer: a_{-5}(B) [P, k=-5], b_{-8}(B) [Q, l=-8].
CONE lower bound: n_min(-5)=3, n_min(-8)=4.
E-pole(2,3) order bound: ord_1(a_{-5})>=3, ord_1(b_{-8})>=5.
So minimal-degree ansatz: a_{-5}=B^3(B-1)^3*p1(B), b_{-8}=B^4(B-1)^5*p2(B).
K equation at n=-14 (only pairs (k,l)=(-6,-8),(-5,-9)):
  (-6) a6 b8' - (-8) a6' b8 + (-5) a5 b9' - (-9) a5' b9 = 0
"""
import sympy as sp

B = sp.symbols('B')
a6 = B**6*(B-1)**4
b9 = B**9*(B-1)**6

def run(deg1, deg2):
    p1 = sp.symbols(f'p1_0:{deg1+1}')
    p2 = sp.symbols(f'p2_0:{deg2+1}')
    poly1 = sum(p1[i]*B**i for i in range(deg1+1))
    poly2 = sum(p2[i]*B**i for i in range(deg2+1))
    a5 = B**3*(B-1)**3*poly1
    b8 = B**4*(B-1)**5*poly2
    eq = (-6)*a6*sp.diff(b8,B) - (-8)*sp.diff(a6,B)*b8 \
         + (-5)*a5*sp.diff(b9,B) - (-9)*sp.diff(a5,B)*b9
    eq = sp.expand(eq)
    poly = sp.Poly(eq, B)
    coeffs = poly.all_coeffs()
    unknowns = list(p1)+list(p2)
    sol = sp.linsolve(coeffs, unknowns)
    n_unknowns = len(unknowns)
    n_eqs = len(coeffs)
    # rank via nullspace of the linear system matrix
    M, rhs = sp.linear_eq_to_matrix(coeffs, unknowns)
    rank = M.rank()
    nullity = n_unknowns - rank
    return n_unknowns, n_eqs, rank, nullity

for d1, d2 in [(3,4),(5,6),(7,8)]:
    nu, ne, rank, nullity = run(d1, d2)
    print(f"deg1={d1} deg2={d2}: unknowns={nu} eqs(coeff-of-B)={ne} rank={rank} nullity={nullity}")

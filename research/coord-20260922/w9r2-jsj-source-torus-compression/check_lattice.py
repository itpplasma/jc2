#!/usr/bin/env python3
"""Exact lattice checks for the Source Torus Compression checkpoint.
Two code paths for the fibre degree o(v) = order of v in Z^2/Lambda:
  A: brute force, membership of k*v tested by exact Fraction solve of B x = k v;
  B: closed formula n / gcd(n, adj(B) v).
Checks, for every sublattice Lambda of index n <= NMAX (all HNF bases):
  (1) A == B;  (2) d_i = n/o_i integral;  (3) d_1 | Delta*o_2 and d_2 | Delta*o_1;
  (4) <o1 h1, o2 h2>_Lambda = Delta*o1*o2/n is a nonzero integer.
Missing-torus lattice <e m, l + k m>, fibre h = l + beta m: o = e/gcd(e,k-beta).
"""
from fractions import Fraction
from math import gcd
import sys

def hnf_lattices(n):
    for a in range(1, n + 1):
        if n % a: continue
        c = n // a
        for b in range(c):
            yield ((a, 0), (b, c))   # columns (a,0) and (b,c)

def member(B, v):
    (a, c0), (b, c) = B
    det = a * c - b * c0
    x = Fraction(c * v[0] - b * v[1], det); y = Fraction(-c0 * v[0] + a * v[1], det)
    return x.denominator == 1 and y.denominator == 1

def order_A(B, v, n):
    for k in range(1, n + 1):
        if member(B, (k * v[0], k * v[1])): return k
    raise RuntimeError

def order_B(B, v):
    (a, c0), (b, c) = B
    n = abs(a * c - b * c0)
    w0, w1 = c * v[0] - b * v[1], -c0 * v[0] + a * v[1]
    return n // gcd(n, gcd(abs(w0), abs(w1)))

def pairing_in(B, x, y):
    (a, c0), (b, c) = B
    return Fraction(x[0] * y[1] - x[1] * y[0], a * c - b * c0)

def run(name, h1, h2, NMAX):
    D = h1[0] * h2[1] - h1[1] * h2[0]
    cnt = 0
    for n in range(1, NMAX + 1):
        for B in hnf_lattices(n):
            o1a, o2a = order_A(B, h1, n), order_A(B, h2, n)
            o1, o2 = order_B(B, h1), order_B(B, h2)
            assert (o1a, o2a) == (o1, o2), (name, B)
            assert n % o1 == 0 and n % o2 == 0
            d1, d2 = n // o1, n // o2
            assert (D * o2) % d1 == 0 and (D * o1) % d2 == 0, (name, B)
            p = pairing_in(B, (o1 * h1[0], o1 * h1[1]), (o2 * h2[0], o2 * h2[1]))
            assert p.denominator == 1 and p == Fraction(D * o1 * o2, n) and p != 0
            cnt += 1
    print(f"{name}: Delta={D}, lattices={cnt}, index<= {NMAX}: PASS")

def run_missing(EMAX, KMAX):
    cnt = 0
    for e in range(1, EMAX + 1):
        for k in range(-KMAX, KMAX + 1):
            for beta in range(-KMAX, KMAX + 1):
                # basis (m,l) coordinates: e m = (e,0), l + k m = (k,1); h = (beta,1)
                B = ((e, 0), (k, 1))
                o = order_B(B, (beta, 1))
                assert o == order_A(B, (beta, 1), e) == e // gcd(e, abs(k - beta))
                cnt += 1
    print(f"missing-torus fibre degree o=e/gcd(e,k-beta): {cnt} cases PASS")

if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    # (a) R7 separated (2,3|2,5): basis (l_y, l_x); h1 = s1 l_y + r1 l_x, h2 = r2 l_y + s2 l_x
    run("R7 (2,3|2,5)", (3, 2), (2, 5), NMAX)
    run("R7 (2,3|2,3)", (3, 2), (2, 3), NMAX)
    # (b) depth-2 end P=t^8+t^6+t^5, Q=t^12 (recursive-end-descent s.5); basis (l, m)
    run("E T0: T(2,3) | C(2,11)", (1, 6), (2, 11), NMAX)
    run("E T1: C(2,11) | C(2,43)", (1, 22), (2, 43), NMAX)
    run_missing(12, 15)

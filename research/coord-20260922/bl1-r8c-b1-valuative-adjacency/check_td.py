#!/usr/bin/env python3
"""Exact checks for Theorem TD (bl1-r8c-b1-valuative-adjacency).
Part A: twig arithmetic (adjunction a-values, toric chain vectors, edge infeasibility by brute force).
Part B: graded C x C* control P0=u^2, Q0=u^3+lam f/u on the (f,u)-monomial line: T_1 membership,
        location of the v_c-extension, and the crossing principle (first exit from T_1 is an extension).
Part C: Morrow model P=g^2, Q=g^3: P^3-Q^2 == 0 (F not dominant, v_c has no extension).
Exit code 0 iff every assertion holds."""
import sys
from fractions import Fraction as Fr
from math import gcd
import sympy as sp

fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)

# ---------- Part A ----------
# adjunction on a chain of P^1's: sum_nbr a_j - #nbr = k_i a_i - 2 ; input a_Mbar = e_M = 3
k = {"Mbar": 1, "E1": 1, "E2": 2, "E3": 4}
aM = 3
aE1 = aM - 1                     # Mbar: a_E1 - 1 = aM - 2
aE2 = 1 * aE1 - 2 - aM + 2       # E1: aM + aE2 - 2 = aE1 - 2
aE3 = 2 * aE2 - 2 - aE1 + 2      # E2: aE1 + aE3 - 2 = 2 aE2 - 2
aN = 4 * aE3 - 2 - aE2 + 2       # E3: aE2 + aN - 2 = 4 aE3 - 2
A = [aE1, aE2, aE3, aN]
print("a(E1,E2,E3,N) =", A)
check(A == [2, -1, -4, -15], "adjunction a-values")
# toric chain vectors in corner coords (ord u, ord w): Mbar=(0,1), E1=(1,0), v_{i+1}=k_i v_i - v_{i-1}
vec = [(0, 1), (1, 0)]
for kk in [1, 2, 4]:
    (x0, y0), (x1, y1) = vec[-2], vec[-1]
    vec.append((kk * x1 - x0, kk * y1 - y0))
print("chain vectors Mbar,E1,E2,E3,N =", vec)
Nv = vec[-1]
img = (Nv[0], 7 * Nv[0] + 3 * Nv[1])   # (u,w) -> (e,h') = (u, u^7 w^3)
print("toric N-vector", Nv, "maps to (e,h')-weights", img)
check(Nv == (3, -7) and img == (3, 0), "toric continuation of N is the v_c ray with o=3")

# edge infeasibility: pole identities p2=p1+m0+z1, p3=2p2-p1+z2, pN=4p3-p2+z3 (m0=0, p1=2)
edges = [(0, 1), (1, 2), (2, 3)]
hits = []
nz = 0
for z1 in range(7):
    for z2 in range(7):
        for z3 in range(7):
            p1 = 2; p2 = p1 + z1; p3 = 2 * p2 - p1 + z2; pN = 4 * p3 - p2 + z3
            p = [p1, p2, p3, pN]; zz = [z1, z2, z3]
            for (i, j) in edges:
                for s in range(0, 41):
                    for t in range(0, 41):
                        if (s, t) == (0, 0) or gcd(s, t) != 1:
                            continue
                        a = s * A[i] + t * A[j]
                        if a >= 0:
                            continue
                        o = Fr(-a, 5)
                        nz += 1
                        if s == 0 or t == 0:                  # vertex: exact pole order
                            feas = (-2 * o == -(s * p[i] + t * p[j]))
                        else:                                 # open edge: w(P) <= ub
                            feas = (-2 * o <= -s * p[i] - t * (p[j] - zz[i]))
                        if feas:
                            hits.append((zz, (i, j), s, t, o, p))
print("edge/vertex candidates tested with a<0:", nz)
print("feasible (w over v_c) candidates:", sorted(set((tuple(h[0]), h[1], h[2], h[3], str(h[4])) for h in hits))[:5], "count", len(hits))
check(all(h[1] == (2, 3) and h[2] == 0 and h[3] == 1 and h[4] == 3 and h[5][3] == 6 for h in hits),
      "only survivor is the vertex N with o=3, p_N=6")
check(all(h[0] == [0, 0, 0] for h in hits), "survivor only at z=0 (then (p_N,q_N)=(6,9), excluded by OC(c))")

# ---------- Part B: graded control ----------
f, u, lam = sp.symbols("f u lam", nonzero=True)
lamv = sp.Rational(3, 7)
P0 = u**2
Q0 = u**3 + lamv * f / u
J = sp.simplify(sp.diff(P0, f) * sp.diff(Q0, u) - sp.diff(P0, u) * sp.diff(Q0, f))
print("control J =", J)
check(J.free_symbols == set(), "control Jacobian constant")

def terms(expr):
    e = sp.expand(expr)
    d = {}
    for term in sp.Add.make_args(e):
        c, m = term.as_coeff_Mul()
        pf = sp.degree(m, f) if m.has(f) else 0
        pu = sp.Poly(m * u**20, u).degree() - 20 if m.has(u) else 0
        d[(pf, pu)] = d.get((pf, pu), 0) + c
    return {kk: v for kk, v in d.items() if v != 0}

def val(expr, a, b):
    T = terms(expr)
    return min(a * i + b * j for (i, j) in T)

def initial(expr, a, b):
    T = terms(expr); m = val(expr, a, b)
    return sp.Add(*[c * f**i * u**j for (i, j), c in T.items() if a * i + b * j == m])

H = sp.expand(P0**3 - Q0**2)
def in_T1(a, b):
    return 3 * val(P0, a, b) == 2 * val(Q0, a, b) and val(H, a, b) > 3 * val(P0, a, b)
def delta(a, b):   # a(w)-w(P)-w(Q) with a(w)=a+b for monomial valuations in (f,u)
    return (a + b) - val(P0, a, b) - val(Q0, a, b)

# control "twig" analogues E2=(0,-1), E3=(1,-5), N=(4,-19): all in T_1
for nm, (a, b) in [("E2", (0, -1)), ("E3", (1, -5)), ("N", (4, -19))]:
    print("control", nm, "in T_1:", in_T1(a, b), " delta:", delta(a, b))
    check(in_T1(a, b), "control twig analogue in T_1")
# walk the monomial line (a,-1), a from 0 upward (through the root a=-1? root is (-1,-1): a=-1).
# parametrize w=(a,-1) for a in [-8, 0] (u-pole 1): the path from E2 (a=0) past root (a=-1) to -deg_f side
exit_pt = None
grid = [Fr(-k, 64) for k in range(0, 8 * 64 + 1)]
for a in grid:
    if not in_T1(a, -1):
        exit_pt = a
        break
print("first weight (a,-1) leaving T_1 walking from E2:", exit_pt)
check(exit_pt == -4, "first exit from T_1 is (a,b)=(-4,-1)")
a, b = -4, -1
inP, inQ = initial(P0, a, b), initial(Q0, a, b)
Jin = sp.simplify(sp.diff(inP, f) * sp.diff(inQ, u) - sp.diff(inP, u) * sp.diff(inQ, f))
print("at (-4,-1): w(P),w(Q) =", val(P0, a, b), val(Q0, a, b), " a(w)=", a + b, " J(inP,inQ)=", Jin, " delta=", delta(a, b))
check(val(P0, a, b) == -2 and val(Q0, a, b) == -3 and a + b == -5 and Jin != 0 and delta(a, b) == 0,
      "exit point is the v_c-extension (o=1, delta=0)")
# no other point of the walked segment has delta=0 with ratio 2:3
others = [a for a in grid if a != -4 and delta(a, -1) == 0 and 3 * val(P0, a, -1) == 2 * val(Q0, a, -1)]
print("other delta=0, ratio-2:3 points on segment:", others)
check(others == [], "unique extension on the segment")

# ---------- Part C: Morrow ----------
l0 = sp.Rational(5, 11)
g = f**4 * u - l0 * f
print("Morrow P^3-Q^2 =", sp.expand((g**2)**3 - (g**3)**2))
check(sp.expand((g**2)**3 - (g**3)**2) == 0, "Morrow relation")

print("FAILS:", fails)
sys.exit(1 if fails else 0)

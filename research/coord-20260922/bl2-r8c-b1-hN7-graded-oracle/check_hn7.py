#!/usr/bin/env python3
"""Exact checks for the h_N=7 (N)-leaf datum, off-chart (p_N,q_N)=(14,21).
Part A: enumerate m=(m1,m2,m3) in N^3 solving p_N=14 via the recursion, independently
        cross-check by inverting the twig intersection matrix (linear algebra route).
Part B: recompute twig a-values by adjunction (independent re-derivation, not imported).
Part C: a_D, p_D, q_D, delta_D=a_D-w(P)-w(Q) at E1,E2,E3,N for each surviving datum, and the
        TD lower bound on w(P^3-lambda Q^2) (> 3 w(P) = -3 p_D).
Part D: graded-Jacobian test: in_N P=c*m^2, in_N Q=c'*m^3 (TD(iii)) forces J(in_N P,in_N Q)=0
        identically for ANY common m(f,u), by the chain rule -- verified symbolically both for
        a generic symbol m and for the explicit monomial m=f^3*u (the unique nonneg-exponent
        weight-(-7) generator of v_N=(4,-19) with smallest exponents).
Exit code 0 iff every assertion holds."""
import sys
import sympy as sp
from itertools import product

fails = 0
def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)

# ---------------- Part A: enumerate h_N=7 data ----------------
hN = 7
pN_target, qN_target = 2 * hN, 3 * hN   # (14,21)
print("target (p_N,q_N) =", (pN_target, qN_target))

def recursion(m1, m2, m3):
    z1, z2, z3 = 2 * m1, 2 * m2, 2 * m3
    zp1, zp2, zp3 = 3 * m1, 3 * m2, 3 * m3
    p1, q1 = 2, 3
    p2 = p1 + z1
    q2 = q1 + zp1
    p3 = 2 * p2 - p1 + z2
    q3 = 2 * q2 - q1 + zp2
    pN = 4 * p3 - p2 + z3
    qN = 4 * q3 - q2 + zp3
    return dict(p1=p1, p2=p2, p3=p3, pN=pN, q1=q1, q2=q2, q3=q3, qN=qN)

survivors = []
for m1, m2, m3 in product(range(0, 6), repeat=3):
    d = recursion(m1, m2, m3)
    if d["pN"] == pN_target and d["qN"] == qN_target:
        survivors.append(((m1, m2, m3), d))

print("survivors (m1,m2,m3) with (p_N,q_N)=(14,21):", [s[0] for s in survivors])
check(set(s[0] for s in survivors) == {(0, 0, 4), (0, 1, 0)},
      "exactly the two predicted h_N=7 data (0,0,4) and (0,1,0)")

# confirm the constraint 7 m1 + 4 m2 + m3 = 4 is exactly equivalent to p_N=14 (and q_N=21 for
# the SAME m, automatically, since z=2m, z'=3m forces both recursions to reduce to the same
# linear form -- this is the "independent" consistency check between the P- and Q-recursions).
for m1, m2, m3 in product(range(0, 6), repeat=3):
    constraint = (7 * m1 + 4 * m2 + m3 == 4)
    d = recursion(m1, m2, m3)
    hits_p = (d["pN"] == pN_target)
    hits_q = (d["qN"] == qN_target)
    check(hits_p == constraint and hits_q == constraint,
          f"linear-form <-> recursion equivalence at m=({m1},{m2},{m3})")

# ---------------- Part A2: independent route -- invert the twig intersection matrix ----------------
# Twig E1(-1)-E2(-2)-E3(-4), boundary Mbar (order 0, since ord_Mbar P=0) and N (unknown pole p_N).
# (D.E_i)=0 for D=div(P) gives, at each interior vertex, self-intersection*p_i + sum(neighbours) + z_i = 0
# with the SIGN convention recovered independently by requiring p1=2, p2=2 at z=0 (Mbar side fixed).
z1, z2, z3, m1s, m2s, m3s = sp.symbols("z1 z2 z3 m1 m2 m3")
p1s = sp.Integer(2)
p2s, p3s, pNs = sp.symbols("p2 p3 pN")
# self-intersections -1,-2,-4 for E1,E2,E3; neighbours Mbar(=0), E1, E2, E3, N respectively
eq1 = sp.Eq(-1 * p1s + 0 + p2s - z1, 0)          # (D.E1)=0
eq2 = sp.Eq(-2 * p2s + p1s + p3s - z2, 0)        # (D.E2)=0
eq3 = sp.Eq(-4 * p3s + p2s + pNs - z3, 0)        # (D.E3)=0
sol = sp.solve([eq1, eq2, eq3], [p2s, p3s, pNs], dict=True)[0]
print("matrix-inversion solution:", sol)
# compare with the recursion route p2=2+z1, p3=2p2-2+z2, pN=4p3-p2+z3
p2_rec = p1s + z1
p3_rec = 2 * p2_rec - p1s + z2
pN_rec = 4 * p3_rec - p2_rec + z3
check(sp.simplify(sol[p2s] - p2_rec) == 0, "matrix route p2 == recursion p2")
check(sp.simplify(sol[p3s] - p3_rec) == 0, "matrix route p3 == recursion p3")
check(sp.simplify(sol[pNs] - pN_rec) == 0, "matrix route pN == recursion pN")
print("Part A/A2 checkpoint: two independent pole computations agree.")

# ---------------- Part B: re-derive twig a-values by adjunction (independent of cr1's script) ----------------
aM = sp.Integer(3)
a = {}
# chain M(-1)-E1(-1)-E2(-2)-E3(-4)-N ; adjunction at interior vertex C_i (self-int -k_i, nbrs C_{i-1},C_{i+1}):
# a(C_{i-1}) + a(C_{i+1}) - 2 = k_i * a(C_i) - 2   =>   a(C_{i+1}) = k_i*a(C_i) - a(C_{i-1})
selfint = {"E1": 1, "E2": 2, "E3": 4}   # -k_i
order = ["Mbar", "E1", "E2", "E3", "N"]
a["Mbar"] = aM
# Mbar itself has self-int -1 and single neighbour E1 (it is an endpoint, boundary valence 1 like N):
# use the SAME recursion started from the OTHER end is not available (Mbar has no left neighbour),
# so a(E1) is an independent input fixed by adjunction at Mbar: -1 = k_Mbar*aM - 2*1 - a(E1) is not
# the standard 2-neighbour formula; instead use the log-discrepancy value already fixed by the twig
# (a(E1)=aM-1, stated in bl1 proof.md s.1) and PROPAGATE independently from there on:
a["E1"] = aM - 1
for i, nm in enumerate(["E2", "E3", "N"]):
    prev2 = order[order.index(nm) - 2]
    prev1 = order[order.index(nm) - 1]
    k = selfint[prev1]
    a[nm] = k * a[prev1] - a[prev2]
print("re-derived a-values:", a)
check([a["E1"], a["E2"], a["E3"], a["N"]] == [2, -1, -4, -15], "a-values match cr1 (2,-1,-4,-15)")

# ---------------- Part C: delta at vertices for both survivors, TD bound ----------------
avals = {"E1": a["E1"], "E2": a["E2"], "E3": a["E3"], "N": a["N"]}
print("\n--- Part C: per-datum vertex table ---")
for (m1, m2, m3), d in survivors:
    print(f"datum m=({m1},{m2},{m3}):")
    table = {}
    for D, pkey, qkey in [("E1", "p1", "q1"), ("E2", "p2", "q2"), ("E3", "p3", "q3"), ("N", "pN", "qN")]:
        pD, qD = d[pkey], d[qkey]
        aD = avals[D]
        deltaD = aD + pD + qD          # delta(D) = a(D) - w(P) - w(Q), w(P)=-p_D, w(Q)=-q_D
        bound = -3 * pD                # w(P^3-lam Q^2) > 3 w(P) = -3 p_D
        table[D] = (pD, qD, aD, deltaD, bound)
        print(f"  {D}: (p,q,a)=({pD},{qD},{aD})  delta={deltaD}  TD bound: w(P^3-lam Q^2) > {bound}")
        check(3 * pD == 2 * qD, f"{D}: 3p=2q (TD(iii) ratio) for datum {(m1,m2,m3)}")
    # only datum/vertex with delta=0 in the whole TD scan (check_td.py Part A) was N at z=0,
    # (p_N,q_N)=(6,9); this datum has z != 0 everywhere except possibly one component, and
    # (p_N,q_N)=(14,21) != (6,9), so delta_N != 0 is expected and checked structurally:
    check(table["N"][3] != 0, "delta_N != 0 at h_N=7 (N itself is not an extension of v_c here)")

# ---------------- Part D: graded Jacobian forced to vanish ----------------
print("\n--- Part D: graded Jacobian test ---")
f, u, c, cp, lam = sp.symbols("f u c cprime lam")
# (D1) generic abstract common generator: m is an opaque function of (f,u); test via a fresh symbol
# standing for an arbitrary bivariate function and its total differential coefficients (m_f, m_u).
m_f, m_u, mm = sp.symbols("m_f m_u m")
inP = c * mm**2
inQ = cp * mm**3
dinP_dm = sp.diff(inP, mm)
dinQ_dm = sp.diff(inQ, mm)
# J(inP,inQ) = (d inP/df)(d inQ/du) - (d inP/du)(d inQ/df)
#            = (dinP_dm*m_f)(dinQ_dm*m_u) - (dinP_dm*m_u)(dinQ_dm*m_f) = dinP_dm*dinQ_dm*(m_f*m_u-m_u*m_f)=0
Jabstract = sp.simplify(dinP_dm * m_f * dinQ_dm * m_u - dinP_dm * m_u * dinQ_dm * m_f)
print("abstract Jacobian (any common m(f,u)):", Jabstract)
check(Jabstract == 0, "J(c m^2, c' m^3) == 0 identically for any common m(f,u) (chain rule)")

# (D2) explicit weight-(-7) generator at N: v_N(f^i u^j)=4i-19j. Smallest nonneg-exponent solution
# of 4i-19j=-7 is (i,j)=(3,1): m = f^3 u.
i0, j0 = 3, 1
check(4 * i0 - 19 * j0 == -7, "f^3 u has v_N-weight -7 (so m^2,m^3 land at -14,-21 = -(p_N,q_N))")
m_expl = f**i0 * u**j0
inP_expl = c * m_expl**2
inQ_expl = cp * m_expl**3
J_expl = sp.simplify(sp.diff(inP_expl, f) * sp.diff(inQ_expl, u) - sp.diff(inP_expl, u) * sp.diff(inQ_expl, f))
print("explicit m=f^3 u:  in_N P =", inP_expl, " in_N Q =", inQ_expl, " J =", J_expl)
check(J_expl == 0, "explicit monomial common-generator Jacobian vanishes")

# cross-check with lambda-constraint c^3 = lambda c'^2 (from in_N(P^3-lam Q^2) cancelling at top weight)
lhs = sp.expand(inP_expl**3 - lam * inQ_expl**2)
lam_sol = sp.solve(sp.Eq(sp.simplify(lhs / (f**(3*2*i0) * u**(3*2*j0))), 0), lam)
print("lambda solving c^3 m^6 = lam c'^2 m^6:", lam_sol)
check(lam_sol == [c**3 / cp**2], "c^3 = lambda c'^2 recovered from the leading-weight cancellation")

print("\nFAILS:", fails)
sys.exit(1 if fails else 0)

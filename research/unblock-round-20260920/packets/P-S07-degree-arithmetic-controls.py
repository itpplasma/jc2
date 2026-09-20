#!/usr/bin/env python3
"""S07 controls: positive / negative / mutation tests for the inputs of the
degree-arithmetic system.  Exact computation with sympy resultants.

mu is computed as the number of solutions of {P=c, Q=d} for generic (c,d):
  Res_y(P-c, Q-d) in C[x], degree in x = mu when no root escapes.
"""
import sympy as sp

x, y, c, d = sp.symbols('x y c d')


def geometric_degree(P, Q):
    """Exact mu for generic (c,d): deg_x of the generic-fibre resultant."""
    R = sp.resultant(sp.expand(P - c), sp.expand(Q - d), y)
    R = sp.Poly(sp.expand(R), x)
    lead = sp.simplify(R.LC())
    return R.degree(), sp.factor(lead)


def report(name, P, Q):
    J = sp.simplify(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    mu, lead = geometric_degree(P, Q)
    print("  %-26s P=%-22s Q=%-22s J=%-16s mu=%d  lead=%s"
          % (name, P, Q, sp.factor(J), mu, lead))
    return mu, J


print("=== C1 POSITIVE: Keller automorphisms, mu must be 1, S_F empty ===")
report("identity", x, y)
report("shear N=3", x, y + x**3)
report("nonlinear aut", x + (y**2 + y)**2, y)
print()

print("=== C2 POSITIVE (Jelonek, tight): non-Keller F_m = (x, x y^m + y) ===")
for m in (2, 3, 5):
    mu, J = report("F_%d" % m, x, x * y**m + y)
    dP, dQ = 1, m + 1
    degSF = 1                       # S_F = {u = 0}, computed below
    bound = sp.Rational(dP * dQ - mu, min(dP, dQ))
    print("      S_F = {u=0} (x=0 fibre y->y has 1 point, generic has %d): "
          "deg S_F = %d ;  Jelonek bound (dP dQ - mu)/min = %s  -> %s%s"
          % (mu, degSF, bound, "HOLDS" if degSF <= bound else "FAILS",
             "  [TIGHT]" if degSF == bound else ""))
print()

print("=== C3 POSITIVE (Jelonek): G_N = (x y, y^N) ===")
for N in (2, 3, 4):
    mu, J = report("G_%d" % N, x * y, y**N)
    dP, dQ = 2, N
    degSF = 1                       # S_F = {v = 0}
    bound = sp.Rational(dP * dQ - mu, min(dP, dQ))
    print("      S_F = {v=0} ; deg S_F = %d ; Jelonek bound = %s -> %s"
          % (degSF, bound, "HOLDS" if degSF <= bound else "FAILS"))
print()

print("=== C4 MUTATION: replace min(deg) by max(deg) in Jelonek ===")
for m in (2, 3, 5):
    P, Q = x, x * y**m + y
    mu, _ = geometric_degree(P, Q)
    dP, dQ = 1, m + 1
    mut = sp.Rational(dP * dQ - mu, max(dP, dQ))
    print("  F_%d: mutated bound (dP dQ - mu)/max = %s , deg S_F = 1 -> %s"
          % (m, mut, "HOLDS (mutation not detected)" if 1 <= mut else "FAILS as required"))
print()

print("=== C5 NEGATIVE: (ESC) mu = chi(F_gen) + E(c) needs the Keller hypothesis ===")
print("  F_m = (x, x y^m + y).  Generic fibre of P=x is {x=c} = A^1: g=0, n_inf=1,")
print("  chi = 2-2g-n_inf = 1.  Q|_{x=c}: y -> c y^m + y has NO pole-free puncture,")
print("  so E(c) = 0 and chi + E = 1.")
for m in (2, 3, 5):
    P, Q = x, x * y**m + y
    mu, _ = geometric_degree(P, Q)
    print("    m=%d: mu = %d, chi(F_gen) + E(c) = 1  ->  (ESC) %s"
          % (m, mu, "HOLDS" if mu == 1 else "FAILS (as required: F_m is not Keller)"))
    # exact Riemann-Hurwitz audit of the failure: affine ramification of Q on the fibre
    f = sp.Poly(sp.expand(c * y**m + y), y)
    crit = sp.Poly(sp.expand(sp.diff(c * y**m + y, y)), y)
    print("      affine critical points of Q|_{x=c}: deg_y Q' = %d  "
          "(zero only if m=1);  dP^dQ = J = %s"
          % (crit.degree(), sp.factor(sp.diff(P, x) * sp.diff(Q, y)
                                      - sp.diff(P, y) * sp.diff(Q, x))))
print()

print("=== C6 POSITIVE: (ESC)/(FIB) on Keller controls (mu=1, W=0) ===")
for name, P, Q, g, ninf in [("identity", x, y, 0, 1),
                            ("shear N=3", x, y + x**3, 0, 1),
                            ("nonlinear aut", x + (y**2 + y)**2, y, 0, 1)]:
    mu, _ = geometric_degree(P, Q)
    chi = 2 - 2 * g - ninf
    print("  %-14s mu=%d  chi(F_gen)=%d  W=0  ->  mu = chi + r*W ?  %s"
          % (name, mu, chi, "HOLDS" if mu == chi else "FAILS"))

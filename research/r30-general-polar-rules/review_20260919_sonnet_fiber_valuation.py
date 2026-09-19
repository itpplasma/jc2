#!/usr/bin/env python3
"""Independent re-derivation for R30_FIBER_LABELED_VALUATION_LEMMA (note 44).

Verifies the three-case order identity for i_gamma(F,f_c) directly by exact
substitution on explicit ramified branches (n=2 and n=3), NOT by trusting the
abstract coefficient formula G|gamma=(1/n)sum(Mn-j)a_j tau^j.  Two of the
three regimes (N>M*n, c=K and c!=K) are NOT exercised by the note's own
single ramified example (which only hits N<M*n); this script builds new
instances that do.

Family: Psi(s,v) = v^(k+1)/(k+1) - s^m*v,  F = Psi_v = v^k - s^m.
Branch: v=tau, s=tau^n where n is chosen so that v^k=s^m holds identically
along it (v=tau, s=tau^(k/gcd), for gcd(k,m)=1 this is s=tau^k... to also
control the ramification index independently we pick k,m coprime and set
n=k). This gives an EXACT polynomial substitution (no truncated power
series / no Hensel iteration needed): phi(tau)=Psi(s(tau),v(tau)) is a
single exact monomial, so ord computations are exact, not just to some
working order.
"""
import sympy as sp

tau = sp.symbols("tau")


def branch_data(k, m, M):
    """Psi=v^(k+1)/(k+1)-s^m*v, F=v^k-s^m, branch v=tau, s=tau^k (so that
    v^k=tau^k=s along it only if m divides appropriately -- to keep it
    exact we instead directly define s=tau**k, v=tau**m and require
    v^k=s^m identically: (tau^m)^k = (tau^k)^m -- always true. So the
    branch v=tau^m, s=tau^k lies on F=0 with ramification n=k/gcd(k,m)."""
    from math import gcd

    n = k // gcd(k, m)
    v_t = tau ** (m // gcd(k, m))
    s_t = tau ** (k // gcd(k, m))
    v, s = sp.symbols("v s")
    Psi = v ** (k + 1) / (k + 1) - s**m * v
    F = sp.diff(Psi, v)
    assert sp.expand(F.subs({v: v_t, s: s_t})) == 0, "branch does not solve F=0"
    Psi_s = sp.diff(Psi, s)
    G = sp.expand(M * Psi - s * Psi_s)
    phi = sp.expand(Psi.subs({v: v_t, s: s_t}))
    G_branch = sp.expand(G.subs({v: v_t, s: s_t}))
    return n, s_t, phi, G_branch


def order(expr):
    if sp.simplify(expr) == 0:
        return sp.oo
    p = sp.Poly(sp.expand(expr), tau)
    return min(m for (m,), c in p.terms())


def coeff_at(expr, j):
    p = sp.Poly(sp.expand(expr), tau)
    return p.coeff_monomial(tau**j) if p.degree() >= j else sp.Integer(0)


def check_instance(k, m, M, label):
    n, s_t, phi, G_branch = branch_data(k, m, M)
    N = order(G_branch)
    Mn = M * n
    K = coeff_at(phi, Mn)
    print(f"-- {label}: k={k} m={m} M={M} -> n={n}, phi={phi}, G={G_branch}, N={N}, M*n={Mn}, K_gamma={K}")
    for c in (K, K + 1):
        f_c = sp.expand(phi - c * s_t**M)
        ordfc = order(f_c)
        if N < Mn:
            predicted = N
            regime = "N<Mn"
        elif c == K:
            predicted = N
            regime = "N>Mn, c=K"
        else:
            predicted = Mn
            regime = "N>Mn, c!=K"
        status = "OK" if ordfc == predicted else "MISMATCH"
        print(f"     c={c}: ord(f_c)={ordfc}  predicted({regime})={predicted}  {status}")
    return N, Mn, K


print("=== n=2 ramified branch (k=2,m=1), several M ===")
for M in (1, 2, 3):
    check_instance(2, 1, M, f"n2-M{M}")

print()
print("=== n=3 ramified branch, NEW instance (k=3,m=1), several M ===")
for M in (1, 2, 3):
    check_instance(3, 1, M, f"n3-M{M}")

print()
print("=== n=3, the note's OWN example (k=3,m=2), M=4 -- cross-check only ===")
n, s_t, phi, G_branch = branch_data(3, 2, 4)
print(f"n={n} (expect 3), phi={phi} (expect -3*tau**8/4), G={G_branch} (expect -tau**8)")
N = order(G_branch)
print(f"N={N} (expect 8), M*n={4*n} (expect 12) -> regime N<Mn: {N < 4*n}")

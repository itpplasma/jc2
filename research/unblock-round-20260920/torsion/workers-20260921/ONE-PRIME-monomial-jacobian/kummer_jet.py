#!/usr/bin/env python3
"""Lemma 3 check: the e-jet of a chart map Pi along u = 0.

If Jac_(c,u)(Pi) = u^(e-1) g(c,u) with g(c,0) != 0 generically, then
    Pi(c,u) == Pi_0(c'(c,u))  mod u^e,   c' = c + sum_{k=1}^{e-1} u^k gamma_k(c),
with gamma_k in C(c) (poles only where Pi_0' = (p~', q~') vanishes, or g(c,0)=0).
This script computes gamma_k recursively from the u-expansion of Pi and verifies
the congruence exactly (sympy), on:
  (i)  Keller-composed examples Pi = Psi(c + h(u), u^e), Psi an automorphism;
  (ii) the W14 non-Keller controls F_e (Jac = u^(e-1) * non-unit), e = 2,3,4;
  (iii) a mutation: Jac with a zero of order e-2 only (must FAIL at order e-1).
"""
import sympy as sp
c, u, x, y, T = sp.symbols("c u x y T")

def jet_check(Pi1, Pi2, e, verbose=True):
    """Return (ok, gammas). Compare Pi mod u^e with Pi0(c + sum u^k gamma_k)."""
    P0 = [sp.expand(Pi1.subs(u, 0)), sp.expand(Pi2.subs(u, 0))]
    dP0 = [sp.diff(P0[0], c), sp.diff(P0[1], c)]
    gammas = {}
    for k in range(1, e):
        # target coefficient of u^k in Pi
        tgt = [sp.expand(Pi1).coeff(u, k), sp.expand(Pi2).coeff(u, k)]
        # coefficient of u^k in Pi0(c + s) with s = sum_{j<k} u^j gamma_j + u^k gamma_k
        s_known = sum(u**j * gammas[j] for j in range(1, k))
        pred = [sp.series(P0[i].subs(c, c + s_known), u, 0, k + 1).removeO().coeff(u, k) for i in range(2)]
        # remaining part is gamma_k * dP0
        rem = [sp.simplify(tgt[i] - pred[i]) for i in range(2)]
        # solve gamma_k from the first component where dP0 != 0, check the second
        if dP0[0] != 0:
            gk = sp.cancel(rem[0] / dP0[0])
            ok = sp.simplify(rem[1] - gk * dP0[1]) == 0
        else:
            gk = sp.cancel(rem[1] / dP0[1])
            ok = sp.simplify(rem[0] - gk * dP0[0]) == 0
        gammas[k] = gk
        if verbose:
            print(f"   k={k}: gamma_k = {gk}   consistent={ok}")
        if not ok:
            return False, gammas
    return True, gammas

if __name__ == "__main__":
    # (i) Psi = (c + v^2, v) o (c, v + c^2) composed with (c + u^3, u^e), e = 3
    e = 3
    v = sp.Symbol("v")
    Psi = [ (c + v**2), v ]
    Psi = [Psi[0].subs({c: c, v: v + c**2}), Psi[1].subs({c: c, v: v + c**2})]  # (c + (v+c^2)^2, v + c^2)
    Pi1 = sp.expand(Psi[0].subs({c: c + u**3, v: u**e}))
    Pi2 = sp.expand(Psi[1].subs({c: c + u**3, v: u**e}))
    J = sp.factor(sp.diff(Pi1, c) * sp.diff(Pi2, u) - sp.diff(Pi1, u) * sp.diff(Pi2, c))
    print(f"(i) Pi = Psi(c+u^3, u^3), Jac = {J}")
    print("   jet check:", jet_check(Pi1, Pi2, e)[0])
    # (i') with a non-e-divisible shift: (c + u, u^3) then Psi
    Pi1 = sp.expand(Psi[0].subs({c: c + u + 2*u**2, v: u**e}))
    Pi2 = sp.expand(Psi[1].subs({c: c + u + 2*u**2, v: u**e}))
    J = sp.factor(sp.diff(Pi1, c) * sp.diff(Pi2, u) - sp.diff(Pi1, u) * sp.diff(Pi2, c))
    print(f"(i') Pi = Psi(c+u+2u^2, u^3), Jac = {J}")
    print("   jet check:", jet_check(Pi1, Pi2, e)[0])
    # (ii) W14 controls F_e in the chart (q=1, n=e+1, beta=w): Pi = (c^2 + c u^{e+1} - u^e, c^{2e-1})
    for e in (2, 3, 4):
        Pi1 = c**2 + c * u**(e + 1) - u**e
        Pi2 = c**(2 * e - 1)
        J = sp.factor(sp.diff(Pi1, c) * sp.diff(Pi2, u) - sp.diff(Pi1, u) * sp.diff(Pi2, c))
        print(f"(ii) F_{e}: Jac = {J}")
        print("   jet check:", jet_check(Pi1, Pi2, e)[0])
    # (iii) mutation: Pi = (c + u^2, u^2 + c u^3) has Jac = 2u + 3cu^2 - 2u*... (order 1 only); test e = 3 must fail
    Pi1 = c + u**2
    Pi2 = u**2 + c * u**3
    J = sp.factor(sp.diff(Pi1, c) * sp.diff(Pi2, u) - sp.diff(Pi1, u) * sp.diff(Pi2, c))
    print(f"(iii) mutation Pi = (c+u^2, u^2+cu^3): Jac = {J}; jet check at e=3 (expected False):", jet_check(Pi1, Pi2, 3)[0])

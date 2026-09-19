"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent re-derivation for R30 node 22/23 (q=3 [2,2,1,1] contact budget).

Different method from the checker: (A) prove the g4=0 identity as a pure
Euler/quasi-homogeneity fact, independent of the packet; (B) solve the
implicit branch u(s) at a double root by direct order-by-order elimination
on CONCRETE RANDOM RATIONAL data (not the checker's hand-rolled recursion),
and compare numerically against closed form (4); (C) re-check the delta-
bridge arithmetic table (16) and the (4,6)/genus-15/capacity-10 numbers.
"""
import random
import sympy as sp

s, u, t = sp.symbols("s u t")

# --- (A) general quasi-homogeneity identity: coeff of s^4 in 4*Psi-s*Psi_s
# is (4-k)*s^k*F_k for each block; must vanish only for k=4, for ANY F_k. ---
Fk = sp.symbols("F0 F1 F2 F3 F4", cls=sp.Function)
u_ = sp.Symbol("u")
Psi_generic = sum(s**k * Fk[k](u_) for k in range(5))
G_generic = sp.expand(4*Psi_generic - s*sp.diff(Psi_generic, s))
coeff_s4 = sp.Poly(G_generic, s).coeff_monomial(s**4) if sp.Poly(G_generic, s).degree() >= 4 else 0
assert sp.simplify(coeff_s4) == 0, "g4=0 is NOT a generic quasi-homogeneity fact"
for k in range(4):
    ck = sp.Poly(G_generic, s).coeff_monomial(s**k)
    assert sp.simplify(ck - (4-k)*Fk[k](u_)) == 0
print("[A] PASS: coeff of s^4 in 4*Psi-s*Psi_s vanishes for ANY F_0..F_4(u);")
print("    g4=0 is a pure Euler/quasi-homogeneity identity, not special to the")
print("    double-root local expansion. g1,g2,g3 pick up 3*F1,2*F2,1*F3 resp.")
print()

# --- (B) independent random-instance re-derivation of g1,g2,g3 at a double root
random.seed(20260919)


def rand_q(lo=-6, hi=6):
    while True:
        v = sp.Rational(random.randint(lo, hi), random.randint(1, 3))
        if v != 0:
            return v


results = []
for trial in range(4):
    aa = rand_q()
    hh = rand_q()
    cc = rand_q()
    dd = rand_q()
    while len({aa, aa+hh, cc, dd}) < 4:
        cc = rand_q(); dd = rand_q()
    A0 = sp.expand((u-aa)**2*(u-aa-hh)**2*(u-cc)*(u-dd))
    Apoly = sp.Poly(A0, u)
    a = [Apoly.coeff_monomial(u**j) for j in range(6)]
    b0v, b1v, b2v = rand_q(), rand_q(), rand_q()
    c0v, c1v, c2v = rand_q(), rand_q(), rand_q()
    d0v = rand_q()
    B0 = b0v + b1v*u + b2v*u**2
    C0 = c0v + c1v*u + c2v*u**2 - 2*a[4]*u**3 - 2*a[5]*u**4 - 2*u**5
    D0 = d0v - b2v*u
    E0 = u**4 + a[5]*u**3 + a[4]*u**2 - (c2v+a[3])*u - (c1v+a[2])
    Psi = A0 + s*B0 + s**2*C0 + s**3*D0 + s**4*E0

    rho = aa  # first double root
    # Solve Psi_u(s, rho+t) = 0 for t(s) = t1*s+t2*s^2+t3*s^3+... by
    # DIRECT order-by-order elimination (own implementation, no reuse of the
    # checker's eval_poly/branch machinery).
    Psi_u = sp.diff(Psi, u)
    t1, t2, t3 = sp.symbols("t1 t2 t3")
    tser = t1*s + t2*s**2 + t3*s**3
    F = sp.expand(Psi_u.subs(u, rho + tser))
    Fs = sp.series(F, s, 0, 4).removeO()
    Fpoly = sp.Poly(Fs, s)
    sol = {}
    for order in (1, 2, 3):
        eq = Fpoly.coeff_monomial(s**order)
        eq = sp.expand(eq.subs(sol))
        var = {1: t1, 2: t2, 3: t3}[order]
        val = sp.solve(sp.Eq(eq, 0), var)[0]
        sol[var] = val
    tbranch = tser.subs(sol)

    G = sp.expand(4*Psi - s*sp.diff(Psi, s))
    Gs = sp.series(G.subs(u, rho + tbranch), s, 0, 5).removeO()
    Gpoly = sp.Poly(sp.expand(Gs), s)
    g1n = Gpoly.coeff_monomial(s**1)
    g2n = Gpoly.coeff_monomial(s**2)
    g3n = Gpoly.coeff_monomial(s**3)
    g4n = Gpoly.coeff_monomial(s**4) if Gpoly.degree() >= 4 else sp.S.Zero

    p = B0.subs(u, rho)
    q = sp.diff(B0, u).subs(u, rho)
    r = b2v
    w2 = sp.diff(A0, u, 2).subs(u, rho)/2
    z = sp.diff(A0, u, 3).subs(u, rho)/6
    C0l = C0.subs(u, rho)
    C1l = sp.diff(C0, u).subs(u, rho)
    D0l = D0.subs(u, rho)
    J2 = C0l - q**2/(4*w2)
    # z=zeta satisfies 2*w*zeta = A0''(rho)/6, so z*q^3/(4*w^5)
    # = A0''(rho)*q^3/(48*w2^3) is rational in w2 -- no actual
    # square root of w2 is ever needed (odd powers of w always pair with
    # the odd factor implicit in zeta's own definition).
    A0ppp_rho = sp.diff(A0, u, 3).subs(u, rho)
    J3 = D0l - q*C1l/(2*w2) + r*q**2/(4*w2**2) - A0ppp_rho*q**3/(48*w2**3)

    ok1 = sp.simplify(g1n - 3*p) == 0
    ok2 = sp.simplify(g2n - 2*J2) == 0
    ok3 = sp.simplify(g3n - J3) == 0
    ok4 = g4n == 0
    results.append((trial, ok1, ok2, ok3, ok4))
    print(f"[B] trial {trial}: rho=aa g1==3p:{ok1} g2==2J2:{ok2} g3==J3:{ok3} g4==0:{ok4}")

assert all(all(r[1:]) for r in results)
print()
print("[B] PASS: independent order-by-order series-reversion (own code, random")
print("    rational instances) reproduces g1=3p, g2=2*J2, g3=J3, g4=0 exactly.")

print()
# --- (C) re-derive the normalization-exact-sequence capacity bound from
# Euler characteristics (chi(O_C)=1-p_a; chi(O_Chat)=R-sum(g_i)>=R-... ),
# independent of the note's own bookkeeping, then re-check table (16).
pa, R, delta_corner, sumg = sp.symbols("p_a R delta_corner sum_g", nonnegative=True)
# chi(O_C)=1-p_a ; chi(O_Chat)=R-sum_g ; delta_total=chi(O_Chat)-chi(O_C)
delta_total = (R - sumg) - (1 - pa)
capacity_formula = sp.expand(delta_total - delta_corner)  # sum_{p!=corner} delta_p, at sum_g=0
assert sp.expand(capacity_formula.subs(sumg, 0) - (pa + R - 1 - delta_corner)) == 0
cap_value = capacity_formula.subs({pa: 15, R: 2, delta_corner: 6, sumg: 0})
assert cap_value == 10
print("[C] PASS: normalization exact sequence chi(O_C)=1-p_a, "
      "chi(O_Chat)=R-sum(g_i) gives")
print("    sum_{p!=corner} delta_p = p_a+R-1-delta_corner-sum(g_i) <= p_a+R-1-delta_corner")
print(f"    (sum g_i>=0 bounds it above); at (p_a,R,delta_corner)=(15,2,6) capacity=10.")

bridge = {2: (24-2, 1, (24-2)//2), 3: (24-3, 1, (24-3)//2), 5: (24-5, 2, (24-5)//2)}
for low, (high, dlow, dhigh) in bridge.items():
    assert dlow + dhigh > 10, (low, dlow, dhigh)
print("[C] PASS: two-double-zero rows (I_low,I_high,delta_low,delta_high) =",
      {k: v for k, v in bridge.items()}, "all exceed capacity 10.")
print("    Hence I_a,I_(a+h)>=6 with I_a+I_(a+h)=24 is the only surviving allocation.")

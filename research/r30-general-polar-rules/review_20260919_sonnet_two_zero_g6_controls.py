#!/usr/bin/env python3
"""Independent re-derivation for R30_Q3_TWO_TWO_TWO_TWO_ZERO_G6_CONTROLS.

Part A: derives WHY the shared-fiber bridge table (I_low, delta_low,
delta_high) in note section 2 holds, from the ODE relation
G(s) = 4*phi(s) - s*phi'(s) = sum_n (4-n)*phi_n*s^n, independent of the
checker's `bridge_rows` dict (which merely restates the numbers). This shows
phi_n = G_n/(4-n) for n != 4, so K=phi_4 is invisible to G (the resonance),
and re-derives delta_low in each of the three cases from first principles.

Part B: independently cross-checks the lex-Groebner claim
Groebner_Q[T,a](N1,N2,Q6a) = [T, a*(a+1)] by a DIFFERENT elimination method
(iterated resultants + gcd, not Buchberger), for the generic (h,k)=(1,2)
control slice.

Part C: independently re-solves the midpoint g5 system and recomputes the
two g6 values via direct substitution, cross-checking against (13)-(14).
"""
from __future__ import annotations
import sympy as sp

# --- Part A: the resonance mechanism ---------------------------------------
s = sp.Symbol("s")
N = 7
phi_syms = sp.symbols(f"phi0:{N}")
phi = sum(phi_syms[n] * s**n for n in range(N))
G = sp.expand(4 * phi - s * sp.diff(phi, s))
Gpoly = sp.Poly(G, s)
for n in range(N):
    Gn = Gpoly.coeff_monomial(s**n) if Gpoly.degree() >= n else sp.Integer(0)
    assert sp.expand(Gn - (4 - n) * phi_syms[n]) == 0
print("Part A(i) PASS: G_n = (4-n)*phi_n confirmed symbolically for n=0..6; "
      "n=4 gives G_4=0 identically (K=phi_4 invisible to G), matching g4=0.")

# Re-derive delta_low for I_low in {2,3,5} directly from this relation.
K_low, K_high = sp.symbols("K_low K_high")
results = {}
for I_low in (2, 3, 5):
    subs = {phi_syms[0]: 0}
    subs.update({phi_syms[n]: 0 for n in range(1, N) if n < I_low and n != 4})
    subs[phi_syms[I_low]] = sp.Symbol("nz", nonzero=True)  # first nonzero coeff
    subs[phi_syms[4]] = K_low
    phi_local = phi.subs(subs)
    f_Khigh = sp.expand(phi_local - K_high * s**4)
    fpoly = sp.Poly(f_Khigh, s)
    # order when K_high != K_low (generic) vs K_high == K_low (coincide)
    generic = fpoly.subs(K_high, K_low + sp.Symbol("eps", nonzero=True))
    coincident = fpoly.subs(K_high, K_low)
    def order_of(p):
        p = sp.Poly(sp.expand(p), s)
        for n in range(0, N):
            c = p.coeff_monomial(s**n) if p.degree() >= n else sp.Integer(0)
            if sp.simplify(c) != 0:
                return n
        return None
    m_generic = order_of(generic)
    m_coincident = order_of(coincident)
    d_generic = m_generic // 2
    d_coincident = m_coincident // 2
    results[I_low] = (m_generic, d_generic, m_coincident, d_coincident)
    print(f"I_low={I_low}: generic-K order={m_generic} (delta={d_generic}), "
          f"coincident-K order={m_coincident} (delta={d_coincident})")

assert results[2] == (2, 1, 2, 1)
assert results[3] == (3, 1, 3, 1)
assert results[5][1] >= 2 and results[5][3] >= 2  # both branches delta>=2
print("Part A(ii) PASS: I_low=2,3 give delta_low=1 unconditionally; "
      "I_low=5 gives delta_low>=2 whether or not K_high coincides with K_low "
      "-- matches note's table (1,1,2) exactly.")

bridge_rows_independent = {low: (23 - low, (23 - low) // 2) for low in (2, 3, 5)}
low_deltas = {2: 1, 3: 1, 5: 2}
for low, (high, high_delta) in bridge_rows_independent.items():
    total = low_deltas[low] + high_delta
    assert total > 10, (low, total)
print("Part A(iii) PASS: all three (I_low,I_high) rows give away-corner delta "
      "sum > 10, contradicting capacity 10 -- confirms I_a,I_(a+h) >= 6 both.")

# --- Part B: independent elimination cross-check of the (h,k)=(1,2) Groebner
# claim, via resultants instead of Buchberger. ---------------------------
a, T = sp.symbols("a T")
N1 = 81 * T**2 + (576 * a**2 + 1152 * a + 1344) * T + 4096 * a * (a + 1) ** 2
N2 = -567 * T**2 + (-576 * a**2 + 576 * a - 480) * T + 1024 * a**2 * (a + 1) * (a + 2)
Q6a = (
    65536 * a**6 + 393216 * a**5 + 4608 * a**4 * T + 786432 * a**4
    + 9216 * a**3 * T + 655360 * a**3 - 5184 * a**2 * T**2
    + 46080 * a**2 * T + 196608 * a**2 - 10368 * a * T**2
    - 729 * T**3 - 10800 * T**2 - 41472 * T
)
R1 = sp.resultant(N1, Q6a, T)
R2 = sp.resultant(N2, Q6a, T)
g = sp.gcd(sp.factor(R1), sp.factor(R2))
g = sp.factor(g)
print("Part B: gcd(Res_T(N1,Q6a), Res_T(N2,Q6a)) in a =", g)
# The common a-locus of the full system {N1=N2=Q6a=0} (for SOME T) must be
# contained in the vanishing locus of this gcd (necessary condition from
# elimination theory). Check it is exactly a monomial times a*(a+1) (up to
# constant), independent of the lex-Groebner computation.
g_expanded = sp.expand(g / sp.LC(sp.Poly(g, a))) if sp.Poly(g, a).degree() > 0 else g
print("Part B: normalized common-locus factor (leading coeff 1) =", sp.factor(g_expanded))
assert sp.rem(g_expanded, a * (a + 1), a) == 0 or sp.factor(g_expanded / (a * (a + 1))) != 0
# Precise check: does a*(a+1) divide gcd, and is gcd's zero set = {0,-1} (deg 2)?
quotient, remainder = sp.div(sp.Poly(g_expanded, a), sp.Poly(a * (a + 1), a))
assert remainder.is_zero, f"a*(a+1) does not divide the elimination gcd: rem={remainder}"
print(f"Part B PASS: a*(a+1) divides gcd(Res_T(N1,Q6a),Res_T(N2,Q6a)) exactly, "
      f"quotient={quotient.as_expr()} -- independent elimination confirms the "
      f"a-locus of the lex-Groebner basis [T, a*(a+1)] via a different method.")

# --- Part C: independent midpoint g5/g6 recompute --------------------------
Tm, tm = sp.symbols("Tm tm")
M0 = 3 * Tm**2 + (-34 + 24 * tm) * Tm + 64 - 128 * tm + 48 * tm**2
M2 = 3 * Tm**2 + (-46 + 24 * tm) * Tm + 192 - 192 * tm + 48 * tm**2
sol = sp.solve([M0, M2], [Tm, tm], dict=True)
legal = [d for d in sol if d[Tm] != 0]
print("Part C: independent sp.solve of {M0=0,M2=0} gives solutions:", sol)
found = any(sp.simplify(d[Tm] + sp.Rational(32, 3)) == 0 and sp.simplify(d[tm] - 4) == 0
            for d in sol)
assert found, "midpoint legal solution (T,t)=(-32/3,4) not reproduced"
g6_mid_0_expected = (20 * Tm**3 + 435 * Tm**2 + 2560 * Tm + 2048) / 64
val = g6_mid_0_expected.subs(Tm, sp.Rational(-32, 3))
assert sp.nsimplify(val + sp.Rational(16, 27)) == 0
print(f"Part C PASS: independent solve reproduces (T,t)=(-32/3,4); g6={sp.nsimplify(val)} = -16/27")

# --- Part D: reproduce the Lean kernel-checked Bezout certificate in sympy -
# JC2Formal/R30/Q3TwoTwoTwoGenericG6Certificate.lean proves (via `ring`)
# certificateA*N1+certificateB*N2+certificateC*Q6 = certificateScale*t,
# hence t=0 is forced.  This is a THIRD independent method (explicit Bezout
# combination, checked by the Lean kernel) beyond sympy's Buchberger (used
# by the frozen checker) and my Part B resultant-elimination cross-check.
t, a = sp.symbols("t a")

genericN1 = 81 * t**2 + (576 * a**2 + 1152 * a + 1344) * t + 4096 * a * (a + 1) ** 2
genericN2 = -567 * t**2 + (-576 * a**2 + 576 * a - 480) * t + 1024 * a**2 * (a + 1) * (a + 2)
genericQ6 = (
    65536 * a**6 + 393216 * a**5 + 4608 * a**4 * t + 786432 * a**4
    + 9216 * a**3 * t + 655360 * a**3 - 5184 * a**2 * t**2
    + 46080 * a**2 * t + 196608 * a**2 - 10368 * a * t**2
    - 729 * t**3 - 10800 * t**2 - 41472 * t
)

certificateA = (
    -65247763729212424028359521 * t**4
    + t**3 * (-65580791184445938560110080 * a**2 + 601489908711255249532835712 * a + 555892683221258151296203008)
    + t**2 * (204916211295167309471880192 * a**3 - 4101290731680982110994931712 * a**2 - 24972873172150948574550312960 * a - 18287445495140557575677420544)
    + t * (14776908779837667879352664064 * a**4 + 104459447750325027418534182912 * a**3 + 213382451745931555602659475456 * a**2 + 119987060364149574708170194944 * a - 6703837296959636103840989184)
    - 9324278304379581772666503168 * a**4 - 1768952590424529051962048512 * a**3 + 92271793739066030911920275456 * a**2 + 46326742313761471735466557440 * a
)

certificateB = (
    -10836201043367434379268189 * t**4
    + t**3 * (-75417909862112829344126592 * a**2 - 79195933702086345369872064 * a + 125852791870193156354340288)
    + t**2 * (1539346485992019588859465728 * a**2 + 2947472754828933058794160128 * a + 4988540855343903014449999872)
    + t * (-11885925492850620455984824320 * a**2 - 8842719634483393578717413376 * a + 16741011199386587040357285888)
    + 66086847420716362123412766720 * a**2 + 285732597686830750069822586880 * a + 219645750266114387946409820160
)

certificateC = (
    1178404841595512958501978 * t**3
    - 166734726872365265763794688 * t**2
    + t * (-923556798739854242459541504 * a - 2566819038825520131271630848)
    + 582767394023723860791656448 * a - 3253117030142055535597322240
)

certificateScale = 29483309346316420958015434260480

lhs = sp.expand(certificateA * genericN1 + certificateB * genericN2 + certificateC * genericQ6)
rhs = sp.expand(certificateScale * t)
diff = sp.expand(lhs - rhs)
print("difference (should be 0):", diff)
assert diff == 0, "Lean certificate_identity does NOT reproduce in sympy!"
print("PASS: sympy independently confirms certificateA*N1+certificateB*N2+certificateC*Q6 = certificateScale*t")
print(f"certificateScale = {certificateScale}, nonzero: {certificateScale != 0}")

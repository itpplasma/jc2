#!/usr/bin/env python3
"""Exact checks for 02-result.md (SI-stein-trace).

A. Puiseux characteristic AT INFINITY of a one-place curve (p(t), q(t)):
   expand q as a Laurent series in z = p^(1/n1) (z = t + O(1)) and read off
   the characteristic exponents (gcd chain from n1), the Newton pairs, the
   Eisenbud--Neumann cabling pairs (p_i, a_i), the number of JSJ pieces of
   the exterior of the link at infinity K_inf, and g(K_inf).
   Convention: Newton pairs (p_i, q_i) from beta_i/n1 = q_1/p_1 + q_2/(p_1 p_2) + ...,
   cabling pairs a_1 = q_1, a_{i+1} = q_{i+1} + p_i p_{i+1} a_i.
B. D_n oracle: |det| of the boundary plumbing of the Danielewski surface
   D_n = {x^n z = y^2 - 1} (chart data q = n, N_c = n+1, e = 1) equals 2n,
   the absolute value predicted by the chart framing identity.
C. Coprime dictionary: the reviewed end arithmetic (0.1) versus the chart
   identity n + |c1.Sigma| = sl(beta) - 1; Theorem S's (4.2) is recovered
   verbatim, and (0.1) forces sl(beta) = 2g(T(A,B)) - 1 for a braid closing
   to T(A,-B), violating sl <= 2 tau - 1.
D. Parity and slack for the seven numeric chart cases of
   linking_framing_check.py (case I: K_cap = T(q,-j) mirror torus knots).
"""
from fractions import Fraction
from math import gcd
import sympy as sp

t, s = sp.symbols('t s')

def puiseux_at_infinity(p, q, order=14):
    """Return (n1, n2, exponent list [(e, c_e)] for c_e != 0 down to -order)."""
    n1 = sp.degree(p, t); n2 = sp.degree(q, t)
    # p(1/tau) = tau^{-n1} U(tau); want s = 1/z with s^{-n1} = p, i.e. s = tau U(tau)^{-1/n1}
    tau = sp.symbols('tau')
    U = sp.expand(p.subs(t, 1 / tau) * tau ** n1)
    Sser = sp.series(tau * U ** sp.Rational(-1, n1), tau, 0, order + 3).removeO()
    # invert tau = tau(s): fixed-point iteration on the truncated series
    tau_of_s = s
    for _ in range(order + 3):
        tau_of_s = sp.expand(sp.series(s + (tau_of_s - Sser.subs(tau, tau_of_s)), s, 0, order + 3).removeO())
    Q = sp.series(q.subs(t, 1 / tau_of_s), s, 0, order + 1).removeO()
    Q = sp.expand(Q)
    terms = []
    for e in range(n2, -order - 1, -1):
        c = Q.coeff(s, -e)
        if c != 0:
            terms.append((e, sp.nsimplify(c)))
    return int(n1), int(n2), terms

def characteristic_data(n1, terms):
    g = n1; chars = []
    for e, c in terms:
        if e % g != 0:
            chars.append(e); g = gcd(g, abs(e))
        if g == 1:
            break
    return chars, g

def cabling_pairs(n1, chars):
    """Newton pairs and EN cabling pairs from n1 and characteristic exponents."""
    pairs = []; a = []; gprev = n1; frac_prev = Fraction(0)
    for i, b in enumerate(chars):
        gi = gcd(gprev, abs(b)); pi = gprev // gi
        # beta_i/n1 = sum_{j<=i} q_j/(p_1...p_j); solve q_i
        prod = 1
        for (pj, qj) in pairs: prod *= pj
        qi = (Fraction(b, n1) - frac_prev) * prod * pi
        assert qi.denominator == 1
        qi = int(qi); pairs.append((pi, qi)); frac_prev = Fraction(b, n1)
        a_i = qi if i == 0 else qi + pairs[i - 1][0] * pi * a[-1]
        a.append(a_i); gprev = gi
    return pairs, list(zip([p for p, _ in pairs], a))

def genus_iterated(cab):
    g = 0;
    for (p, a) in cab:
        g = p * g + (p - 1) * (abs(a) - 1) // 2
    return g

def section_A():
    print("== A. Puiseux characteristic at infinity ==")
    cases = {
        "lam=3 deepest (4,10) member (SI-crossed-corridor)":
            (t**4 + 4*t, t**10 + 10*t**7 + 3*t**6 + 30*t**4 + 18*t**3 - 2*t**2 + 20*t),
        "C/280 deepest (4,6) family, a=1": (t**4 + t, t**6 + sp.Rational(3, 2)*t**3),
        "C/277 nonbirational control p=t^4+t^2, q=t^6+3/2t^4+3/8t^2":
            (t**4 + t**2, t**6 + sp.Rational(3, 2)*t**4 + sp.Rational(3, 8)*t**2),
        "generic-infinity (4,6) control p=t^4-t, q=t^6+t^5": (t**4 - t, t**6 + t**5),
        "coprime (2,3) control p=t^2, q=t^3+t": (t**2, t**3 + t),
    }
    for name, (p, q) in cases.items():
        n1, n2, terms = puiseux_at_infinity(p, q)
        chars, g = characteristic_data(n1, terms)
        print(f"{name}: n1={n1} n2={n2}")
        print("   nonzero exponents e (c_e):", [(e, str(c)) for e, c in terms[:12]])
        if g != 1:
            print(f"   gcd chain ends at {g} != 1 within the computed order: NON-BIRATIONAL or deeper order needed")
            continue
        pairs, cab = cabling_pairs(n1, chars)
        print(f"   characteristic exponents {chars}; Newton pairs {pairs}; EN cabling pairs {cab}")
        print(f"   K_inf = iterated torus knot with {len(cab)} cabling(s); g(K_inf)={genus_iterated(cab)}; "
              f"JSJ pieces of E(K_inf) = {len(cab)}; algebraic-cabling inequality a_2 > p1 p2 a1: "
              f"{'n/a' if len(cab) < 2 else (cab[1][1] > cab[0][0]*cab[1][0]*cab[0][1])}")

def section_B():
    print("== B. D_n boundary plumbing determinant vs chart |n_fr| = 2n ==")
    for n in range(1, 7):
        # chain C_1..C_{n-1}(-2), F0'(-2), C'_{n-1}..C'_1(-2) = 2n-1 vertices, plus S(0)-Finf(0) branch at F0'
        m = 2 * n - 1 + 2
        G = sp.zeros(m, m)
        for i in range(2 * n - 1):
            G[i, i] = -2
            if i + 1 < 2 * n - 1:
                G[i, i + 1] = G[i + 1, i] = 1
        mid = n - 1
        S, F = 2 * n - 1, 2 * n
        G[mid, S] = G[S, mid] = 1; G[S, F] = G[F, S] = 1
        det = G.det()
        q, Nc, w = n, n + 1, -(n - 1)          # chart (q=n, N_c=n+1, beta=w^n): w(beta) = -(n-1)
        n_fr = -Nc + w
        print(f"   D_{n}: |det G_B| = {abs(det)}, chart n_fr = {n_fr}, |n_fr| = {abs(n_fr)}, "
              f"{'PASS' if abs(det) == abs(n_fr) == 2*n else 'FAIL'}")

def section_C():
    print("== C. Coprime end arithmetic (0.1) against the chart dictionary ==")
    print("   (0.1): n = 1-AB, e = 2AB-A-B-1, K_cap = T(A,-B); chart: n + |c1.Sigma| = sl(beta) - 1 = w - q - 1")
    bad = 0
    for A in range(2, 8):
        for B in range(A + 1, 12):
            if gcd(A, B) != 1: continue
            n, e = 1 - A * B, 2 * A * B - A - B - 1
            g = (A - 1) * (B - 1) // 2
            lhs = n + (e - 1)                     # Theorem S left side
            sl = n + e                            # chart: sl(beta) = n + e
            tau_mirror = -g
            thmS = lhs <= 2 * tau_mirror          # Theorem S (4.2): must be False
            plam = sl <= 2 * tau_mirror - 1       # Plamenevskaya bound for the chart braid: must be False
            assert lhs == 2 * g - 2 and sl == 2 * g - 1
            if thmS or plam: bad += 1
    print(f"   all coprime 2<=A<B<12: n+|c1.Sigma| = 2g-2 (Theorem S), sl(beta) = 2g-1 = Bennequin value of T(A,B);"
          f" both bounds violated for every pair: {'PASS' if bad == 0 else 'FAIL'}")
    print("   mutation: replace T(A,-B) by T(A,B) (tau=+g): n+|c1| = 2g-2 <= 2g holds, so the chirality is load-bearing"
          " in Theorem S; in the chart dictionary a positive-braid K_cap would need sl <= 2g-1, satisfied with equality:"
          " the chart identity alone does not exclude a chart with sl = 2g-1 and positive K_cap.")

def section_D():
    print("== D. Parity and slack for the numeric chart cases ==")
    cases = [(1, 6, 0, None), (2, 3, -1, (2, 1)), (3, 4, -2, (3, 1)), (2, 5, -3, (2, 3)), (3, 4, -4, (3, 2)),
             (3, 5, -8, (3, 4)), (2, 3, 1, None)]
    for q, Nc, w, tk in cases:
        e = Nc - q; n = -Nc + w; c1 = e - 1
        par = (n - c1) % 2 == 0
        line = f"   q={q} Nc={Nc} w={w}: n={n}, e={e}, |c1.Sigma|={c1}, n+|c1| = {n + c1} = sl-1 with sl={w - q}; parity n = c1 mod 2: {par}"
        if tk:
            a, b = tk; tau = -((a - 1) * (b - 1)) // 2 if b > 1 else 0
            line += f"; K_cap=T({a},-{b}), 2tau={2*tau}, MPV slack 2tau-(n+|c1|)={2*tau - (n + c1)} (= 2q = {2*q})"
        print(line)

if __name__ == "__main__":
    section_A(); section_B(); section_C(); section_D()

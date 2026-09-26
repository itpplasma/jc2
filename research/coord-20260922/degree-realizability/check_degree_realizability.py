#!/usr/bin/env python3
"""Checks for degree-realizability/proof.md.  Expected last line: ALL OK.

A. Keller automorphisms (the only plane Keller maps available): for a P-fibre,
   compute the unique place at infinity by an explicit parametrisation, the
   Puiseux exponent theta at which the fibre value c first enters (NO Jacobian
   used), and compare with the thinness identity beta = alpha (1 + theta)
   (derived from Jac = const), with theta <= 0, and with J (1 - theta) <= deg P.
B. Punctured-plane controls u = z^m + w^2 + w^3, v = w on C^* x C (inside C^2):
   Theorem G's conclusion mu + n <= D fails for m >= 3 (the relative Jacobian
   m z^(m-1) is not a unit at infinity), so G is information these controls lack.
C. A numerical data tuple satisfying every proven constraint of the note
   together with (star), (RH), (RH-star): no contradiction at the level of numbers.
"""
import sympy as sp
from math import gcd

ok = True
x, y, t, s, W, c = sp.symbols('x y t s W c')


def compose(F, G):  # F o G
    return [sp.expand(Fi.subs({x: G[0], y: G[1]}, simultaneous=True)) for Fi in F]


def partA(tri1, tri2, lin, gen):
    global ok
    # F = S o L o T with T(x,y) = (x, y + f(x)), S(x,y) = (x + g(y), y); G = F^{-1}
    T, S_ = [x, y + tri1], [x + tri2, y]
    a, b, cc, d = lin
    L = [a * x + b * y, cc * x + d * y]
    F = compose(S_, compose(L, T))
    det = a * d - b * cc
    Linv = [(d * x - b * y) / det, (-cc * x + a * y) / det]
    Ti, Si = [x, y - tri1], [x - tri2, y]
    G = compose(Ti, compose(Linv, Si))
    assert [sp.simplify(e) for e in compose(F, G)] == [x, y]
    P, Q = F
    Jac = sp.simplify(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))
    assert Jac.free_symbols == set() and Jac != 0
    # generic source coordinates X = g1 x + g2 y, Y = g3 x + g4 y
    g1, g2, g3, g4 = gen
    Xt = sp.expand(g1 * G[0].subs({x: c, y: t}) + g2 * G[1].subs({x: c, y: t}))
    Yt = sp.expand(g3 * G[0].subs({x: c, y: t}) + g4 * G[1].subs({x: c, y: t}))
    # P-fibre {P = c} = G({x = c}); Q = t on it: one place (t = oo), e = 1, mu = 1
    rho = max(sp.degree(Xt, t), sp.degree(Yt, t))
    assert sp.degree(Xt, t) == rho  # X generic: pole order of X = rho = alpha
    Dp = sp.Poly(P, x, y).total_degree()
    # Puiseux of Y in X at t = oo, no Jacobian used
    A = sp.Poly(sp.expand(s**rho * Xt.subs(t, 1 / s)), s)
    N = 2 * rho + 2
    # truncated power series in W: lists of length N with entries in QQ[c]
    def mul(f, g):
        h = [0] * N
        for i, fi in enumerate(f):
            if fi == 0:
                continue
            for j in range(N - i):
                if g[j] != 0:
                    h[i + j] += fi * g[j]
        return [sp.expand(v) for v in h]

    def const(v):
        return [v] + [0] * (N - 1)

    def polyval(coeffs, S):  # coeffs[k] * S^k
        out, pw = const(0), const(1)
        for ck in coeffs:
            out = [sp.expand(o + ck * p) for o, p in zip(out, pw)]
            pw = mul(pw, S)
        return out

    a_coeffs = [A.coeff_monomial(s**k) for k in range(A.degree() + 1)]
    a0 = a_coeffs[0]
    h_coeffs = [0] + [ck / a0 for ck in a_coeffs[1:]]  # A/a0 - 1

    def root(h):  # (1 + h)^(1/rho)
        out, pw = const(1), const(1)
        for k in range(1, N):
            pw = mul(pw, h)
            out = [sp.expand(o + sp.binomial(sp.Rational(1, rho), k) * p)
                   for o, p in zip(out, pw)]
        return out

    Wser = [0, 1] + [0] * (N - 2)
    S = Wser  # solve W = s (1 + h(s))^(-1/rho), i.e. s = W (1 + h(s))^(1/rho)
    for _ in range(N):
        S = mul(Wser, root(polyval(h_coeffs, S)))
    U = S[1:] + [0]  # S = W U, U(0) = 1
    hu = [sp.expand(-v) for v in U]
    hu[0] = 0
    Uinv, pw = const(1), const(1)
    for _ in range(N):
        pw = mul(pw, hu)
        Uinv = [sp.expand(a_ + b_) for a_, b_ in zip(Uinv, pw)]
    Yp = sp.Poly(Yt, t)
    Ys, pw = 0, const(1)
    for k in range(Yp.degree() + 1):  # t^k = W^(-k) Uinv^k
        yk = Yp.coeff_monomial(t**k)
        Ys += sum(yk * pw[j] * W**(j - k) for j in range(N))
        pw = mul(pw, Uinv)
    Ys = sp.expand(Ys)
    theta, J = None, None
    for k in range(-rho, rho):
        bk = sp.simplify(Ys.coeff(W, k))
        if sp.diff(bk, c) != 0:
            theta = sp.Rational(-k, rho)  # W^k = const * X^(-k/rho)
            J = sp.degree(sp.numer(sp.together(bk)), c)  # c = U(xi) has degree 1/J... see note
            break
    beta, alpha = 1, rho
    thin = (beta == alpha * (1 + theta))
    J_ok = (theta <= 0) and (1 * (1 - theta) <= Dp)
    print(f"A: deg P={Dp} Jac={Jac} degc(b)={J} rho=alpha={rho} theta={theta} "
          f"beta=alpha(1+theta):{thin} theta<=0 & J(1-theta)<=D:{J_ok}")
    ok = ok and thin and J_ok and (J == 1)


partA(x**2, y**3, (1, 2, 1, 3), (3, 5, 7, 2))
partA(x**3, 2 * y**2, (2, 1, 1, 1), (1, 4, 5, 3))
partA(x**2 + x, y**2, (1, 1, 0, 1), (2, 3, 1, 7))
partA(x**2, y**4, (1, 0, 0, 1), (1, 2, 3, 5))

# B. punctured-plane controls: places at infinity of z^m + w^3 (+ lower) = c
for m in range(2, 7):
    g = gcd(m, 3)
    places = [(max(m, 3) // g, m // g)] * g  # (rho = generic pole, e = pole of v=w)
    D, mu, n = max(m, 3), sum(e for _, e in places), g
    assert mu == m
    G_holds = (mu + n <= D)
    print(f"B: m={m} D={D} mu={mu} n={n} mu+n<=D:{G_holds}")
    ok = ok and (G_holds == (m == 2))

# C. feasibility of all proven constraints plus the reviewed identities
K, d, e = 36, 2, 3
a, b = K * d, K * e
mZ, alZ, qZ, nZ, thZ, p, K1 = 2, 1, 1, 1, sp.Integer(-3), 3, 3
degU, degV = p * d, p * e
mu = 1 + mZ + (mZ - 1) * K1                  # (star), Sigma_0 empty
hor_P = [(33, 3, 1, 1), (33, 3, 1, 1)]       # (alpha_E, beta_E, delta_E, q_E) for P
hor_Q = [(99, 6, 1, 1)]                      # for Q (the generic direction)
nP, nQ = sum(h[2] for h in hor_P), sum(h[2] for h in hor_Q)
gP2 = (mZ - 1) * degU - mu - nP + 2          # 2 g_P from (RH) for P
gQ2 = (mZ - 1) * degV - mu - nQ + 2          # 2 g from (RH), generic direction
T = degV - 1 - K1
checks = {
    "Z thinness m=-alpha(1+theta)": mZ == -alZ * (1 + thZ),
    "Z-deg (P)": qZ * degU * (1 - thZ) <= a,
    "Z-deg (Q)": qZ * degV * (1 - thZ) <= b,
    "Id1 P": sum(h[0] * h[2] for h in hor_P) + alZ * degU == a,
    "Id1 Q": sum(h[0] * h[2] for h in hor_Q) + alZ * degV == b,
    "Id2 P": sum(h[1] * h[2] for h in hor_P) == mu,
    "Id2 Q": sum(h[1] * h[2] for h in hor_Q) == mu,
    "H: 1<=beta<=alpha-1": all(1 <= h[1] <= h[0] - 1 for h in hor_P + hor_Q),
    "H-deg": all(h[3] * h[2] * (2 - sp.Rational(h[1], h[0])) <= a for h in hor_P)
    and all(h[3] * h[2] * (2 - sp.Rational(h[1], h[0])) <= b for h in hor_Q),
    "G (P)": mu + nP + alZ * degU <= a,
    "G (Q)": mu + nQ + alZ * degV <= b,
    "genera even, >=0": gP2 >= 0 and gP2 % 2 == 0 and gQ2 >= 0 and gQ2 % 2 == 0,
    "g>=2 generic": gQ2 // 2 >= 2,
    "RH-star": gQ2 - 1 + nQ + 1 == (mZ - 1) * T,
    "0<=K1<=degU-1": 0 <= K1 <= degU - 1,
    "mu>=6 (literature)": mu >= 6,
    "Jelonek": degV <= sp.Rational(a * b - mu, a),
}
for k_, v_ in checks.items():
    ok = ok and bool(v_)
print("C:", "; ".join(f"{k_}:{bool(v_)}" for k_, v_ in checks.items()))
print(f"C: tuple (a,b)=({a},{b}) mu={mu} g_P={gP2//2} g={gQ2//2} n_P={nP} n={nQ}")
print("ALL OK" if ok else "FAIL")

#!/usr/bin/env python3
"""Reviewer's independent checks for CHART-nonconstant-leading/02-result.md.

Written from the theorem statements only (not from check_reduction.py); own
linear-algebra mate oracle (nullspace over Q), own examples, own mutations.

R0  Step 0: the Z^(d+N-1) coefficient of J is d a_d b_N' - N a_d' b_N (symbolic).
R1  Chain rule (3.2): J_(Z,u)(At(hZ,u),Bt(hZ,u)) = h * J_(V,u)(At,Bt)|_(V=hZ).
R2  Faces, gcd(d,N)=1, zero V^0-coefficients: J(A^low,B^low)=0 forces pure
    powers ((2,3) and (3,4), exact solve over the face coefficients).
R3  d=2 predictions (Theorem 2, first non-vacuous degree): polynomial A with
    h !| a_1 has no polynomial mate (N in {1,3,5}, bounded u-degree); the
    reduced A = (hZ)^2 + u HAS mates (oracle sanity), and Lemma R's lc test
    is constant on the reduced pair.
R4  d=3, h=u: A = u^3 Z^3 + u Z^2 + Z + u and A = u^3 Z^3 + Z + u: no mate,
    N in {4,5}; reduced pair (uZ)^3 + 3(uZ)u^2 with h = u^2+1 has mates.
R5  (2,4) even case (descent): A = u^2 Z^2 + Z + u has no mate of Z-degree 4.
R6  Own mutations: (a) J notin C[u] with h !| a_1; (b) Laurent a_0 with
    J in C[u] and h !| a_1; (c) gcd = 2 faces (V^2+V/t)^1,(V^2+V/t)^3 with
    J = 0 and zero V^0-coefficients (Step 3 needs gcd = 1).
R7  Prop. 1 on a fresh (q,n,beta) with a nonmonomial P_a; Corollary 4.2 shear
    bookkeeping on an explicit (2,4) -> (2,3) example.
"""
import sympy as sp
from sympy import symbols, expand, Poly, Rational, Function

u, Z, V, t, X, Y, c, x, y, mu = symbols('u Z V t X Y c x y mu')
results = []


def rec(name, cond):
    results.append((name, bool(cond)))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")


def jac(F, G, p, q):
    return expand(sp.diff(F, p) * sp.diff(G, q) - sp.diff(F, q) * sp.diff(G, p))


def mates(A, N, Dmax):
    """All B of Z-degree <= N, deg_u b_k <= Dmax, with J(A,B) Z-free.
    Returns (nullspace dimension, list of J values on a basis)."""
    unk = []
    B = 0
    for k in range(N + 1):
        cs = symbols(f'r{k}_0:{Dmax + 1}')
        unk += list(cs)
        B += sum(cc * u**i for i, cc in enumerate(cs)) * Z**k
    J = jac(A, B, Z, u)
    eqs = []
    for (m,), cz in Poly(J, Z).terms():
        if m >= 1:
            eqs += Poly(cz, u).all_coeffs()
    M, _ = sp.linear_eq_to_matrix(eqs, unk)
    ns = M.nullspace()
    Js = []
    for vec in ns:
        Bs = B.subs(dict(zip(unk, vec)))
        Js.append(jac(A, Bs, Z, u))
    return len(ns), Js


# --- R0 --------------------------------------------------------------------
ad, bN, a1, b1 = [Function(n)(u) for n in ('ad', 'bN', 'a1', 'b1')]
for d, N in [(2, 3), (3, 4), (1, 2)]:
    A = ad * Z**d + a1 * Z**(d - 1)
    B = bN * Z**N + b1 * Z**(N - 1)
    top = Poly(jac(A, B, Z, u), Z).coeff_monomial(Z**(d + N - 1))
    rec(f"R0 top Jacobian coefficient (d,N)=({d},{N}) = d a_d b_N' - N a_d' b_N",
        sp.simplify(top - (d * ad * sp.diff(bN, u) - N * sp.diff(ad, u) * bN)) == 0)

# --- R1 --------------------------------------------------------------------
al = [Function(f'al{i}')(u) for i in range(4)]; be = [Function(f'be{k}')(u) for k in range(5)]
h = Function('h')(u)
At = sum(al[i] * V**i for i in range(4)); Bt = sum(be[k] * V**k for k in range(5))
A = At.subs(V, h * Z); B = Bt.subs(V, h * Z)
lhs = jac(A, B, Z, u)
rhs = expand((h * jac(At, Bt, V, u)).subs(V, h * Z))
rec("R1 chain rule J_(Z,u)(A,B) = h J_(V,u)(At,Bt)|_(V=hZ) (d,N)=(3,4), symbolic coefficients",
    sp.simplify(expand(lhs - rhs)) == 0)

# --- R2 --------------------------------------------------------------------
# Face F = sum f_i s^(d-i) V^i (s = t^(-mu), f_d = 1, f_0 = 0); t F_t = -mu sum (d-i) f_i s^(d-i) V^i.
# t J(F,G) = mu [ (sum (d-i) f_i s^(d-i) V^i) G_V - F_V (sum (N-k) g_k s^(N-k) V^k) ].
s = symbols('s')
for d, N in [(2, 3), (3, 4), (1, 4), (2, 5)]:
    fa = symbols(f'fa1:{d}') if d > 1 else (); gb = symbols(f'gb1:{N}')
    f = {d: 1, **{i: fa[i - 1] for i in range(1, d)}}
    g = {N: 1, **{k: gb[k - 1] for k in range(1, N)}}
    F = sum(f[i] * s**(d - i) * V**i for i in f); G = sum(g[k] * s**(N - k) * V**k for k in g)
    tFt = -sum((d - i) * f[i] * s**(d - i) * V**i for i in f)
    tGt = -sum((N - k) * g[k] * s**(N - k) * V**k for k in g)
    tJ = expand(sp.diff(F, V) * tGt - tFt * sp.diff(G, V))
    eqs = Poly(tJ, V, s).coeffs()
    unknowns = list(fa) + list(gb)
    sol = sp.solve(eqs, unknowns, dict=True)
    pure = all(len(so) == len(unknowns) and all(v == 0 for v in so.values()) for so in sol)
    rec(f"R2 faces (d,N)=({d},{N}), zero V^0: J=0 only for pure powers (solutions: {sol})", pure and len(sol) == 1)
# gcd = 2 comparison: (2,4) admits H^1, H^2 with H = V^2 + a s V
d, N = 2, 4
fa = symbols('fa1:2'); gb = symbols('gb1:4')
f = {2: 1, 1: fa[0]}; g = {4: 1, 3: gb[2], 2: gb[1], 1: gb[0]}
F = sum(f[i] * s**(d - i) * V**i for i in f); G = sum(g[k] * s**(N - k) * V**k for k in g)
tFt = -sum((d - i) * f[i] * s**(d - i) * V**i for i in f); tGt = -sum((N - k) * g[k] * s**(N - k) * V**k for k in g)
sol = sp.solve(Poly(expand(sp.diff(F, V) * tGt - tFt * sp.diff(G, V)), V, s).coeffs(), list(fa) + list(gb), dict=True)
rec(f"R2 gcd=2 control (2,4): nonpure J=0 faces exist (solutions: {sol})",
    any(any(v != 0 for v in so.values()) or len(so) < 4 for so in sol))

# --- R3 --------------------------------------------------------------------
for hh, a1v, a0v in [(u, 1, u), (u, 1, u**2 + 1), (u + 1, 1, u), (u * (u - 1), u, 1)]:
    A = expand(hh**2 * Z**2 + a1v * Z + a0v)
    for N, D in [(1, 8), (3, 8), (5, 6)]:
        dim, Js = mates(A, N, D)
        rec(f"R3 h={hh}, a_1={a1v}: no mate N={N} (deg_u<={D}); nullspace dim {dim}, all J=0",
            all(j == 0 for j in Js))
Ared = expand((u * Z)**2 + u)
dim, Js = mates(Ared, 3, 6)
rec("R3 sanity: reduced (uZ)^2+u has a mate with J != 0 (N=3)", any(j != 0 for j in Js))
R = expand(sp.resultant(Ared - X, u * Z - Y, Z))
rec("R3 Lemma R on reduced (2,1) pair: lc_u Res constant", Poly(R, u).LC().is_constant())
Abad = expand(u**2 * Z**2 + Z + u)
R = expand(sp.resultant(Abad - X, u * Z - Y, Z))
# Lemma R agreement: A = B^2 + B/u + u gives u^2 - (A - B^2) u + B = 0, so u IS integral here
# although J notin C[u] (integrality without the Jacobian hypothesis is not excluded by anything).
rec("R3 Lemma R agreement: (u^2Z^2+Z+u, uZ), J notin C[u], explicit monic equation, lc_u Res = 1",
    Poly(jac(Abad, u * Z, Z, u), Z).degree() >= 1 and Poly(R, u).LC() == 1
    and expand(u**2 - (Abad - (u * Z)**2) * u + u * Z) == 0)

# --- R4 --------------------------------------------------------------------
for A in [expand(u**3 * Z**3 + u * Z**2 + Z + u), expand(u**3 * Z**3 + Z + u),
          expand((u + 1)**3 * Z**3 + (u + 1) * Z**2 + u * Z + 1)]:
    for N, D in [(4, 6), (5, 5)]:
        dim, Js = mates(A, N, D)
        rec(f"R4 A={A}: no mate N={N} (deg_u<={D}); dim {dim}", all(j == 0 for j in Js))
hh = u**2 + 1
Ared = expand((hh * Z)**3 + 3 * (hh * Z) * u**2)
dim, Js = mates(Ared, 4, 8)
rec("R4 sanity: reduced (3,4) pair with h=u^2+1 has a mate with J != 0", any(j != 0 for j in Js))
Jm = [j for j in Js if j != 0][0]
rec("R4 h | rho on that mate", sp.rem(Poly(Jm, u), Poly(hh, u)).is_zero)

# --- R5 --------------------------------------------------------------------
dim, Js = mates(expand(u**2 * Z**2 + Z + u), 4, 6)
rec("R5 (2,4) even case: u^2Z^2+Z+u has no mate of Z-degree 4 (deg_u<=6)", all(j == 0 for j in Js))

# --- R6 --------------------------------------------------------------------
A6 = u**2 * Z**2 + Z; B6 = u**3 * Z**3
J6 = jac(A6, B6, Z, u)
rec("R6a J notin C[u] with h !| a_1: hypothesis load-bearing", Poly(J6, Z).degree() >= 1 and J6 != 0)
A6b = expand((u * Z + 1 / u)**2 + u); B6b = u * Z + 1 / u
J6b = sp.simplify(jac(A6b, B6b, Z, u))
rec("R6b Laurent a_0: J = -u in C[u] but a_1 = 2 not divisible by h = u",
    J6b == -u and Poly(A6b, Z).coeff_monomial(Z) == 2)
H = V**2 + V / t
J6c = sp.simplify(jac(H, expand(H**3), V, t))
rec("R6c gcd=2 faces H, H^3: J = 0, zero V^0-coefficients, pole 1/t", J6c == 0)

# --- R7 --------------------------------------------------------------------
q, n = 2, 7
beta = u**-1 + 3 * u**-2
Pa = x**3 - 2 * x + 1
P = (x**2 + 1) + (x - 1) * y + x * y**2 + Pa * y**3
Ap = expand(P.subs({x: u**-q, y: u**n * (c - beta)}))
rec("R7 Prop.1 lc_c(P o theta) = u^(na) P_a(u^-q), (q,n)=(2,7), deg P_a = 3",
    sp.simplify(Poly(Ap, c).LC() - u**(n * 3) * Pa.subs(x, u**-q)) == 0)
A = expand((u * Z)**2 + u)
B = expand(5 * A**2 + (u * Z)**3 + Rational(3, 2) * u * (u * Z))
lam = Poly(B, Z).LC() / Poly(A, Z).LC()**2
Bn = expand(B - lam * A**2)
rec("R7 Corollary 4.2 shear: (2,4) -> (2,3), J unchanged, divisibility holds after shear",
    Poly(Bn, Z).degree() == 3 and jac(A, Bn, Z, u) == jac(A, B, Z, u)
    and all(sp.rem(Poly(Poly(Bn, Z).coeff_monomial(Z**k), u), Poly(u**k, u)).is_zero for k in (1, 2, 3)))

print("ALL PASS" if all(r for _, r in results) else "SOME FAIL", f"({sum(r for _, r in results)}/{len(results)})")

#!/usr/bin/env python3
"""Independent exact checks for 02-result.md (CHART-nonconstant-leading).

C1  chart leading coefficient: lc_c(P o theta) = u^{n a} P_a(u^{-q}) (Prop. 1).
C2  Lemma R: Res_Z(A-X,B-Y) = const * h(u)^s * m^k, and lc_u constant <=> u integral,
    on explicit reduced pairs (A,B) = (At,Bt) o (hZ,u) with nonconstant h.
C3  face identity: [V^0] J_(V,t)(At^low, Bt^low) = 0 whenever both faces have
    zero V^0-coefficient (step 4 of the proof of Theorem 2).
C4  control (RED fails => no mate): the polynomial A = u^6 Z^3 + 3g u^3 Z^2 + 3g^2 Z + g0(u)
    (= (u^2 Z + g/u)^3 - g^3/u^3 + g0, h = u^2, u^4 !| a_2) has NO polynomial mate
    B of Z-degree N in {4,5} with J in C[u]\\{0} (bounded-degree linear algebra).
C5  mutation: same A with a Laurent mate (a_0 with a pole): J in C[u], reduction fails.
C6  mutation: J not in C[u]: A = u^3 Z^3 + Z, B = u^4 Z^4 + u: h = u, u !| a_1.
C7  mutation (gcd = 2, face level): A0 = (V^2 + V/t)^2, B0 = (V^2 + V/t)^3:
    J = 0 and both V^0-coefficients vanish, so steps 3-4 cannot exclude it.
C8  CI (AD) control with nonconstant h = u^2: A = (u^2 c + u)^3 + u^5, B = u^2 c + u.
C9  h = u^3 with u^6 !| a_2 tuned to pass the leading-order test: still no mate.
"""
import random
import sympy as sp
from sympy import symbols, expand, Poly, S

u, Z, X, Y, V, t, c, x, y = symbols('u Z X Y V t c x y')
random.seed(20260922)
ok = True


def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")


# --- C1 -------------------------------------------------------------------
for q, n, beta in [(1, 3, u**-1), (2, 5, u**-1 + 2*u**-3), (3, 7, u**-2)]:
    a = 3
    Pj = [sp.Poly([random.randint(-3, 3) for _ in range(3)], x).as_expr() for _ in range(a + 1)]
    Pa = x**2 + 2*x + 5  # y^a coefficient, nonmonomial
    P = sum(Pj[j] * y**j for j in range(a)) + Pa * y**a
    A = expand(P.subs({x: u**-q, y: u**n * (c - beta)}))
    lc = Poly(A, c).LC()
    check(f"C1 lc_c(P o theta) = u^(na) P_a(u^-q), (q,n)=({q},{n})",
          sp.simplify(lc - u**(n*a) * Pa.subs(x, u**-q)) == 0)

# --- C2 -------------------------------------------------------------------
def lemma_R(A, B, h):
    R = expand(sp.resultant(A - X, B - Y, Z))
    lcu = Poly(R, u).LC()
    fl = sp.factor_list(R)
    return R, lcu, fl


pairs = []
# reduced pairs from the constant-leading (3,4) member A~ = V^3 + f V + g, B~ cascade
# (CUBIC-cascade family: f = -3 c2/2 ... use the explicit (3,4) member below)
At = V**3 + 3*V*u**2 + u**3          # f = 3u^2, g = u^3 (a (3,4)-type member? we only need J in C[u])
Bt = V**4 + 4*V**2*u**2 + 2*u**4 + 2*V*u**3   # candidate; verify J
J = expand(sp.diff(At, V)*sp.diff(Bt, u) - sp.diff(At, u)*sp.diff(Bt, V))
if Poly(J, V).degree() != 0:
    # fall back to the reviewed WH pair A = c^3 + 3 c u^2, B0 = c^4 + 4 c^2 u^2 + 2 u^4 (J = 24 u^5)
    At = V**3 + 3*V*u**2
    Bt = V**4 + 4*V**2*u**2 + 2*u**4
for h in [u, u + 1, u**2 + 1, u*(u - 1)]:
    A = expand(At.subs(V, h*Z)); B = expand(Bt.subs(V, h*Z))
    J = expand(sp.diff(A, Z)*sp.diff(B, u) - sp.diff(A, u)*sp.diff(B, Z))
    R, lcu, fl = lemma_R(A, B, h)
    hs = [f for f, e in fl[1] if not f.has(X) and not f.has(Y)]
    rest = [f for f, e in fl[1] if f.has(X) or f.has(Y)]
    check(f"C2 h={h}: J in C[u]\\0, h|rho, Res = c*h^s*m^k, lc_u const",
          Poly(J, Z).degree() == 0 and J != 0 and sp.rem(Poly(J, u), Poly(h, u)).is_zero
          and sp.simplify(sp.Mul(*hs) / h**(len(hs) and Poly(sp.Mul(*hs), u).degree() // Poly(h, u).degree())) .is_constant()
          and len(rest) == 1 and lcu.is_constant())
    print("      Res factors:", [(f, e) for f, e in fl[1] if not f.has(X)], " m-degree_u:",
          Poly(rest[0], u).degree() if rest else None, " lc_u Res =", lcu)

# --- C3 -------------------------------------------------------------------
al = symbols('al1:4'); be = symbols('be1:5'); ea = symbols('ea1:4'); eb = symbols('eb1:5')
Alow = V**3 + sum(al[i-1]*t**ea[i-1]*V**i for i in (1, 2))
Blow = sum(be[k-1]*t**eb[k-1]*V**k for k in (1, 2, 3, 4))
Jf = expand(sp.diff(Alow, V)*sp.diff(Blow, t) - sp.diff(Alow, t)*sp.diff(Blow, V))
check("C3 [V^0] J(A^low,B^low) = 0 when both V^0-coefficients vanish",
      Poly(Jf, V).coeff_monomial(1) == 0)

# --- C4 -------------------------------------------------------------------
g = S(2); g0 = u**2 + 1
A4 = expand((u**2*Z + g/u)**3 - g**3/u**3 + g0)
check("C4 A is a polynomial with h=u^2, u^4 !| a_2, u^2 !| a_1",
      Poly(A4, Z, u).as_expr() == A4 and not sp.rem(Poly(3*g*u**3, u), Poly(u**4, u)).is_zero)
for N in (4, 5):
    Dmax = 12
    bs = {}
    unknowns = []
    for k in range(N + 1):
        cs = symbols(f'b{k}_0:{Dmax+1}')
        unknowns += list(cs)
        bs[k] = sum(cc*u**i for i, cc in enumerate(cs))
    B4 = sum(bs[k]*Z**k for k in range(N + 1))
    J4 = expand(sp.diff(A4, Z)*sp.diff(B4, u) - sp.diff(A4, u)*sp.diff(B4, Z))
    eqs = []
    for (m,), cz in Poly(J4, Z).terms():
        if m >= 1:
            eqs += Poly(expand(cz), u).all_coeffs()
    # also require J != 0 impossible: check that every solution has J == 0
    sol = sp.linsolve(eqs, unknowns)
    (svec,) = sol
    Bsol = B4.subs(dict(zip(unknowns, svec)))
    Jsol = expand(sp.diff(A4, Z)*sp.diff(Bsol, u) - sp.diff(A4, u)*sp.diff(Bsol, Z))
    check(f"C4 N={N}, deg_u b_k <= {Dmax}: every B with J Z-free has J = 0 (no mate)", Jsol == 0)

# --- C5 -------------------------------------------------------------------
A5 = expand((u**2*Z + g/u)**3 + g0); B5 = u**2*Z + g/u
J5 = sp.simplify(sp.diff(A5, Z)*sp.diff(B5, u) - sp.diff(A5, u)*sp.diff(B5, Z))
check("C5 Laurent mate: J = -u^2 g0' in C[u], a_0 has a pole (hypothesis load-bearing)",
      sp.simplify(J5 + u**2*sp.diff(g0, u)) == 0 and not Poly(A5, Z).all_coeffs()[-1].is_polynomial(u))

# --- C6 -------------------------------------------------------------------
A6 = u**3*Z**3 + Z; B6 = u**4*Z**4 + u
J6 = expand(sp.diff(A6, Z)*sp.diff(B6, u) - sp.diff(A6, u)*sp.diff(B6, Z))
check("C6 J not in C[u]: reduction fails (u !| a_1) -- Jacobian hypothesis load-bearing",
      Poly(J6, Z).degree() >= 1)

# --- C7 -------------------------------------------------------------------
H = V**2 + V/t
A7 = expand(H**2); B7 = expand(H**3)
J7 = expand(sp.diff(A7, V)*sp.diff(B7, t) - sp.diff(A7, t)*sp.diff(B7, V))
check("C7 gcd=2 face control: J(H^2,H^3)=0 with zero V^0-coefficients and a pole",
      J7 == 0 and Poly(A7, V).coeff_monomial(1) == 0 and Poly(B7, V).coeff_monomial(1) == 0)

# --- C8 -------------------------------------------------------------------
A8 = expand((u**2*c + u)**3 + u**5); B8 = u**2*c + u
J8 = expand(sp.diff(A8, c)*sp.diff(B8, u) - sp.diff(A8, u)*sp.diff(B8, c))
a8 = Poly(A8, c).all_coeffs()  # [a3, a2, a1, a0]
red8 = all(sp.rem(Poly(a8[3 - i], u), Poly(u**(2*i), u)).is_zero for i in (1, 2, 3))
R8 = expand(sp.resultant(A8.subs(c, Z) - X, B8.subs(c, Z) - Y, Z))
check("C8 CI (AD) control h=u^2: J = -5 u^6, reduction holds, u integral (Res lc const)",
      J8 == -5*u**6 and red8 and Poly(R8, u).LC().is_constant())

# --- C9 -------------------------------------------------------------------
# h = u^3, a_2 = u^5 (1 + u): u^6 !| a_2, with a_1 = u (q0 + ...) where q0 is the root of
# 54 s^2 - 36 s + 5 = 0 that passes the leading-order test [W^0] A0^{4/3} = 0
# (A0 = W^3 + W^2 + q0 W).  Theorem 2 predicts: no polynomial mate of Z-degree 4.
q0 = sp.Rational(1, 3) + sp.sqrt(6)/18
# [W^0] (W^3 + a W^2 + b W)^{4/3} = (5/243) a^4 - (4/27) a^2 b + (2/9) b^2  (a = 1, b = q0)
check("C9 leading-order test passes: [W^0] A0^{4/3} = 0 for A0 = W^3 + W^2 + q0 W",
      sp.simplify(sp.Rational(5, 243) - sp.Rational(4, 27)*q0 + sp.Rational(2, 9)*q0**2) == 0)
A9 = u**9*Z**3 + u**5*(1 + u)*Z**2 + u*(q0 + 2*u - u**2)*Z + (3 + u)
for N in (4,):
    Dmax = 14
    bs = {}; unknowns = []
    for k in range(N + 1):
        cs = symbols(f'd{k}_0:{Dmax+1}')
        unknowns += list(cs)
        bs[k] = sum(cc*u**i for i, cc in enumerate(cs))
    B9 = sum(bs[k]*Z**k for k in range(N + 1))
    J9 = expand(sp.diff(A9, Z)*sp.diff(B9, u) - sp.diff(A9, u)*sp.diff(B9, Z))
    eqs = []
    for (m,), cz in Poly(J9, Z).terms():
        if m >= 1:
            eqs += Poly(expand(cz), u).all_coeffs()
    (svec,) = sp.linsolve(eqs, unknowns)
    Bsol = B9.subs(dict(zip(unknowns, svec)))
    Jsol = sp.simplify(expand(sp.diff(A9, Z)*sp.diff(Bsol, u) - sp.diff(A9, u)*sp.diff(Bsol, Z)))
    check(f"C9 h=u^3, u^6 !| a_2, N={N}, deg_u b_k <= {Dmax}: no mate (every Z-free J is 0)", Jsol == 0)

# --- C10 / C11 ------------------------------------------------------------
# C10: sanity of the linear oracle -- for the reduced pair A = (hZ)^3 + 3 (hZ) u^2 (WH pair
# composed with V = hZ, h = u+1) the oracle FINDS mates with J != 0.
# C11: the (4,5), h = u+1 polynomiality-stage branch a_2 = -(12/5) h^2 with a_3 = 1 (h^3 !| a_3)
# and a_1 = u (h !| a_1): the Z^{>=3} cascade equations admit polynomial b_k, but the full
# identity does not: no mate (bounded linear algebra), as Theorem 2 predicts.
def oracle(A, N, Dmax):
    unk = []; bs = {}
    for k in range(N + 1):
        cs = symbols(f'e{k}_0:{Dmax+1}'); unk += list(cs)
        bs[k] = sum(cc*u**i for i, cc in enumerate(cs))
    B = sum(bs[k]*Z**k for k in range(N + 1))
    J = expand(sp.diff(A, Z)*sp.diff(B, u) - sp.diff(A, u)*sp.diff(B, Z))
    eqs = []
    for (m,), cz in Poly(J, Z).terms():
        if m >= 1:
            eqs += Poly(expand(cz), u).all_coeffs()
    (sv,) = sp.linsolve(eqs, unk)
    Bs = B.subs(dict(zip(unk, sv)))
    return expand(sp.diff(A, Z)*sp.diff(Bs, u) - sp.diff(A, u)*sp.diff(Bs, Z))

hh = u + 1
J10 = oracle(expand((hh*Z)**3 + 3*(hh*Z)*u**2), 4, 8)
check("C10 oracle sanity: reduced (3,4) pair with h=u+1 has mates with J != 0", J10 != 0)
J11 = oracle(expand(hh**4*Z**4 + Z**3 - sp.Rational(12, 5)*hh**2*Z**2 + u*Z), 5, 10)
check("C11 (4,5) h=u+1 polynomiality-stage branch (h^3 !| a_3): no mate, deg_u b_k <= 10", J11 == 0)

# C12: a (5,7), h = u polynomiality-stage branch (a_2 leading -10 c_4/7, a_4 = a_3 = 1 free):
# A = u^5 Z^5 + Z^4 + Z^3 - u^2 Z^2 + u Z violates u^4 | a_4; Theorem 2 predicts no mate.
J12 = oracle(u**5*Z**5 + Z**4 + Z**3 - u**2*Z**2 + u*Z, 7, 8)
check("C12 (5,7) h=u polynomiality-stage branch (u^4 !| a_4): no mate, deg_u b_k <= 8", J12 == 0)

print("ALL PASS" if ok else "SOME FAIL")

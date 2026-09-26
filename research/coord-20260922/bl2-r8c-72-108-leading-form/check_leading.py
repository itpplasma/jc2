"""Exact check of the chart -> GGV dictionary at d=18, (deg P, deg Q)=(72,108).
Engine 1: hand dict arithmetic over Fractions. Engine 2: sympy expand (independent).
P=sum_{j<=18} b_j(f) lam^j, Q=sum_{j<=27} b'_j(f) lam^j, lam=f^3 u+f^-2 beta(f),
deg beta=4, deg_f b_j<=a (a=2 for P, a=3 for Q), top coefficients killed so that
deg P=72, deg Q=108 (the cell hypothesis).  Monomials with negative f-power are
dropped for the UPPER envelope (they only lower-bound the polygon).
Usage: python3 check_leading.py SEED"""
import sys, random
from fractions import Fraction as Fr
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
R = lambda: Fr(random.randint(-9, 9) or 1, random.randint(1, 5))
beta = [R() for _ in range(5)]            # beta_0..beta_4, beta_4 != 0
lam = {(3, 1): Fr(1)}
for m in range(5):
    lam[(m - 2, 0)] = lam.get((m - 2, 0), 0) + beta[m]
def mul(A, B):
    C = {}
    for (i, k), a in A.items():
        for (j, l), b in B.items():
            C[(i + j, k + l)] = C.get((i + j, k + l), 0) + a * b
    return {e: c for e, c in C.items() if c != 0}
def build(r, a, lowest=-4):
    pw, S = {(0, 0): Fr(1)}, {}
    for j in range(r + 1):
        for i in range(lowest, a + 1):
            if j == r and i > 0:        # kill weights a+4r .. 4r+1: deg S = 4r
                continue
            c = R()
            for (e, k), v in pw.items():
                S[(e + i, k)] = S.get((e + i, k), 0) + c * v
        pw = mul(pw, lam)
    return {e: c for e, c in S.items() if c != 0 and e[0] >= 0}
def report(name, S):
    deg = max(i + k for i, k in S)
    top = sorted((k, i) for i, k in S if i + k == deg)      # (u-exp, f-exp)
    du = max(k for i, k in S); df = max(i for i, k in S)
    col = sorted(i for i, k in S if k == du)                  # f-exps of A=[u^du]S
    en10 = (du, max(col)); st10 = (du, min(col))
    fcol = sorted(k for i, k in S if i == df)
    print(f"{name}: deg={deg} deg_u={du} deg_f={df} top(u,f)={top} "
          f"en10(x=u,y=f)={en10} v1,-1(en10)={en10[0]-en10[1]} st10={st10} "
          f"swapped en10(x=f,y=u)=({df},{max(fcol)}) v1,-1={df-max(fcol)}")
    return deg, top, en10
P = build(18, 2); Q = build(27, 3)
dP = report("P", P); dQ = report("Q", Q)
assert dP[0] == 72 and dP[1] == [(18, 54)] and dP[2] == (18, 54)
assert dQ[0] == 108 and dQ[1] == [(27, 81)] and dQ[2] == (27, 81)
m, n = 2, 3
A0 = (Fr(dP[2][0], m), Fr(dP[2][1], m))
print("A0=(1/m)en10(P)=", A0, " (1/n)en10(Q)=", (Fr(dQ[2][0], n), Fr(dQ[2][1], n)))
# upper hull of P's support region (x=u, y=f): max f-exponent per u-exponent
env = {k: max(i for i, kk in P if kk == k) for k in range(19)}
print("P max f-exp per u-exp:", [env[k] for k in range(19)])
# GGHV22 rows at 108 (table p.3): corner A0, (m,n); degrees m(a+b), n(a+b); x-degrees
for A, mn in (((9, 27), (2, 3)), ((8, 28), (3, 2))):
    s = A[0] + A[1]
    print("GGHV row", A, mn, "degrees", (mn[0]*s, mn[1]*s),
          "deg-72 member top exps", tuple(2*t for t in A) if 72 in (mn[0]*s, mn[1]*s) else None)
# Engine 2: sympy re-expansion of the top-weight part only (independent code path)
import sympy as sp
f, u = sp.symbols('f u')
L = f**3*u + sum(beta[i]*f**(i-2) for i in range(5))
b18 = sp.Rational(3, 7) + sp.Rational(1, 5)/f + sp.Rational(2, 3)/f**2   # f-degree 0
b17 = sp.Rational(5, 2)*f**2 + f - 1
Ptop = sp.expand(b18*L**18 + b17*L**17)
terms = sp.Poly(sp.expand(Ptop*f**40), f, u).terms()
deg2 = max(a - 40 + b for (a, b), c in terms)
top2 = [(b, a - 40) for (a, b), c in terms if a - 40 + b == deg2]
print("sympy engine: deg(b18 L^18+b17 L^17)=", deg2, "top(u,f)=", top2)
assert deg2 == 72 and top2 == [(18, 54)]
# Controls
J = lambda F, G: sp.expand(sp.diff(F, f)*sp.diff(G, u) - sp.diff(F, u)*sp.diff(G, f))
print("Morrow-shaped leading pair J(f^54u^18,f^81u^27)=", J(f**54*u**18, f**81*u**27))
t = sp.symbols('t'); print("plane Morrow J_(t,u)(t^2+u^3,t^3)=",
      sp.expand(sp.diff(t**2+u**3, t)*sp.diff(t**3, u)-sp.diff(t**2+u**3, u)*sp.diff(t**3, t)))
lm = sp.Rational(7, 3)
print("graded C x C*: J(u^2,u^3+lam f/u)=", sp.simplify(J(u**2, u**3 + lm*f/u)),
      "; en10(P=u^2)=(2,0), v1,-1=2>0 -> not a GGV (m,n)-pair (Def 4.3)")
print("ALL CHECKS PASSED")

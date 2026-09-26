"""Reviewer oracle (independent code path: sympy Poly + DomainMatrix rref over GF(p)).
(1) plane-specificity control on C* x C; (2) mate existence by linear solve;
(3) E1 lambda^2 coefficient; (4) no-go identity; (5) pole-order formula."""
import random, sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import GF
f, u, z, lam, a_ = sp.symbols('f u z lam a')
J = lambda P, Q: sp.expand(sp.diff(P, f)*sp.diff(Q, u) - sp.diff(P, u)*sp.diff(Q, f))
# (1) Laurent control: a=f^2 (even multiplicity) has a mate once C=-1/f is allowed
print("(1) J(f^4u^2-1/f, f^2u) =", sp.simplify(J(f**4*u**2 - 1/f, f**2*u)))
# (2) mate search J(P,Q)=1, deg_u Q<=DU, deg_f Q<=DF, over GF(p)
p, DU, DF = 32003, 3, 22
def mate(P):
    mons = [(i, j) for i in range(DF+1) for j in range(DU+1)]
    cols = [sp.Poly(J(P, f**i*u**j), f, u) for i, j in mons]
    keys = sorted({m for c in cols for m in c.monoms()} | {(0, 0)})
    idx = {m: r for r, m in enumerate(keys)}
    rows = [[0]*(len(mons)+1) for _ in keys]
    for c, pol in enumerate(cols):
        for m, v in zip(pol.monoms(), pol.coeffs()):
            rows[idx[m]][c] = int(v) % p
    rows[idx[(0, 0)]][-1] = 1
    M = DomainMatrix([[GF(p)(x) for x in r] for r in rows], (len(rows), len(mons)+1), GF(p))
    _, piv = M.rref()
    return len(mons) not in piv  # consistent iff augmented column is not a pivot
rnd = random.Random(7)
ri = lambda: rnd.randrange(1, 50)
rq = lambda d: sum(ri()*f**i for i in range(d+1))
cases = [
    ("P=u^2+f [coordinate]", u**2 + f),
    ("P=(u+f^2)^2+f [coordinate]", (u + f**2)**2 + f),
    ("P=u^2+f^3+f [grad!=0, R=f^3+f, 1!=G(R)']", u**2 + f**3 + f),
    ("a=f^3,B=f^2,C=f [e=3 allowed, G fails]", f**6*u**2 + f**2*u + f),
    ("a=f^3,B=f^2,C=3 [lemma shape]", f**6*u**2 + f**2*u + 3),
    ("a=f^2 (deg A=4),B=f,C=rand", f**4*u**2 + f*u + rq(3)),
    ("a=f^3(f-2), B(0)!=0 (deg A=8)", (f**3*(f-2))**2*u**2 + rq(3)*u + rq(4)),
    ("a=(f-1)^4, B=f-1 (deg A=8)", (f-1)**8*u**2 + (f-1)*u + rq(4)),
    ("a=f (deg A=2), B=1", f**2*u**2 + u + rq(2)),
]
for name, P in cases:
    print(f"(2) {name:45s} mate: {mate(sp.expand(P))}")
# (3) E1 chart f=1/z, u=z^3 lam - z^5 beta(1/z): lam^2 coefficient is A(1/z) z^6
A = sum(sp.Symbol(f'A{i}')*f**i for i in range(11)); B = sum(sp.Symbol(f'B{i}')*f**i for i in range(6))
C = sum(sp.Symbol(f'C{i}')*f**i for i in range(6)); beta = sum(sp.Symbol(f'b{i}')*f**i for i in range(5))
sub = {f: 1/z, u: z**3*lam - z**5*beta.subs(f, 1/z)}
Pz = sp.expand((A*u**2 + B*u + C).subs(sub, simultaneous=True))
print("(3) lam^2 coeff == A(1/z) z^6:", sp.expand(Pz.coeff(lam, 2) - A.subs(f, 1/z)*z**6) == 0,
      "| deg_lam Pz =", sp.degree(Pz, lam))
# (4) J(m^a, m^(1-a) Y) = a J(m,Y) at concrete m, Y, a=2,3 and symbolic a
m, Y = u + f**2*u**3, f - u**2
for aa in (2, 3, sp.Rational(5, 2)):
    print("(4) a =", aa, sp.simplify(J(m**aa, m**(1-aa)*Y) - aa*J(m, Y)) == 0)
# (5) ord_0 d/df G(R) = -(N rho+1) for R with pole order rho, G degree N
for N, rho in ((1, 2), (2, 2), (1, 4), (3, 6)):
    R = 1/f**rho + 2/f + 5 + f; G = sum((k+1)*sp.Symbol('X')**k for k in range(N+1))
    D = sp.together(sp.diff(G.subs(sp.Symbol('X'), R), f)); num, den = sp.fraction(D)
    print("(5) N,rho =", N, rho, "pole order", sp.degree(den, f) - min(mm[0] for mm in sp.Poly(num, f).monoms()), "expected", N*rho+1)

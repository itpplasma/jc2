"""Reviewer checks. (1) Theorem T arithmetic at p1=2 by brute force over (d,g,G), independent of the
proof's closed-form inequalities: residual iff exists g|d, r=d/g>=2, G integer, 16<=G, r*G<=2+4d.
(2) C*xC control P=f^6u^3+c/f, Q=s f^2 u on C[f,1/f,u]: Keller, d=3, n=1, a=f^2 nonconstant;
check s.3(b) data at r=0 (mu=1/3, g0=W^3+c, psi=sW, K_d constant, (d+n-1)mu+1=e) and that
P(f,0) is not polynomial, so only the plane section s.3(c) can exclude it."""
from sympy import symbols, expand, diff, Rational, simplify, Poly
from math import isqrt
res = {}
for d in range(2, 41):
    opts = []
    for g in range(1, d + 1):
        if d % g: continue
        r = d // g
        if r < 2: continue
        Gs = [G for G in range(16, 2 + 4 * d + 1) if r * G <= 2 + 4 * d]
        if Gs: opts.append((g, r, Gs[0], Gs[-1]))
    if opts: res[d] = opts
print("residual d<=40 at p1=2:", sorted(res))
print("d=8:", res[8], " degP:", [2 * G for G in range(res[8][0][2], res[8][0][3] + 1)])
print("d=10:", res[10], " d=12:", res[12])
assert all(g >= 4 for d in res for (g, r, a, b) in res[d])
assert all(b <= 4 * g + 1 for d in res for (g, r, a, b) in res[d])
f, u, W, c, s = symbols('f u W c s')
P = f**6 * u**3 + c / f; Q = s * f**2 * u
J = simplify(diff(P, f) * diff(Q, u) - diff(P, u) * diff(Q, f))
g0 = W**3 + c; psi = s * W; d, n, mu, e = 3, 1, Rational(1, 3), 2
K = expand(n * diff(g0, W) * psi - d * g0 * diff(psi, W))
print("control J =", J, "; K_d =", K, "; (d+n-1)mu+1 =", (d + n - 1) * mu + 1, "= e =", e,
      "; P(f,0) =", P.subs(u, 0))

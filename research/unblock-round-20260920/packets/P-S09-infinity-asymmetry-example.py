#!/usr/bin/env python3
"""S09: fully explicit target-geometry example.

h = image of xi -> (xi^2 + xi, xi^3 + 2 xi^2 - xi + 5)  -- Chau shape (r,s)=(2,3),
m' = 1.  We print the implicit equation, the singular locus, the unique point at
infinity with its local place, the intersection divisors cut by the P-line
u = 7/3 and the Q-line v = -5/2, and the two Bezout balances.
"""
import sympy as sp
xi, u, v, w, U, W, t = sp.symbols('xi u v w U W t')

a = xi**2 + xi
b = xi**3 + 2*xi**2 - xi + 5
F = sp.factor(sp.resultant(sp.Poly(a - u, xi), sp.Poly(b - v, xi)))
F = sp.expand(F)
print("implicit equation F(u,v) = 0 :"); print("  ", F)
print("  total degree:", sp.Poly(F, u, v).total_degree(),
      " irreducible:", len(sp.factor_list(F)[1]) == 1)

sing = sp.solve([F, sp.diff(F, u), sp.diff(F, v)], [u, v], dict=True)
print("affine singular points:", sing)
for S in sing:
    pre = sp.solve([sp.Eq(a, S[u]), sp.Eq(b, S[v])], xi)
    print("   parameters over it:", pre, " -> a node (two branches)" if len(pre) == 2
          else " -> one parameter (cusp / higher)")

H = sp.expand(sum(c*u**m[0]*v**m[1]*w**(3-m[0]-m[1])
                  for m, c in zip(sp.Poly(F, u, v).monoms(), sp.Poly(F, u, v).coeffs())))
print("homogenisation H(u,v,w):"); print("  ", H)
print("H(u,v,0) =", sp.factor(H.subs(w, 0)), " -> unique point at infinity [0:1:0]")

G = sp.expand(H.subs(v, 1).subs({u: U, w: W}))
print("chart v=1 (coords U=u/v, W=w/v), G(U,W) =", sp.expand(G))
print("  lowest-degree form of G:",
      sp.Poly(G, U, W).as_expr() and min(sum(m) for m in sp.Poly(G, U, W).monoms()),
      "-> mult_O(h) = that number")
lowdeg = min(sum(m) for m in sp.Poly(G, U, W).monoms())
tc = sum(c*U**m[0]*W**m[1] for m, c in zip(sp.Poly(G, U, W).monoms(),
                                           sp.Poly(G, U, W).coeffs())
         if sum(m) == lowdeg)
print("  tangent cone at O:", sp.factor(tc), " (W=0 is the line at infinity)")

print()
print("P-line u = 7/3 :")
c0 = sp.Rational(7, 3)
r_aff = sp.roots(sp.Poly(a - c0, xi))
print("  affine parameters:", r_aff, " total multiplicity",
      sum(r_aff.values()))
gp = sp.expand(G.subs(U, c0*W))
print("  G(c0*W, W) =", sp.factor(gp), "-> I_O =", sp.Poly(gp, W).monoms()[-1][0])
print("  Bezout: 2 + 1 = 3 = deg h   (s - r = 1 lost at infinity)")
print()
print("Q-line v = -5/2 :")
d0 = sp.Rational(-5, 2)
pol = sp.Poly(b - d0, xi)
print("  affine parameters: deg =", pol.degree(), ", distinct =",
      pol.degree() - sp.Poly(sp.gcd(pol, pol.diff(xi)), xi).degree())
print("  the Q-line u-chart: it misses [0:1:0]; it meets w=0 at [1:0:0],")
print("  and H(1,0,0) =", H.subs({u: 1, v: 0, w: 0}), "!= 0 -> no intersection at infinity")
print("  Bezout: 3 + 0 = 3 = deg h")

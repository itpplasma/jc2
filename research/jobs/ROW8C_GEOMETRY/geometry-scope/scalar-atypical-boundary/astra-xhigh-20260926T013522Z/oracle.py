"""Exact controls for named hypotheses; not a proof of the covering theorem."""
import sympy as sp

s, V, z, u, w, t, x, y, a = sp.symbols("s V z u w t x y a")
lam, rho = sp.symbols("lam rho", nonzero=True)
g = V**2 - lam**2*s*(s+rho)**2
kappa = 4*lam**2*rho**3/27
assert sp.factor(sp.diff(g, s)) == -lam**2*(s+rho)*(3*s+rho)
assert sp.diff(g, V) == 2*V
assert g.subs({s: -rho, V: 0}) == 0
assert sp.simplify(g.subs({s: -rho/3, V: 0})-kappa) == 0
print("PASS identity-source control: critical values 0 and 4*lambda^2*rho^3/27")

E = w-lam**2*u*(u+rho*w)**2-t*w**3
assert sp.diff(E, w).subs({u: 0, w: 0}) == 1
assert sp.diff(E, t) == -w**3
assert sp.expand((E.subs(w, u**3*a)/u**3)).subs(u, 0) == a-lam**2
print("PASS infinity chart: E_w=1, w/u^3 tends lambda^2; volume is -du dt/E_w")

g1 = g.subs({lam: 1, rho: 1})
h = sp.expand(g1.subs({s: z**2, V: z**3+2*z}))
assert h == 2*z**4+3*z**2
assert sp.factor(sp.diff(h, z)) == 2*z*(4*z**2+3)
assert h.subs(z**2, -sp.Rational(3, 4)) == -sp.Rational(9, 8)
assert sp.rem(h*(h-sp.Rational(4, 27)), sp.diff(h, z), z) != 0
print("PASS polynomial-curve negative control: extra critical value -9/8 retained")

mut = sp.expand(g1.subs({s: z**-2, V: z**-3+z**-1+a*z**3}))
assert mut == a**2*z**6+2*a*z**2+2*a
assert sp.limit(mut, z, 0) == 2*a
print("PASS rational-only mutation: finite target-infinity limit 2*a")

H = sp.expand(g1.subs({s: x, V: y**2+1}))
for xx, value in [(-1, sp.Integer(1)), (-sp.Rational(1, 3), sp.Rational(31, 27))]:
    assert sp.diff(H, x).subs({x: xx, y: 0}) == 0
    assert sp.diff(H, y).subs({x: xx, y: 0}) == 0
    assert H.subs({x: xx, y: 0}) == value
print("PASS non-Keller mutation: J=2*y permits extra affine critical values 1, 31/27")
print("All controls exact over Q(lambda,rho,a); no finite search or source realization.")

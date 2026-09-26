"""Bounded exact oracles; no search and no hypothetical Keller realization."""
import sympy as S

x, y, t, w, s, v, z = S.symbols('x y t w s v z')
lam, rho = S.symbols('lam rho', nonzero=True)
g = v**2 - lam**2*s*(s+rho)**2
assert S.factor(S.diff(g, s)) == -lam**2*(rho+s)*(rho+3*s)
assert S.diff(g, v) == 2*v
hes = S.hessian(g, (s, v)).det()
assert S.simplify(hes.subs(s, -rho)) == 4*lam**2*rho
assert S.simplify(hes.subs(s, -rho/3)) == -4*lam**2*rho
assert S.simplify(g.subs({s: -rho/3, v: 0})) == 4*lam**2*rho**3/27

# Nonlinear polynomial automorphism: direct chain rule and critical gcd oracle.
P = x+y**2
Q = y+P**3
J = lambda a,b,a0=x,b0=y: S.diff(a,a0)*S.diff(b,b0)-S.diff(a,b0)*S.diff(b,a0)
assert S.expand(J(P,Q)) == 1
H = Q**2-P*(P+1)**2
Hx, Hy = S.diff(H,x), S.diff(H,y)
assert S.expand(S.diff(Q,y)*Hx-S.diff(Q,x)*Hy+(P+1)*(3*P+1)) == 0
assert S.expand(-S.diff(P,y)*Hx+S.diff(P,x)*Hy-2*Q) == 0
assert S.gcd(S.Poly(Hx,x,y), S.Poly(Hy,x,y)).total_degree() == 0

# Genuine composition mutation creates a critical divisor on the plane.
K = (x+y**2)**2
assert S.rem(S.diff(K,x), x+y**2, x) == 0
assert S.rem(S.diff(K,y), x+y**2, x) == 0

# Local opposite-branch oracle: finite degree three, retained branch index three.
u, vv = t**3, w
assert J(u,vv,t,w) == 3*t**2
gb = S.groebner([u,vv],t,w)
assert gb.is_zero_dimensional
assert [p.as_expr() for p in gb.polys] == [t**3,w]
assert S.Poly(u.subs(w,0),t).degree() == 3

# Removing the Jacobian unit invalidates the local conclusion.
u_bad = t**3*w
assert J(u_bad,w,t,w) == 3*t**2*w
assert not S.groebner([u_bad,w],t,w).is_zero_dimensional

# Hostile target controls: no finite crossing and nontransverse finite crossing.
g1 = v**2-s*(s+1)**2
assert S.expand(g1.subs({s:z**2-S.Rational(4,3),v:z**3-z})) == S.Rational(4,27)
assert S.expand(g1.subs({s:z**2,v:z**3-z})) == -4*z**4
assert S.expand(g1.subs({s:z**2-1,v:z**3-z/2})) == z**2/4

# Primitive with a disconnected special fiber: excludes that overclaim.
f = x+x**2*y
assert S.groebner([S.diff(f,x),S.diff(f,y)],x,y).contains(S.Integer(1))
assert S.expand(x*(1+x*y)-f) == 0
assert S.groebner([x,1+x*y],x,y).contains(S.Integer(1))
print('PASS: critical identities, nonlinear Keller control, composition mutation,')
print('local degree/ramification and failed-unit mutation, three target controls,')
print('and a primitive polynomial with disconnected special fiber.')

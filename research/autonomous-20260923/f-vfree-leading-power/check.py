"""Independent actual-chart checks for the leading-power proof.

The oracle is the ordinary plane Jacobian in the open immersion
v=x^2 u, w=x^2 u^2-u. The theorem itself is the valuation proof.
"""

import sympy as sp

x, w, u = sp.symbols("x w u")
K = 1 + 4*x*x*w
wc = x*x*u*u-u
zc = 2*x*x*u-1


def chart_jacobian(F, D):
    D = sp.sympify(D)
    P = sp.expand(F.subs(w, wc))
    Q = sp.expand(zc*D.subs(w, wc))
    return sp.expand(sp.diff(P, x)*sp.diff(Q, u)
                     - sp.diff(P, u)*sp.diff(Q, x))


def ambient_expression(F, D):
    J = sp.diff(F, x)*sp.diff(D, w)-sp.diff(F, w)*sp.diff(D, x)
    return sp.expand(K*J+(2*x*x*sp.diff(F, x)
                          -4*x*w*sp.diff(F, w))*D)


# The two routes use different coordinates and different derivatives.
F = x**3+K*(w**3+x+x**5*w**2)
D = 1+w+x*w**2
assert chart_jacobian(F, D) == sp.expand(ambient_expression(F, D).subs(w, wc))
assert sp.Poly(F, w).degree() == 4
assert sp.Poly(F, w).LC() == 4*x*x
assert sp.expand(F.subs(w, -sp.Rational(1, 4)/x**2)-x**3) == 0
assert sp.expand(F.subs(x, 0)-w**3) == 0
assert sp.expand(sp.diff(F, x).subs(x, 0)-1) == 0

F2 = x**5*w+K*(w**2+x)
assert sp.Poly(F2, w).degree() == 3
assert sp.Poly(F2, w).LC() == 4*x*x
assert sp.Poly(F2, x).degree() == 5
assert sp.expand(F2.subs(w, -sp.Rational(1, 4)/x**2)
                 +x**3/sp.Integer(4)) == 0
assert sp.expand(F2.subs(x, 0)-w**2) == 0
assert sp.expand(sp.diff(F2, x).subs(x, 0)-1) == 0

# A positive leading-cancellation fixture and a deliberate mutation.
p = x+1
F0 = x*x*p*p*w
B0 = chart_jacobian(F0, p)
assert sp.expand(B0+x*x*p*p) == 0
B1 = chart_jacobian(F0, p+1)
assert sp.diff(B1, u) != 0
assert chart_jacobian(x*x*w, 1) == 0
assert chart_jacobian(x**3*w, 1) != 0

print(f"PASS: independent chart Jacobian and controls (SymPy {sp.__version__})")

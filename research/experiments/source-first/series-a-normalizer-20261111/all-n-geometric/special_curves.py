# Symbolic checks around the special fibre r = 0 of the surface Y (plane chart (x,y), chart (t,X) at E = {t=0}).
#  (1) r = L * e'^2, v = x/e', r v^2 = x^2 L with L = (x^2 y - 1)^2 - y, e' = x^4 y - x^2 - 1.
#  (2) In the chart (t, eta), eta = X - t:  v = 1/eta, r = ((t+eta) eta - 1) eta^2;  E' = {eta = 0}, E = {t = 0}.
#  (3) For a symmetric pair Pm = a v (r v^2 + U), Q = b r v^2 + C0 (U(0) = 1, C0' = -b V):
#      Pm|E' = a t, Q|E' = C0(0) - b  (E' maps isomorphically onto a line), and to first order at the point t = eta = 0
#      Jacobian_(t,eta)(Pm,Q) = a b ( t + (2 V(0) + U'(0) + 1) eta ),   Q - C0(0) + b = b eta ( t + (V(0)+1) eta ),
#      Pm = a ( t - (U'(0) - 1) eta ).
#      With V(0) = 1, U'(0) = -3 the critical curve is tangent to {t = 0}.
import sympy as sp
x, y, t, eta, a, b = sp.symbols('x y t eta a b')
X = x**3*y - x; z = x**2*y; s = X**2 - z
r_xy = sp.cancel(s*(s+1)**2/X**2); v_xy = sp.cancel(X/(s+1))
L = (x**2*y - 1)**2 - y; e1 = x**4*y - x**2 - 1
print('(1) r = L e\'^2:', sp.expand(r_xy - L*e1**2) == 0, '; v = x/e\':', sp.cancel(v_xy - x/e1) == 0,
      '; r v^2 = x^2 L:', sp.cancel(r_xy*v_xy**2 - x**2*L) == 0)
sub = {x: 1/t, y: t**2 + (t+eta)*t**3}
print('(2) v = 1/eta:', sp.cancel(v_xy.subs(sub) - 1/eta) == 0, '; r:', sp.expand(sp.cancel(r_xy.subs(sub)) - ((t+eta)*eta - 1)*eta**2) == 0)
u1, u2, v0, v1, c00 = sp.symbols('u1 u2 v0 v1 c00')
r = ((t+eta)*eta - 1)*eta**2
U = 1 + u1*r + u2*r**2; C0 = c00 - b*(v0*r + v1*r**2/2)
Pm = sp.expand(sp.cancel(a*(1/eta)*(r/eta**2 + U))); Q = sp.expand(b*r/eta**2 + C0)
print('(3) Pm, Q polynomial near E\':', Pm.is_polynomial(t, eta), Q.is_polynomial(t, eta),
      '; Pm|E\' =', Pm.subs(eta, 0), '; Q|E\' =', Q.subs(eta, 0))
Jac = sp.expand(sp.diff(Pm, t)*sp.diff(Q, eta) - sp.diff(Pm, eta)*sp.diff(Q, t))
lin = lambda f: sum(sp.Poly(f, t, eta).coeff_monomial(mon)*mon for mon in (t, eta))
print('    Jacobian, linear part:', sp.factor(lin(Jac)))
print('    Q - C0(0) + b, lowest part:', sp.factor(sum(sp.Poly(Q - c00 + b, t, eta).coeff_monomial(mon)*mon for mon in (t*eta, eta**2, t**2))))
print('    Pm, linear part:', sp.factor(lin(Pm)))

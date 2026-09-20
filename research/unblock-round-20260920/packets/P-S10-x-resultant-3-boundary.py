"""S10 run 3: BOUNDARY control.  Q = x^2y^3 + 2xy^2 + y is designed so that the
two missing sheets over h={U=0} sit on ONE divisor with e=2 and pole order
p=2 (gcd(p,e)=2), hence share their leading coefficient.  The 'clean'
prediction 2*sum min(u) must then UNDER-estimate ord_h(disc_x R); the exact
formula  ord_h(disc) = 2*sum_{a<b} (u_a + u_b - delta_ab),  delta_ab=-v(a-b),
must still hold."""
import sympy as sp, importlib.util
from itertools import combinations
spec = importlib.util.spec_from_file_location("lib", "P-S10-x-resultant-lib.py")
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
x, y, U, V = lib.x, lib.y, lib.U, lib.V
t = sp.Symbol('t'); SIG = (1, 2, 3, 7)

def ordt(e):
    e = sp.expand(e)
    if e == 0: return sp.oo
    p = sp.Poly(e, t)
    return min(m[0] for m, c in zip(p.monoms(), p.coeffs()) if c != 0)

P = x
Q = x**2*y**3 + 2*x*y**2 + y
print('P =', P, '   Q =', Q, '   J =', lib.jac(P, Q))
Ps, Qs = lib.coords_change(P, Q, SIG)
d = lib.resultant_data(Ps, Qs)
N, R, R0, D = d['N'], d['R'], d['R0'], d['D']
print('N = deg_x R =', N)
print('R_0 =', sp.factor(R0))
print('disc_x R =', sp.factor(D))
print('ord_{U=0} R_0  =', ordt(sp.expand(R0.subs({U: t}))))
print('ord_{U=0} disc =', ordt(sp.expand(D.subs({U: t}))))

# Puiseux data of the missing branches, by hand from z^3+2z^2+z = U V, z = x_old*y_old
z, s = sp.symbols('z s')
ser = sp.series(sp.solve(sp.Eq(z*(z+1)**2, t*V), z)[0], t, 0, 2) if False else None
print()
print('missing branches: z(z+1)^2 = U*V with z = x_old*y_old;  z -> -1 is a')
print('double root, so z+1 = +-sqrt(-U V)+..., i.e. ONE divisor with e=2, f=1.')
print('x_new = 7 x_old - 2 y_old = 7U - 2 z/U = -2/U -+ 2 sqrt(-V) U^{-1/2}+...')
print('=> with v_E(U)=2:  v_E(x_new) = -2, p=2, e=2, gcd(p,e)=2, u = p/e = 1.')
print('   the two roots share the leading term -2/U, so delta = 1/2 < max(u)=1.')
us = [sp.Integer(0), sp.Integer(1), sp.Integer(1)]
clean = 2*sum(min(a, b) for a, b in combinations(us, 2))
deltas = {(0, 1): sp.Integer(1), (0, 2): sp.Integer(1), (1, 2): sp.Rational(1, 2)}
exact = 2*sum(us[i] + us[j] - deltas[(i, j)] for i, j in combinations(range(3), 2))
print()
print('clean prediction 2*sum min(u) =', clean)
print('exact formula 2*sum (u_a+u_b-delta_ab) =', exact)
print('actual ord_{U=0} disc =', ordt(sp.expand(D.subs({U: t}))))

# independent confirmation of the Newton polygon of R over C(V)((U))
Rp = sp.Poly(sp.expand(R.subs({U: t})), x)
print()
print('Newton data (i, ord_t coeff of x^i):',
      [(i, ordt(Rp.nth(i))) for i in range(N+1)])

#!/usr/bin/env python3
"""Exact controls; the uniform theorem is the proof in result.md.

Independent oracle: the discriminant of the complete normalized cusp
projection locates every finite branch value and its multiplicity.
No finite loop establishes the theorem for unrestricted integers.
"""
import json
import sympy as sp

x, y, t, z, v = sp.symbols('x y t z v')
cases = [(2, 2, 3), (3, 2, 3), (4, 3, 5), (5, 4, 7)]
checks = 0


def require(condition):
    global checks
    if not condition:
        raise AssertionError('exact control failed')
    checks += 1


records = []
for n, r, s in cases:
    P = 1 + x**(-n)
    Q = -x**(n+1)*y/n
    J = sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x)
    require(sp.cancel(J) == 1)
    Ex = sp.cancel(r*P*sp.diff(Q, y)-s*Q*sp.diff(P, y))
    Ey = sp.cancel(s*Q*sp.diff(P, x)-r*P*sp.diff(Q, x))
    require(sp.Poly(Ex, x, y).is_multivariate)
    require(sp.Poly(Ey, x, y).is_multivariate)
    require(sp.cancel(Ex*sp.diff(P, x)+Ey*sp.diff(P, y)-r*P) == 0)
    require(sp.cancel(Ex*sp.diff(Q, x)+Ey*sp.diff(Q, y)-s*Q) == 0)
    require(sp.expand(sp.diff(Ex, x)+sp.diff(Ey, y)) == r+s)
    H = sp.integrate(-Ey, x)
    require(sp.expand(sp.diff(H, y)+(r+s)*x-Ex) == 0)
    product = sp.Poly(sp.cancel(P*Q), x, y)
    require(sp.gcd(product, product.diff(x), product.diff(y)).total_degree() == 0)
    # Finite target-center fiber, derived directly from P=Q=0.
    require(sp.rem(sp.together(P).as_numer_denom()[0], x**n+1, x) == 0)
    require(sp.rem(sp.diff(Ex, x)-r, x**n+1, x) == 0)
    require(sp.rem(sp.diff(Ey, y)-s, x**n+1, x) == 0)
    # The omitted origin violates the actual whole-plane node condition.
    require(Ex.subs({x: 0, y: 0}) == 0)
    require(Ey.subs({x: 0, y: 0}) == 0)
    require(sp.diff(Ex, x).subs(x, 0) == -sp.Rational(r, n))
    # Normalize independently using the plane curve and compute its
    # discriminant rather than inserting the asserted ramification index.
    F = t**n-z**r+1
    disc = sp.factor(sp.discriminant(F, t))
    monic_disc = sp.Poly(disc, z).monic().as_expr()
    require(sp.expand(monic_disc-(z**r-1)**(n-1)) == 0)
    require(sp.gcd(sp.Poly(z**r-1, z), sp.Poly(r*z**(r-1), z)).degree() == 0)
    y_norm = -n*z**s*t**(n+1)
    cusp = sp.cancel((Q**r-P**s).subs({x: 1/t, y: y_norm}, simultaneous=True))
    require(sp.rem(cusp, F, t) == 0)
    # Boundary field is obtained by coordinate differentiation, not by
    # assuming that the normalized foliation and time field coincide.
    Et = sp.cancel((-Ex/x**2).subs(x, 1/t))
    Ev = sp.cancel((Ex*sp.diff(x**(n+1)*y, x)
                    +Ey*sp.diff(x**(n+1)*y, y))/ (x**(n+1)*y))
    require(sp.expand(Et*t**(n-1)).subs(t, 0) == sp.Rational(r, n))
    require(Ev == s)
    records.append({'n': n, 'r': r, 's': s,
                    'finite_branch_values': r,
                    'discriminant_degree': sp.degree(disc, z),
                    'finite_missing_ramification': r*(n-1)})

# Positive-node control: actual iterates and independent closed flow.
Gx = x*(1+x*y)
Gy = y*(1-x*y)
require(sp.diff(Gx, x)+sp.diff(Gy, y) == 2)
iterate = x
for j in range(1, 7):
    iterate = sp.expand(Gx*sp.diff(iterate, x)+Gy*sp.diff(iterate, y))
    require(sp.Poly(iterate, x, y).total_degree() == 2*j+1)
time, x0, y0 = sp.symbols('time x0 y0')
u0 = x0*y0
flow_x = x0*sp.exp(time+u0*(sp.exp(2*time)-1)/2)
flow_y = y0*sp.exp(time-u0*(sp.exp(2*time)-1)/2)
require(sp.simplify(sp.diff(flow_x, time)-flow_x*(1+flow_x*flow_y)) == 0)
require(sp.simplify(sp.diff(flow_y, time)-flow_y*(1-flow_x*flow_y)) == 0)

print(json.dumps({'status': 'PASS', 'checks': checks, 'controls': records,
                  'scope': 'Exact bounded controls; no universal Keller conclusion.'},
                 indent=2, default=int))

#!/usr/bin/env python3
"""Exact bounded oracles. The universal proof is in result.md, not this script."""
import json
import sympy as S

x, t, s, u, chi = S.symbols('x t s u chi')
C, H, K, root = S.symbols('C H K root', nonzero=True)
b0, b1, b2, b3 = S.symbols('b0 b1 b2 b3')


def zero(expr):
    assert S.cancel(expr) == 0, S.factor(expr)


def jac(f, g, variables=(x, t)):
    v, w = variables
    return S.diff(f, v)*S.diff(g, w)-S.diff(f, w)*S.diff(g, v)


def act(F, G, f):
    return F*S.diff(f, x)+G*S.diff(f, t)


a = C*x**4
b = b0+b1*x+b2*x**2+b3*x**3
F = a*t+b
G = -S.diff(a, x)*t**2/2+(H-S.diff(b, x))*t-b3
N_direct = S.cancel(a**2*G.subs(t, -b/a))
N_formula = -a**2*b3+a*b*S.diff(b, x)-H*a*b-S.diff(a, x)*b**2/2
zero(N_direct-N_formula)
q = S.cancel(N_direct/(C*x**3))
q_expected = (b3**2*x**6+(-C*b3+b2*b3)*x**5-H*b3*x**4
              -(H*b2+b0*b3+b1*b2)*x**3
              -(H*b1+2*b0*b2+b1**2)*x**2
              -(H+3*b1)*b0*x-2*b0**2)
zero(q-q_expected)
# Raw determinant along F=0: the correction vanishes exactly when q=0.
raw_det = jac(F, G).subs(t, -b/a)
zero(raw_det+S.diff(q, x)/x-5*q/x**2)
zero(S.diff(F, x)+S.diff(G, t)-H)

# Independent chart chain rule, before any translation of the marked chart.
e0, e1, e2, b4, b5 = S.symbols('e0 e1 e2 b4 b5')
a_s = C*(s-root)**4
b_s = b0+b1*(s-root)+b2*(s-root)**2+b3*(s-root)**3
F_s = a_s*t+b_s
G_s = -S.diff(a_s, s)*t**2/2+(H-S.diff(b_s, s))*t+e0+e1*s+e2*s**2
chart = s**3*t+s
transport = S.expand((F_s*S.diff(chart, s)+G_s*S.diff(chart, t))
                     .subs(t, (chi-s)/s**3))
constant = S.expand(transport).coeff(chi, 0)
zero(constant-(2*a_s/s**2-S.diff(a_s, s)/(2*s)-2*b_s
               +s*S.diff(b_s, s)-H*s+s**3*(e0+e1*s+e2*s**2)))
assert [constant.coeff(s, i) for i in (3, 4, 5)] == [b3+e0, e1, e2]
# A high b coefficient yields an uncancellable chart pole.
chart_F = S.expand(u**3*(a_s*t+b_s+b4*s**4+b5*s**5)
                   .subs({s: 1/u, t: u**3*chi-u**2}, simultaneous=True))
assert chart_F.coeff(u, -2) == b5
assert chart_F.coeff(u, -1) == b4
# With the necessary restrictions, every component has the claimed pole cap.
chart_E = S.expand(transport.subs({e0: -b3, e1: 0, e2: 0})
                   .subs(s, 1/u))
assert S.denom(S.cancel(u*chart_E)) == 1

# Exact low-degree exceptional cases: compute determinants from q at roots.
for beta, expected in [(0, -H**2/2), (-H, -2*H**2)]:
    q_line = S.expand(q.subs({b3: 0, b2: 0, b1: beta}))
    rho = -q_line.subs(x, 0)/S.diff(q_line, x)
    determinant = S.cancel(raw_det.subs({b3: 0, b2: 0, b1: beta})
                           .subs(x, rho))
    zero(determinant-expected)
q_quad = S.expand(q.subs({b3: 0, b2: 0, b1: -H/3}))
zero(S.diff(q_quad, x)+K*x-(4*H**2/9+K)*x)

# Rational diagonalization, reconstructed by raw differentiation.
beta, gamma = S.symbols('beta gamma', positive=True)
L = 3*beta+gamma
z = x**3*t
w = L+C*z
FN = beta*x+C*x**4*t
GN = gamma*t-2*C*x**3*t**2
U, V = x/w, t*w**2
zero(act(FN, GN, U)-beta*U)
zero(act(FN, GN, V)-gamma*V)
zero(jac(U, V)-L)
zero(L*U/(1-C*U**3*V)-x)
zero(V*(1-C*U**3*V)**2/L**2-t)
assert S.cancel(act(FN, GN, x/w**2)-beta*x/w**2) != 0
assert S.gcd(x, w) == 1

# Actual polynomial source controls, independent of the normal form.
h, k = 2, 3
P, Q = x+t**2, t
j = jac(P, Q)
assert j == 1
FE = h*P*S.diff(Q, t)-k*Q*S.diff(P, t)
GE = k*Q*S.diff(P, x)-h*P*S.diff(Q, x)
zero(act(FE, GE, P)-h*P)
zero(act(FE, GE, Q)-k*Q)
assert jac(FE, GE).subs({x: 0, t: 0}) == h*k
zero(S.diff(FE, x)+S.diff(GE, t)-(h+k))
Pbad, Qbad = x, t+t**2
jbad = jac(Pbad, Qbad)
Fbad = h*Pbad*S.diff(Qbad, t)-k*Qbad*S.diff(Pbad, t)
Gbad = k*Qbad*S.diff(Pbad, x)-h*Pbad*S.diff(Qbad, x)
assert S.diff(Fbad, x)+S.diff(Gbad, t) == (h+k)*jbad
assert S.expand(act(Fbad, Gbad, Pbad)-h*Pbad) != 0
assert jac((x**2*t)**h, (x**2*t)**k) == 0

# Independent finite polynomial spectrum oracle: no rational-coordinate ansatz.
# Solve E(f)=lambda*f on ALL monomials of total degree <=9 over Q.
mons = [x**i*t**j for n in range(10) for i in range(n+1)
        for j in [n-i]]
spectrum_results = []
for be, ga in [(2, 3), (3, 2)]:
    ff, gg = be*x+x**4*t, ga*t-2*x**3*t**2
    for weight, expected_dim in [(be, 0), (ga, 1)]:
        columns = [S.Poly(S.expand(act(ff, gg, m)-weight*m), x, t)
                   for m in mons]
        rows = sorted(set().union(*(set(p.monoms()) for p in columns)))
        matrix = S.Matrix([[p.coeff_monomial(row) for p in columns]
                           for row in rows])
        basis = matrix.nullspace()
        assert len(basis) == expected_dim
        if expected_dim:
            witness = S.expand(sum(v*m for v, m in zip(basis[0], mons)))
            known = t*(3*be+ga+x**3*t)**2
            assert S.cancel(witness/known).is_Rational
        spectrum_results.append({'weights': [be, ga], 'lambda': weight,
                                 'degree_cap': 9, 'dimension': len(basis)})
print(json.dumps({'status': 'PASS', 'field': 'Q / symbolic characteristic zero',
                  'oracles': ['chart transport', 'raw equilibrium determinant',
                              'exceptional degrees', 'rational coordinates',
                              'Keller / nonconstant-J / zero-J / mutation controls'],
                  'finite_spectrum': spectrum_results,
                  'limit': 'Finite spectrum checks do not prove the universal theorem.'},
                 indent=2))

"""Symbolic checks (sympy) of the identities of attempt.md, section 2.

Family (III_kappa): K^2 - K - r = kappa U (rU - r)',  U(0) = K(0) = 1; kappa = 2/3 is (III).
Q := k1^2 - 2 kappa u1^2,  g1 := u1 - k1.
(E1) the coefficients of r, r^2 give k1 = 1 + 2 kappa u1,
     2 kappa g1^2 - 1 = (2 kappa - 1) Q   and   Q = 3 kappa u2 - k2.
(E2) the coefficient of r^3 gives
     Q = kappa (3 - 5 u1/(2 k1)) u2 + (k3 - 4 kappa u3)/(2 k1).
(E3) degree 1: g1 = +-1/sqrt(2 kappa), Q = 0, zero of U at r1 = -1/u1.
(E4) for exact degree d: (k_d/u_d)^2 = kappa (d+1) and
     (k_{d-1}/u_{d-1})^2 = kappa d (1 + 1/(4 d (d+1)))  (d = 2..9 here; general d by hand).
"""
import sympy as sp

kap, r = sp.symbols('kappa r')


def coeff_eqs(U, K, order):
    expr = sp.expand(K**2 - K - r - kap * U * sp.diff(r * U - r, r))
    return [sp.expand(expr).coeff(r, m) for m in range(1, order + 1)]


# (E1), (E2): generic Taylor coefficients
u = sp.symbols('u1:5'); k = sp.symbols('k1:5')
U = 1 + sum(u[i] * r**(i + 1) for i in range(4))
K = 1 + sum(k[i] * r**(i + 1) for i in range(4))
e1, e2, e3 = coeff_eqs(U, K, 3)
sol_k1 = sp.solve(e1, k[0])[0]
print('(E1) k1 =', sol_k1)
g1 = u[0] - sol_k1
Q = sol_k1**2 - 2 * kap * u[0]**2
print('(E1) 2 kappa g1^2 - 1 - (2 kappa - 1) Q =', sp.simplify(2 * kap * g1**2 - 1 - (2 * kap - 1) * Q))
k2 = sp.solve(e2.subs(k[0], sol_k1), k[1])[0]
print('(E1) Q - (3 kappa u2 - k2) =', sp.simplify(Q - (3 * kap * u[1] - k2)))
# (E2): use e3 to express k2 through k3, u3 instead
k2_from_e3 = sp.solve(e3, k[1])[0]
rhs = kap * (3 - sp.Rational(5, 2) * u[0] / k[0]) * u[1] + (k[2] - 4 * kap * u[2]) / (2 * k[0])
print('(E2) [3 kappa u2 - k2(from r^3)] - rhs =', sp.simplify(3 * kap * u[1] - k2_from_e3 - rhs))

# (E3): degree 1
a, b = sp.symbols('a b')
eqs = coeff_eqs(1 + a * r, 1 + b * r, 2)
for s in sp.solve(eqs, [a, b], dict=True):
    gg = sp.simplify(s[a] - s[b]); QQ1 = sp.simplify(s[b]**2 - 2 * kap * s[a]**2)
    print('(E3) a =', sp.simplify(s[a]), ' g1 =', gg, ' g1^2*2kappa =', sp.simplify(2 * kap * gg**2), ' Q =', QQ1)

# (E4): top coefficients, symbolic coefficients, d = 2..9
for d in range(2, 10):
    uu = sp.symbols('U1:%d' % (d + 1)); kk = sp.symbols('K1:%d' % (d + 1))
    U = 1 + sum(uu[i] * r**(i + 1) for i in range(d))
    K = 1 + sum(kk[i] * r**(i + 1) for i in range(d))
    expr = sp.expand(K**2 - K - r - kap * U * sp.diff(r * U - r, r))
    top = expr.coeff(r, 2 * d); nxt = expr.coeff(r, 2 * d - 1)
    # top: k_d^2 = kappa (d+1) u_d^2 ;  next: solve for k_{d-1}
    t1 = sp.simplify(top - (kk[-1]**2 - kap * (d + 1) * uu[-1]**2))
    kd1 = sp.solve(nxt, kk[-2])[0]
    # impose the top relation k_d = sqrt(kappa (d+1)) u_d (either sign gives the same square)
    kd1 = kd1.subs(kk[-1], sp.sqrt(kap * (d + 1)) * uu[-1])
    delta = sp.simplify((kd1 / uu[-2])**2 / (kap * d) - 1)
    print('(E4) d=%d: top residual %s;  (k_{d-1}/u_{d-1})^2 / (kappa d) - 1 = %s, expected %s: %s' % (
        d, t1, delta, sp.Rational(1, 4 * d * (d + 1)), 'ok' if delta == sp.Rational(1, 4 * d * (d + 1)) else 'FAIL'))

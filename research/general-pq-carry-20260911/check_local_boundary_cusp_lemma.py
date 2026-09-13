#!/usr/bin/env python3
"""Exact algebra replay for candidate.md; finite replay is not a proof.
Predictions are recorded in candidate.md before this script is executed.
No repository files are read or written by this script.
"""
import sys
import sympy as sp

r, w = sp.symbols('r w')
failed = []
count = 0


def check(name, condition):
    global count
    count += 1
    ok = bool(condition)
    print(('PASS' if ok else 'FAIL') + ': ' + name)
    if not ok:
        failed.append(name)


def equal(name, lhs, rhs):
    residual = sp.simplify(sp.expand(lhs - rhs))
    check(name, residual == 0)
    if residual != 0:
        print('  residual =', residual)


def jac(F, G):
    return sp.expand(sp.diff(F, r)*sp.diff(G, w)
                     - sp.diff(F, w)*sp.diff(G, r))


def order(poly, at=0):
    t = sp.Symbol('t')
    shifted = sp.Poly(sp.expand(poly.subs(r, t + at)), t)
    if shifted.is_zero:
        return sp.oo
    return min(monomial[0] for monomial, coefficient in shifted.terms()
               if coefficient != 0)


# Independent full determinant expansion versus the four written formulas.
fs = [sp.Function('F' + str(i))(r) for i in range(5)]
gs = [sp.Function('G' + str(i))(r) for i in range(5)]
f, A, C, E, I = fs
g, B, D, H, K = gs
prime = lambda z: sp.diff(z, r)
rows = [
    prime(f)*B - A*prime(g),
    2*prime(f)*D + prime(A)*B - A*prime(B) - 2*C*prime(g),
    3*prime(f)*H + 2*prime(A)*D + prime(C)*B
      - A*prime(D) - 2*C*prime(B) - 3*E*prime(g),
    4*prime(f)*K + 3*prime(A)*H + 2*prime(C)*D + prime(E)*B
      - A*prime(H) - 2*C*prime(D) - 3*E*prime(B) - 4*I*prime(g),
]
J = jac(sum(fs[i]*w**i for i in range(5)),
        sum(gs[i]*w**i for i in range(5)))
for m, predicted in enumerate(rows):
    equal('symbolic coefficient row m=' + str(m), J.coeff(w, m), predicted)
    general = sum(j*prime(fs[i])*gs[j] - i*fs[i]*prime(gs[j])
                  for i in range(5) for j in range(5) if i+j == m+1)
    equal('general coefficient formula m=' + str(m), J.coeff(w, m), general)

# Symbolic family with a general centered quartic common derivative divisor.
b0, b1, b2 = sp.symbols('b0 b1 b2')
lam = sp.Symbol('lambda', nonzero=True)
d = r**4 + b2*r**2 + b1*r + b0
p, q = 5, 6
f = p*sp.integrate(d, r)
g = q*sp.integrate(r*d, r)
F = f + lam*w
G = g + lam*sp.Rational(q, p)*r*w
kappa = lam**2*sp.Rational(q, p)
equal('symbolic quartic d: complete determinant', jac(F, G), -kappa*w)
check('symbolic family: F monic depressed',
      sp.Poly(F, r).LC() == 1 and sp.expand(F).coeff(r, p-1) == 0)
check('symbolic family: G monic and positive row bounds',
      sp.Poly(G, r).LC() == 1
      and sp.degree(F.coeff(w, 1), r) <= p-2
      and sp.degree(G.coeff(w, 1), r) <= q-2)

# Repeated root plus two equal-order cusps: all are retained, no saturation.
d = r**2*(r**2-1)
f, g = p*sp.integrate(d, r), q*sp.integrate(r*d, r)
F, G = f+w, g+sp.Rational(q, p)*r*w
kappa = sp.Rational(q, p)
equal('mixed cusp family: complete determinant', jac(F, G), -kappa*w)
equal('mixed cusp family: full gcd including multiplicities',
      sp.Poly(sp.gcd(prime(f), prime(g)), r).monic().as_expr(), d)
for a, h in [(0, 2), (1, 1), (-1, 1)]:
    X = f - f.subs(r, a)
    Y = g - g.subs(r, a) - sp.Rational(q, p)*a*X
    fibre = (G - g.subs(r, a)).subs(w, -X)
    check('boundary orders at a=' + str(a),
          order(X, a) == h+1 and order(Y, a) == h+2)
    check('local quotient degree at a=' + str(a), order(fibre, a) == h+2)
    if a != 0:
        check('equal derivative-order stratum at a=' + str(a),
              order(prime(f), a) == h and order(prime(g), a) == h
              and F.coeff(w, 1).subs(r, a) != 0
              and G.coeff(w, 1).subs(r, a) != 0)

# Arbitrary-order prediction on several exact germs; not a universal proof.
for h in [1, 2, 3, 5, 8]:
    m = h+1
    F = r**m+w
    G = r**(m+1)+sp.Rational(m+1, m)*r*w
    kappa = sp.Rational(m+1, m)
    equal('one cusp h=' + str(h) + ': full determinant', jac(F, G), -kappa*w)
    check('one cusp h=' + str(h) + ': local degree',
          order(G.subs(w, -r**m)) == h+2)
    check('one cusp h=' + str(h) + ': first-row orders (0,1)',
          order(F.coeff(w, 1)) == 0 and order(G.coeff(w, 1)) == 1)

# Determinant-one target interchange covers the opposite zero stratum.
F, G = r**3+w, r**4+sp.Rational(4, 3)*r*w
kappa = sp.Rational(4, 3)
Ft, Gt = G, -F
equal('opposite first-row stratum: full determinant', jac(Ft, Gt), -kappa*w)
check('opposite first-row orders (1,0)',
      order(Ft.coeff(w, 1)) == 1 and order(Gt.coeff(w, 1)) == 0)

# Arbitrary nonzero second/third rows by an exact area-preserving shear.
b, c = sp.symbols('b c')
Gs = sp.expand(G + b*F**2 + c*F**3)
equal('higher-row shear: full determinant', jac(F, Gs), -kappa*w)
equal('second row survives with arbitrary b', Gs.coeff(w, 2).subs(r, 0), b)
equal('third row survives with arbitrary c', Gs.coeff(w, 3).subs(r, 0), c)
A, B = F.coeff(w, 1), Gs.coeff(w, 1)
C, D = F.coeff(w, 2), Gs.coeff(w, 2)
E, H = F.coeff(w, 3), Gs.coeff(w, 3)
T2 = 2*prime(A)*D + prime(C)*B-A*prime(D)-2*C*prime(B)
T3 = 3*prime(A)*H+2*prime(C)*D+prime(E)*B-A*prime(H)-2*C*prime(D)-3*E*prime(B)
equal('evaluated second-row constraint', T2.subs(r, 0), 0)
equal('evaluated third-row constraint', T3.subs(r, 0), 0)

# Original-polynomial finite-row hostile control: all rows through N+1 pass,
# but the exact determinant has a later defect and L remains nonzero.
N = 2
D0 = 4
p0, q0 = D0 + 1, D0 + 2
alpha = sp.symbols('alpha', nonzero=True)
d0 = r**D0 + 1
f0 = sp.expand(p0 * (r**(D0 + 1) / (D0 + 1) + r))
g0 = sp.expand(q0 * (r**(D0 + 2) / (D0 + 2) + r**2 / 2))
z0 = r*w
u0 = w*(1 + z0)
a0 = 1
SN = sp.expand(u0 * sum((-z0)**j for j in range(N + 1)))
FN = sp.expand(f0 + alpha*SN)
GN = sp.expand(g0 + alpha*sp.Rational(q0, p0)*r*SN)
kappa0 = alpha**2*sp.Rational(q0, p0)
equal('finite-row S_N identity', SN,
      w + a0*r**(N + 1)*w**(N + 2))
equal('finite-row F derivative', sp.diff(f0, r), p0*d0)
equal('finite-row G derivative', sp.diff(g0, r), q0*r*d0)
J_N = sp.expand(sp.diff(FN, r)*sp.diff(GN, w)
                 - sp.diff(FN, w)*sp.diff(GN, r))
equal('finite-row determinant factorization', J_N,
      -kappa0*SN*sp.diff(SN, w))
equal('finite-row multiplier', FN.coeff(w, 1), alpha)
equal('finite-row first G coefficient', GN.coeff(w, 1),
      alpha*sp.Rational(q0, p0)*r)
x0, y0 = sp.symbols('x0 y0')
rxy0 = x0*y0**3 - y0
Fxy0 = sp.cancel(FN.subs({r: rxy0, w: 1/y0}, simultaneous=True))
Gxy0 = sp.cancel(GN.subs({r: rxy0, w: 1/y0}, simultaneous=True))
check('finite-row F_N original polynomial', sp.denom(Fxy0) == 1)
check('finite-row G_N original polynomial', sp.denom(Gxy0) == 1)
for k in range(N + 2):
    assert sp.expand(J_N + kappa0*w).coeff(w, k) == 0
equal('finite-row first later defect',
      sp.expand(J_N + kappa0*w).coeff(w, N + 2),
      -kappa0*(N + 3)*a0*r**(N + 1))

print(('FAIL' if failed else 'PASS') + ': ' + str(count) + ' checks; '
      + str(len(failed)) + ' failures. Algebra replay only; see candidate.md for proofs.')
sys.exit(1 if failed else 0)

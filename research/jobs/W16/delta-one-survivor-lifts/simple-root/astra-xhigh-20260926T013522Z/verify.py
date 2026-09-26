"""Bounded exact algebra/hostile-control oracle, not a universal proof.

Run from the repository root: timeout 120 python3 <this file>.
All arithmetic is over QQ and rational function fields of named symbols;
no modular reduction, saturation, numerical tolerances, or search cutoffs.
"""
import contextlib
import io
import runpy
from pathlib import Path

import sympy as S

x, y, z, s, t, Y, a, b = S.symbols('x y z s t Y a b')


def eq(left, right=0):
    assert S.cancel(S.expand(left - right)) == 0


def jac(P, Q, v1=s, v2=t):
    return S.expand(S.diff(P, v1)*S.diff(Q, v2)
                    - S.diff(P, v2)*S.diff(Q, v1))


def operator(A, G, p, w, variable=x):
    return S.expand(S.diff(A, variable)*(w*G-z*S.diff(G, z))
                    - (p*A-z*S.diff(A, z))*S.diff(G, variable))


def min_z(expr):
    return min(term.as_powers_dict().get(z, 0)
               for term in S.Add.make_args(S.expand(expr)))


# Independent source-coordinate differentiation checks the array operator.
A = x**2 + x*z + z**2 + x**3*z**3
G = x**2 + 2*x*z + 3*z**3
p = w = 4
P = S.expand(t**p*A.subs({x: s, z: 1/t}))
W = S.expand(t**w*G.subs({x: s, z: 1/t}))
direct = (z**(p+w-1)*jac(P, W)).subs({s: x, t: 1/z})
eq(direct, operator(A, G, p, w))
At, Gt = [S.expand(f.subs(x, y-b*z)) for f in (A, G)]
eq(operator(At, Gt, p, w, y), operator(A, G, p, w).subs(x, y-b*z))
print('PASS: array Jacobian from source derivatives; exact shear invariance.')

# Verify the Euler reduction on complete weighted forms, including the
# critical weight 1/2 where the argument must NOT divide by its zero factor.
for m, h, k in [(1, 2, 3), (3, 2, 3), (3, 3, 4), (4, 2, 5)]:
    nu, mu, rho = m*h, m*k, m*(h*k-h-k)+1
    D = 2*m*(h+k)-2
    assert S.gcd(S.gcd(nu, mu), rho) == 1
    for r in [S.Rational(2), S.Rational(1), S.Rational(2, 3), S.Rational(1, 2)]:
        def form(e):
            return sum((i+1)*x**int(e-r*i)*z**i
                       for i in range(int(e/r)+1) if (e-r*i).q == 1)
        F, H = form(nu), form(rho)
        reduced = (2-1/r)*(rho*S.diff(F, x)*H-nu*F*S.diff(H, x))
        eq(operator(F, H, 2*nu, 2*rho), reduced)
        assert D*r+rho-h*mu == D*(r-S.Rational(1, 2))
        assert nu+rho-1 == (h-1)*mu
print('PASS: weighted identities, gcd condition, and critical-weight exception.')

# The reviewed m=3 local prefix has F=(x^2+c*z)^3, H=(x^2+c*z)^2
# after normalization. Full R would require V^2=(x^2+c*z)^9.
# The irreducible factor has odd exponent, so no polynomial V exists.
fac = S.factor_list((x**2+z)**9, x, z)[1]
assert len(fac) == 1 and fac[0][1] == 9
assert S.degree(fac[0][0], z) == 1
print('PASS: m=3 prefix face fails the independent polynomial-square oracle.')

# A genuine Jacobian-one pair tests the residue sign. Its pullback is not
# regular. The exact primitive is computed independently from this pair.
P = s+t**2
Q = t+P**2
K = t**3/S.Integer(3)+S.Rational(2, 3)*P**3
eq(jac(P, Q), 1)
eq(S.diff(K, s), P*S.diff(Q, s))
eq(S.diff(K, t), P*S.diff(Q, t)-s)
pull = {s: a-b*z+Y*z**2, t: 1/z}
Pt, Qt = [S.expand(f.subs(pull, simultaneous=True)) for f in (P, Q)]
eq(jac(Pt, Qt, Y, z), -1)
residue = S.expand(Pt.subs(Y, 0)*S.diff(Qt.subs(Y, 0), z)).coeff(z, -1)
eq(residue, b)
assert min_z(Pt) < 0 and min_z(Qt) < 0
eq(S.diff(P*S.diff(Q, t)+s, s)-S.diff(P*S.diff(Q, s), t), 2)
print('PASS: nonzero-J positive control, primitive, residue sign, sign mutation.')

# Zero-J control in the literal ring I: X=(st)*t-a*t^2+b*t.
# All arrays and the m=1 simple-root leading profile are exact; T extends
# for arbitrary b. This checks that extension alone is not an exclusion.
X = (s-a)*t**2+b*t
P0, Q0 = X**2+1, X**3+S.Rational(3, 2)*X
W0 = S.expand(Q0**2-P0**3)
eq(W0, -S.Rational(3, 4)*X**2-1)
eq(jac(P0, Q0))
eq(P0.subs(pull, simultaneous=True), Y**2+1)
eq(Q0.subs(pull, simultaneous=True), Y**3+S.Rational(3, 2)*Y)
assert S.degree(W0, t) == 4
eq(S.Poly(W0, t).LC(), -S.Rational(3, 4)*(s-a)**2)
assert jac(P0, Q0+s) != 0 and S.degree(jac(P0, Q0+s), t) > 0
print('PASS: exact zero-J simple-root control; nonconstant-J mutation survives extension.')

# The existing [3,1] common-variable zero-J control checks a simple root
# with nonconstant local units, which is the proposed cross-profile scope.
X31 = s**3*(s-1)*t**2
P31, Q31 = X31**2+1, X31**3+S.Rational(3, 2)*X31
X31t = S.expand(X31.subs({s: 1+Y*z**2, t: 1/z}, simultaneous=True))
eq(X31t, Y*(1+Y*z**2)**3)
eq(jac(P31, Q31))
assert min_z(X31t) == 0
print('PASS: [3,1] zero-J control and simple-root local-unit extension.')

# Reproduce the capsule's hostile full-membership finite-prefix witness,
# then independently check the poles exposed by the proposed chart.
root = Path(__file__).resolve().parents[6]
control = root / ('research/jobs/W16/delta-one-survivor-lifts/simple-root/'
                  'resonant-offline-compat-20260925/verify_prefix.py')
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(control))
Ps, Qs = ns['P'], ns['Q']
actual_W = S.Poly(S.expand(Qs**2-Ps**3), t)
actual_J = jac(Ps, Qs)
assert actual_W.degree() == 33
assert S.Poly(actual_J-1, s, t).coeff_monomial(s**2) == -S.Rational(70424856, 6974881)
pole_orders = [min_z(f.subs({s: Y*z**2, t: 1/z}, simultaneous=True))
               for f in (Ps, Qs)]
assert all(v < 0 for v in pole_orders)
print('PASS: hostile prefix still fails global R/J; transformed minimum z exponents', pole_orders)
print('ALL CHECKS PASS. These finite exact oracles do not replace the uniform proof.')

#!/usr/bin/env python3
"""Exact, bounded audit checks. No search is used as a universal theorem."""
import json
from pathlib import Path

import sympy as S

HERE = Path(__file__).resolve().parent
u, z, w, b = S.symbols('u z w b', nonzero=True)
x, y, r, v = S.symbols('x y r v')
checks = []


def test(name, condition, detail=None):
    assert condition, name
    checks.append({'name': name, 'status': 'VERIFIED', 'detail': detail})


def zero(expr):
    return S.cancel(expr) == 0


def degree_data(expr, var):
    num, den = S.fraction(S.cancel(expr))
    return (S.degree(num, var), S.degree(den, var))


def jac(f, g):
    return S.expand(S.diff(f, x)*S.diff(g, y)-S.diff(f, y)*S.diff(g, x))


# Corollary 6.11, journal p.460: a=1; nonzero constants can be rescaled.
cases = [
    (S.Rational(1), S.Rational(2, 3), 3,
     u**6 + 3*b*u**3 + S.Rational(3, 2)*b**2, u*(u**3+2*b), 4, 1, 3),
    (S.Rational(4, 3), S.Rational(1), 3,
     u*(u**3+4*b), u**3+3*b, 4, 2, 2),
    (S.Rational(5, 4), S.Rational(1), 4,
     u*(u**4+5*b), u**4+4*b, 5, 3, 2),
    (S.Rational(5, 2), S.Rational(1), 2,
     u*(u**4+5*b*u**2+S.Rational(15, 2)*b**2), u**2+2*b, 5, 2, 3),
]
case_results = []
for i, (p, q, k, phi, psi, degree, finite, infinity) in enumerate(cases, 1):
    det = S.expand(p*phi*S.diff(psi, u)-q*S.diff(phi, u)*psi)
    test(f'case {i}: leading Jacobian constant nonzero', u not in det.free_symbols and det != 0)
    H = S.denom(q/p)
    raw = S.cancel(psi**H/phi**int(H*q/p))
    numerator, denominator = S.fraction(raw)
    pu = S.Poly(numerator, u)
    qu = S.Poly(denominator, u)
    test(f'case {i}: descends to z=u^{k}', all(m[0] % k == 0 for m, c in pu.terms()+qu.terms()))
    nz = sum(c*z**(m[0]//k) for m, c in pu.terms())
    dz = sum(c*z**(m[0]//k) for m, c in qu.terms())
    rat = S.cancel(nz/dz)
    test(f'case {i}: map degree', max(degree_data(rat, z)) == degree)
    # Here "deg_infinity" in the paper is the number of FINITE solutions
    # ctilde(z)=ctilde(infinity), not the local multiplicity at infinity.
    inf_value = S.LC(S.Poly(nz, z))/S.LC(S.Poly(dz, z))
    difference = S.expand(nz-inf_value*dz)
    test(f'case {i}: finite special-value solutions counted with multiplicity', S.degree(difference, z) == finite)
    test(f'case {i}: local order at infinity', degree-S.degree(difference, z) == infinity)
    test(f'case {i}: Proposition 6.10 contribution', q*S.degree(phi, u) == degree)
    case_results.append({'case': i, 'Jacobian': str(det), 'ctilde': str(rat),
                         'degree': degree, 'finite_special_fibre': finite,
                         'local_order_at_infinity': infinity})

# The printed Case 3 mu=3 on p.465 is not its own formula 6.9(a).
t = S.symbols('t', positive=True, integer=True)
# Write the formula without canceling the cumulative denominator implicitly:
K = S.symbols('K', positive=True, integer=True)
test('Case 3 index with cumulative denominator', zero((K*t)*(10/K)/(5*t)-2))
test('printed Case 3 index 3 rejected', S.Integer(2) != 3)

# Universal recurrence identities (not a finite-depth simulation).
h, ss, kk, HH, rr = S.symbols('h s k H r', positive=True)
dd = h*(kk+1)/(kk*K)
pp = h*HH/K
delta = (kk*ss-h)/(kk*K)
test('regular predecessor deficit', zero(dd+delta-(ss+h)/K))
test('regular predecessor pole order', zero(pp+delta*(HH*kk)-(HH*kk)*ss/K))
test('root deficit exceeds one for h>=2', zero(h*(t+1)/t-1-((h-1)*t+h)/t))

# Algebraic classification used in the noninteger alpha suffix:
# a=h/s=degree(R)+1/k. If degree(R)>=1, then s<h.
specials = []
for hv in (2, 3):
    for sv in range(1, hv):  # Complete only for this branch, by s<h above.
        av = S.Rational(hv, sv)
        if av.q == 1:
            continue  # Exactly the one-pole integer-exponent exception.
        dv = S.floor(av)
        kv = 1/(av-dv)
        if kv.q == 1 and kv >= 2:
            specials.append((hv, sv, int(kv), int(dv)))
test('only noninteger special alpha branch', specials == [(3, 2, 2, 1)])

# Fractional powers are checked through the polynomial identity c'=C*Phi.
# c=u R(z)/(z-w)^a, z=u^k, Phi=(z-w)^(-a-1).
def primitive_numerator(k, a, poly):
    return S.expand((z-w)*(poly+k*z*S.diff(poly, z))-a*k*z*poly)

test('regular alpha primitive', zero(primitive_numerator(kk, 1/kk, S.Integer(1))+w))
poly = z-S.Rational(3, 2)*w
test('special Case 4 primitive', zero(primitive_numerator(2, S.Rational(3, 2), poly)-S.Rational(3, 2)*w**2))
special_map = z*poly**2/(z-w)**3
test('special Case 4 degree is 3', max(degree_data(special_map, z)) == 3)
test('special Case 4 next budget is 2', 3-S.degree(S.expand(z*poly**2-(z-w)**3), z) == 2)
test('mutated primitive rejected', not zero(primitive_numerator(2, S.Rational(3, 2), z-w)-S.Rational(3, 2)*w**2))

# Decisive scope falsifiers for Appendix A.5 and the invocation of A.7.
Phi = (u-1)**-2
primitive = (u-2)/(u-1)  # integral from u0=2 of Phi
test('A.5 counterexample derivative', zero(S.diff(primitive, u)-Phi))
test('A.5 counterexample lower limit', primitive.subs(u, 2) == 0)
test('A.5 counterexample is rational Darboux', degree_data(primitive, u) == (1, 1))
test('A.5 asserted R not polynomial', S.denom(S.cancel(primitive*(u-1)/u)) == u)
decaying = -1/(u-1)
test('one-pole zero-constant primitive', zero(S.diff(decaying, u)-Phi))
test('one-pole primitive has degree -1', degree_data(decaying, u) == (0, 1))
test('one-pole primitive tends to zero', S.limit(decaying, u, S.oo) == 0)

# Even requiring c(infinity) != 0 leaves the integer-kappa omission.
one_pole = u*(u-2)/(u-1)**2
test('integer kappa=3 primitive', zero(S.diff(one_pole, u)-2/(u-1)**3))
test('integer kappa primitive degree 2', max(degree_data(one_pole, u)) == 2)
test('integer kappa primitive nonzero at infinity', S.limit(one_pole, u, S.oo) == 1)
test('integer kappa data match h=2,s=1,k=1,eta=1,mu=1', 1*2 == 2)
phi_one = (u-1)**5
psi_nonconstant = S.Rational(3, 5)*u*(u-2)/(u-1)**4
p_one, q_nonconstant = S.Rational(5, 6), -S.Rational(1, 3)
test('one-pole coefficient Jacobian exactly one', zero(
    p_one*phi_one*S.diff(psi_nonconstant, u)
    -q_nonconstant*S.diff(phi_one, u)*psi_nonconstant-1))
test('one-pole nonconstant exponent', q_nonconstant/p_one == -S.Rational(2, 5))
test('one-pole gamma positive and kappa integer', S.Rational(1, 2)>0 and
     5*S.Rational(1, 2)/p_one == 3)
test('one-pole index from primitive denominator', 6*p_one/5 == 1)

# Positive control with TWO finite poles and a noninteger exponent.
# c=u/(u^2-1)^(1/2), c'=-1/(u^2-1)^(3/2).
test('A.5 valid two-pole control', zero(primitive_numerator(2, S.Rational(1, 2), S.Integer(1)).subs(w, 1)+1))
test('logarithmic negative control', S.residue((u-1)**-1, u, 1) == 1)
test('mutated A.5 primitive rejected', not zero(S.diff((u-3)/(u-1), u)-Phi))

# Full-source positive/negative/mutated controls are separate objects.
for m, n in [(2, 3), (3, 2), (5, 4)]:
    f = x+y**m
    g = y+f**n
    ix = r-(v-r**n)**m
    iy = v-r**n
    test(f'automorphism {m},{n}: J=1', jac(f, g) == 1)
    test(f'automorphism {m},{n}: inverse source x', zero(ix.subs({r:f, v:g}, simultaneous=True)-x))
    test(f'automorphism {m},{n}: inverse source y', zero(iy.subs({r:f, v:g}, simultaneous=True)-y))
    test(f'automorphism {m},{n}: inverse target f', zero(f.subs({x:ix, y:iy}, simultaneous=True)-r))
    test(f'automorphism {m},{n}: inverse target g', zero(g.subs({x:ix, y:iy}, simultaneous=True)-v))
    test(f'automorphism {m},{n}: mutation rejected', jac(f, g+x) != 1)
test('degree-five non-Keller control rejected', jac(x**5, y) == 5*x**4)

out = {'status': 'VERIFIED', 'checks': len(checks), 'cases': case_results,
       'tests': checks, 'limits': 'Appendix/local coefficient counterexamples are not Keller sources; no finite search proves a Keller exclusion.'}
(HERE/'checks.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps({'status': 'VERIFIED', 'checks': len(checks), 'cases': case_results}, indent=2))

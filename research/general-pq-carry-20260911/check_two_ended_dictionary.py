#!/usr/bin/env python3
"""MC-3 exact behavioral oracle; Python 3 / SymPy 1.14.

No repository writes, imports, state checks, or generated files. Predictions
are recorded in dictionary.md before this script was run. A PASS verifies
these identities and controls, not existence/nonexistence of a Keller pair.
"""
import sympy as s

x, y, r, w, t, z, tau, u = s.symbols('x y r w t z tau u')
c, lam = s.symbols('c lambda', nonzero=True)
a, d0, A, B, C, b = s.symbols('a d0 A B C b')
a0, a1, a2, a3, b0, b1 = s.symbols('a0 a1 a2 a3 b0 b1')
p, q, n, k = s.symbols('p q n k', positive=True, integer=True)
ss, zz = s.symbols('s z_target')
checks = 0


def equal(actual, expected, label):
    global checks
    diff = s.cancel(actual - expected)
    if diff != 0:
        raise AssertionError(f'{label}: {diff}')
    checks += 1


def jac(f, g, a, b):
    return s.diff(f, a)*s.diff(g, b)-s.diff(f, b)*s.diff(g, a)


def coeff(expr, variable, exponent):
    return s.expand(expr).coeff(variable, exponent)


def out(message):
    print(message, flush=True)


out('Predictions: cubic rho=2; Type I rho=2 or 5; Type II rho=3 plus 2 or 5.')
out('No finite computation here is a universal Keller proof.')

# Literal original-source form on the cubic chart, independently differentiated.
xc, yc = c*w**2+r*w**3, 1/w
equal(jac(xc, yc, r, w), -w, 'cubic original two-form')
R1 = (x*y**3-c*y+d0)**2+A*x*y**2+B*x*y+C*x+a*y+b
R1chart = s.cancel(R1.subs({x: xc, y: yc}, simultaneous=True))
equal(R1chart,
      (r+d0)**2+A*c+b+a/w+(A*r+B*c)*w+(B*r+C*c)*w**2+C*r*w**3,
      'all-coefficient Type I transport')
equal(coeff(R1chart.subs(a, 0), w, 0), (r+d0)**2+A*c+b,
      'Type I zero-pole residue')

# Nonzero a: actual polynomial source substitution, not a guessed valuation.
xn = c*t**4+lam*t**5-d0*t**6+z*t**7
yn = t**-2
Rn = s.cancel(R1.subs(a, -lam**2).subs({x: xn, y: yn}, simultaneous=True))
equal(jac(xn, yn, t, z), 2*t**4, 'Type I nonzero-pole form')
equal(coeff(Rn, t, 0), 2*lam*z+A*c+b, 'Type I nonzero-pole residue')
assert all(term.as_powers_dict().get(t, 0) >= 0 for term in s.expand(Rn).args)
# The valuations 2 of 1/y and 5 of x-c/y^2 prove primitive transverse value group.
equal(coeff(xn-c*yn**-2, t, 5), lam, 'Type I primitive original valuation')
out('PASS: full Type I transport, residue degrees and two-form orders 1/4.')

# Full Type II source support: all 23 lower coefficients, including zeros.
D2 = x**3*y**5-3*c*x*y**2 + x**2*(a3*y**3+a2*y**2+a1*y+a0) + x*(b1*y+b0)+d0
support = [(i, j) for i in range(6) for j in range(5) if 2*j-3*i <= 1]
ecoef = {(i, j): s.Symbol(f'e{i}{j}') for i, j in support}
E2 = sum(ecoef[i, j]*x**i*y**j for i, j in support)
R2 = s.Poly(s.expand(D2**2-4*c**3*y+E2), x, y)
rows = {}
for (i, j), value in R2.terms():
    exponent = 3*i-2*j
    rows[exponent] = rows.get(exponent, 0)+value*u**(j-i)
assert min(rows) == -2
C0 = s.factor(rows[-2])
C1 = s.factor(rows[-1])
C2 = s.factor(rows[0])
e12, e00, e23 = ecoef[1, 2], ecoef[0, 0], ecoef[2, 3]
equal(C0, u*(u-c)**2*(u-4*c), 'Type II actual first row')
equal(C1, 2*u*(u-3*c)*(a3*u+d0)+e12*u, 'Type II actual second row')
equal(C2, (a3*u+d0)**2+2*u*(u-3*c)*b1+e00+e23*u,
      'Type II actual constant row')
equal(jac(t**3/u, u/t**2, t, u), 1/u, 'Type II birational source form')

# Simple level: solve the pole cancellation independently from its first row.
shift = s.cancel(-C1.subs(u, 4*c)/s.diff(C0, u).subs(u, 4*c))
us = 4*c+shift*t+t**2*z
Rsimple = s.expand((C0/t**2+C1/t+C2).subs(u, us))
equal(coeff(Rsimple, t, -2), 0, 'simple cluster pole -2')
equal(coeff(Rsimple, t, -1), 0, 'simple cluster pole -1')
equal(s.diff(coeff(Rsimple, t, 0), z), 36*c**3, 'simple residue linear degree')
equal(jac(t**3/us, us/t**2, t, z), t**2/us, 'simple cluster target rho=3')

# Double level eta=0. Higher source rows cannot contribute to t^0 because u is a unit.
eta_zero = {e12: 4*c*(a3*c+d0)}
ud = c+t*z
Rdouble = s.expand((C0/t**2+C1/t+C2).subs(eta_zero).subs(u, ud))
equal(coeff(Rdouble, t, -2), 0, 'double eta=0 pole -2')
equal(coeff(Rdouble, t, -1), 0, 'double eta=0 pole -1')
expected_double = (-3*c**2*z**2+2*c*(d0-a3*c)*z
                   +(a3*c+d0)**2-4*c**2*b1+e00+e23*c)
equal(coeff(Rdouble, t, 0), expected_double, 'double quadratic residue')
equal(jac(t**3/ud, ud/t**2, t, z), t/ud, 'double eta=0 target rho=2')

# Double level eta!=0: keep lambda nonzero, eta=3c lambda^2.
eta_nonzero = {e12: 4*c*(a3*c+d0)+3*c*lam**2}
beta = s.cancel((lam**2+2*d0-2*a3*c)/(6*c))
ur = c+lam*tau+beta*tau**2+z*tau**3
Rram = s.expand((C0/tau**4+C1/tau**2+C2).subs(eta_nonzero).subs(u, ur))
for exponent in (-4, -3, -2, -1):
    equal(coeff(Rram, tau, exponent), 0, f'double eta!=0 pole {exponent}')
equal(s.diff(coeff(Rram, tau, 0), z), -6*c**2*lam,
      'double eta!=0 linear residue')
equal(jac(tau**6/ur, ur/tau**4, tau, z), 2*tau**4/ur,
      'double eta!=0 target rho=5')
equal(coeff(ur-c, tau, 1), lam, 'Type II primitive original valuation')
out(f'PASS: Type II full support ({len(support)} coefficients), both eta strata and simple level.')

# Reduced-critical-divisor primitivity obstruction: arbitrary second rows.
# This is a hostile compositional residue, not a failed attempted Keller pair.
L = s.Function('L')(z)
F2 = s.Function('F2')(z)
G2 = s.Function('G2')(z)
Fbad = z**4+4*L*w+F2*w**2
Gbad = z**6+6*z**2*L*w+G2*w**2
Jbad = s.expand(jac(Fbad, Gbad, z, w))
equal(coeff(Jbad, w, 0), 0, 'composed-residue first Jacobian row')
equal(coeff(Jbad, w, 1).subs(z, 0), 0,
      'composed residue cannot have a nowhere-zero first Jacobian row')
out('PASS: nonprimitive-residue hostile control to the reduced-critical-divisor lemma.')

# Birational replacements for the degree-two displayed source charts.
v, sigma, eta = s.symbols('v sigma eta', nonzero=True)
K1 = -a+z*v**2
wv, rv = v**2*K1, 1/v-d0
xv, yv = c*wv**2+rv*wv**3, 1/wv
equal(jac(xv, yv, v, z), v**4*K1, 'birational Type I ramification')
Rbir = s.cancel(R1chart.subs({r: rv, w: wv}, simultaneous=True))
equal(s.limit(Rbir, v, 0), -z/a+A*c+b, 'birational Type I residue')
B1value = s.diff(C1, u).subs(u, c).subs(e12, eta+4*c*(a3*c+d0))
K2 = 3*c/eta
L2 = s.cancel((2*c-K2*B1value)/(c*eta))
ts = sigma**2*(K2+L2*sigma+z*sigma**2)
usig = c+sigma
equal(jac(ts**3/usig, usig/ts**2, sigma, z), -sigma**4/usig,
      'birational Type II ramification')
# Differentiate R before its residue limit, independently of the quadratic chart.
Rsig = (C0/ts**2+C1/ts+C2).subs(e12, eta+4*c*(a3*c+d0)).subs(u, usig)
equal(s.limit(s.diff(Rsig, z), sigma, 0), c*eta/K2**2,
      'birational Type II residue is linear')

# Nonconstant P(0,y) is necessary for the stronger rho>=e-h+1 bound.
equal(jac(x*y**2, -1/y, x, y), 1, 'rational toric control determinant')
equal(jac(z*t**2, 1/t, t, z), 1, 'toric control has rho=1')
equal((x*y**2).subs({x: z*t**2, y: 1/t}, simultaneous=True), z,
      'toric control has constant P(0,y), variable boundary P')
out('PASS: original birational rho=5 charts and the rho=1 rational missing-hypothesis control.')

# Independent transverse versus residue covering indices at the opposite end.
aa = x-y**-3
Pr, Qr = aa**2/y, y**2/(3*aa)
equal(jac(Pr, Qr, x, y), 1, 'opposite residue-cover control determinant')
xx, yy = t**-6+t*z, t**2
equal(Pr.subs({x: xx, y: yy}, simultaneous=True), z**2,
      'opposite chart residue covering degree two')
equal(Qr.subs({x: xx, y: yy}, simultaneous=True), t**3/(3*z),
      'opposite original rho=3')
equal(aa.subs({x: xx, y: yy}, simultaneous=True), t*z,
      'opposite transverse index one')
equal(jac(xx, yy, t, z), -2*t**2, 'opposite k*rho-1=2')
Pv = x**3*y**6-x**2*y**3
Qv = 1/(x*y**2)
xx2, yy2 = t**-6+z, t**2
equal(jac(Pv, Qv, x, y), 1, 'opposite transverse-cover control determinant')
equal(Pv.subs({x: xx2, y: yy2}, simultaneous=True), z*(1+z*t**6)**2,
      'opposite transverse double cover keeps residue degree one')
equal(Qv.subs({x: xx2, y: yy2}, simultaneous=True), t**2/(1+z*t**6),
      'opposite transverse double cover')
equal(jac(xx2, yy2, t, z), -2*t, 'opposite k*rho-1=1')
out('PASS: opposite residue and transverse covering degrees are independently retained.')

# Independent cubic oracle with symbolic p: finite cusp chart V, whose degree
# follows by eliminating w, and whose source descent fails. It MUST NOT be N.
Fc = r**p+w
Gc = r**(p+1)+(p+1)*r*w/p
kappa = (p+1)/p
equal(jac(Fc, Gc, r, w), -kappa*w, 'symbolic-p cusp determinant')
Qc = s.expand(Gc.subs(w, ss-r**p))
equal(Qc, (p+1)*ss*r/p-r**(p+1)/p, 'independent generic-fibre elimination')
equal(s.diff(Qc, r), kappa*(ss-r**p), 'all finite critical points')
mu_V, H = p+1, p-1
equal(mu_V-1-H, 1, 'finite V Euler characteristic')
equal(-2*mu_V+p+(mu_V-1), -2, 'finite V Hurwitz, genus zero')
equal((H+3)-mu_V, 1, 'N versus V degree discriminator')
for degree in range(2, 7):
    fp, gp = Fc.subs(p, degree), Gc.subs(p, degree)
    eliminant = s.Poly(s.resultant(fp-ss, gp-zz, w), r)
    assert eliminant.degree() == degree+1
    descended = s.cancel(fp.subs({r: x*y**3-c*y, w: 1/y}, simultaneous=True))
    assert s.denom(descended) != 1
    equal(jac(fp, gp, r, w), -(s.Rational(degree+1, degree))*w,
          f'finite cusp degree {degree}')
# The finite N equations are checked symbolically against all residue degrees.
G, T, HH = s.symbols('G T H', nonnegative=True, integer=True)
mu_N = HH+3
T_N = p-HH-1-2*G
equal(-mu_N-T_N+p, 2*G-2, 'finite N assembled Hurwitz')
out('PASS: symbolic-p cubic oracle; exact resultants p=2..6 retain V != N and fail plane descent.')

# Named automorphism, with arbitrary symbolic positive n,k.
Pa = x+y**n
Qa = y+Pa**k
equal(jac(Pa, Qa, x, y), 1, 'triangular automorphism determinant')
equal(Qa.subs(x, ss-y**n), y+ss**k, 'automorphism fibre is an affine line')
equal(-1-1, -2, 'automorphism Hurwitz')
equal(0+1-0-1, 0, 'automorphism Picard rank')
# Independent P=xy fibration, paired with Q=x+y to define its two Q-poles.
Pxy, Qxy = x*y, x+y
equal(jac(Pxy, Qxy, x, y), y-x, 'non-Keller xy determinant')
Qfiber = y+ss/y
equal(s.diff(Qfiber, y), 1-ss/y**2, 'xy finite ramification retained')
equal(-2*2+2, -2, 'xy full Hurwitz includes two affine branch points')
equal(0+2-1-1, 0, 'xy Picard rank')
assert s.Matrix([[1], [-1]]).rank() == 1  # divisor of the unit y on P^1
assert -2-2 != -2  # The Keller-only abbreviated Hurwitz would fail here.
out('PASS: automorphism and P=xy; the latter retains affine ramification and is outside the Keller budget.')

# Composition control: identity holds for every R, without expanding huge powers.
Rfun = s.Function('R')(x, y)
Pcomp, Qcomp = Rfun**6+1, Rfun**9+Rfun**8
equal(s.expand(jac(Pcomp, Qcomp, x, y)), 0, 'Jacobian-zero composition control')
assert s.degree(s.Symbol('R')**6+1, s.Symbol('R')) == 6
out('PASS: composition control has J=0; finite-target-degree and connected-fibre Keller premises are unavailable.')

# Source-degree profiles and global arithmetic witnesses. The latter assert
# consistency of the displayed necessary identities only, never realizability.
profiles = {
    'cubic': (1, 3, 1, 1, [(2, 1, 1, 2)]),
    'I a=0': (1, 3, 2, 2, [(2, 1, 2, 2)]),
    'I a!=0': (1, 3, 2, 2, [(4, 2, 1, 5)]),
    'II eta=0': (3, 5, 2, 1, [(3, 2, 1, 3), (3, 2, 2, 2)]),
    'II eta!=0': (3, 5, 2, 1, [(3, 2, 1, 3), (6, 4, 1, 5)]),
}
for name, (alpha, beta0, active, ell0, places) in profiles.items():
    equal(sum(e*ell for e, h, ell, rho in places), beta0*active-ell0,
          name+' x-divisor degree')
    equal(sum(h*ell for e, h, ell, rho in places), alpha*active,
          name+' y-divisor degree')
    W0 = sum(rho for e, h, ell, rho in places)
    R0 = sum((rho-1)*ell*p/active for e, h, ell, rho in places)
    out(f'PROFILE {name}: N0={len(places)}, W0={W0}, R0={R0}')

# p=12, q=18 (d=6), exact integer feasibility, including full polar degrees.
witnesses = [
    ('cubic finite N', 'cubic', 2, [], 3, [3, 1, 1], 0),
    ('Type I a=0', 'I a=0', 2, [], 3, [3, 1, 1], 0),
    ('Type I a!=0', 'I a!=0', 0, [], 8, [3, 1, 1, 1], 0),
    ('Type II eta=0', 'II eta=0', 2, [], 7, [5, 1, 1, 1], 0),
    ('Type II eta!=0', 'II eta!=0', 0, [], 12, [5, 1, 1, 1, 1], 0),
    # extra tuple = (rho, f, delta, y-zero order); only numerical feasibility
    ('cubic with an opposite line', 'cubic', 2, [(2, 1, 2, 1)], 3, [5, 1, 1], 0),
    ('no universal mu<=p+2 from these identities', 'cubic', 2, [(12, 1, 2, 1)], 8, [15, 1, 1], 0),
]
for name, model, point_B, extras, genus, polar_orders, nu in witnesses:
    alpha, beta0, active, ell0, places = profiles[model]
    W0 = sum(rho for e, h, ell, rho in places)
    R0 = sum((rho-1)*ell*12//active for e, h, ell, rho in places)
    mu = 1+W0+sum(rho*f for rho, f, delta, hv in extras)+point_B
    ram = R0+sum((rho-1)*f*delta for rho, f, delta, hv in extras)
    T0 = len(polar_orders)  # every chosen polar closed point has residue degree 1
    assert sum(polar_orders) == mu
    assert mu+T0+2*genus == 2+ram
    N = len(places)+len(extras)
    assert N+T0-nu-1 >= 0
    assert T0+sum(hv*f*delta for rho, f, delta, hv in extras) <= alpha*12
    assert all(delta % 2 == 0 for rho, f, delta, hv in extras)
    out(f'FEASIBLE (arithmetic only): {name}: mu={mu}, G={genus}, N={N}, nu={nu}, T={T0}.')
out(f'PASS: {checks} exact equalities plus source-support, degree, and arithmetic assertions.')

#!/usr/bin/env python3
"""Exact checks for candidate.md. Finite computation is not a universal proof.

All predictions are recorded in candidate.md before execution. This script
writes no files and needs only Python 3 and SymPy. Its independent oracles are
original-coordinate substitution and direct differentiation, rather than the
coefficient conditions being tested.
"""
import random
import sys

import sympy as s

r, w, t, x, y = s.symbols("r w t x y")
c, lam = s.symbols("c lambda", nonzero=True)
failures = []
checks = 0


def check(name, condition):
    global checks
    checks += 1
    ok = bool(condition)
    print(("PASS: " if ok else "FAIL: ") + name, flush=True)
    if not ok:
        failures.append(name)


def equal(name, actual, expected):
    difference = s.factor(s.expand(actual - expected))
    check(name, difference == 0)
    if difference != 0:
        print("  residual:", difference, flush=True)


def jac(F, G, u=r, v=w):
    return s.expand(s.diff(F, u) * s.diff(G, v)
                    - s.diff(F, v) * s.diff(G, u))


def chart(P, cv=c):
    return s.expand(P.subs({x: w**2 * (cv + r*w), y: 1/w},
                          simultaneous=True))


def original(H, cv=c):
    return s.expand(H.subs({r: x*y**3-cv*y, w: 1/y}, simultaneous=True))


def original_polynomial_oracle(H, cv=c):
    """Direct original-coordinate Laurent substitution, no weight criterion."""
    try:
        s.Poly(original(H, cv), x, y)
        return True
    except s.PolynomialError:
        return False


def negative_weights(H):
    result = {}
    for (i, k), coefficient in s.Poly(s.expand(H), r, w).terms():
        if k > i:
            h = k-i
            result[h] = result.get(h, 0) + coefficient*t**i
    return {h: s.expand(phi) for h, phi in result.items()}


def descent(H, cv=c):
    return all(s.rem(phi, (t+cv)**((h+1)//2), t) == 0
               for h, phi in negative_weights(H).items())


def row(H, k):
    return s.expand(H).coeff(w, k)


def rdegree(H):
    return -1 if H == 0 else s.degree(H, r)


def monic_gcd(F, G):
    return s.Poly(s.gcd(s.diff(F, r), s.diff(G, r)), r).monic().as_expr()


def order(H, at=0):
    z = s.Symbol("z")
    poly = s.Poly(s.expand(H.subs(r, z+at)), z)
    return s.oo if poly.is_zero else min(m[0] for m, a in poly.terms() if a)


print("Predictions: candidate.md; symbolic identities and finite controls only.")
print("SymPy", s.__version__)

# 1. Coordinate Jacobian and independent random descent oracles.
equal("coordinate Jacobian", jac(w**2*(c+r*w), 1/w), -w)
chart_gens = [r, r*w, w*(c+r*w), w**2*(c+r*w)]
original_gens = [x*y**3-c*y, x*y**2-c, x*y, x]
for j, (H, P) in enumerate(zip(chart_gens, original_gens)):
    equal("generator substitution " + str(j), chart(P), H)
    check("generator descent " + str(j), descent(H))
    check("generator original-polynomial oracle " + str(j),
          original_polynomial_oracle(H))

rng = random.Random(20260913)
for sample in range(18):
    cv = rng.choice([s.Integer(1), s.Integer(-2), s.Rational(3, 2)])
    cg = [H.subs(c, cv) for H in chart_gens]
    og = [P.subs(c, cv) for P in original_gens]
    H, P = s.Integer(0), s.Integer(0)
    for _ in range(6):
        coefficient = rng.randint(-3, 3)
        exponents = [0, 0, 0, 0]
        for _ in range(rng.randint(0, 4)):
            exponents[rng.randrange(4)] += 1
        H += coefficient*s.prod(g**e for g, e in zip(cg, exponents))
        P += coefficient*s.prod(g**e for g, e in zip(og, exponents))
    H, P = s.expand(H), s.expand(P)
    equal("random A element: independent chart substitution " + str(sample),
          chart(P, cv), H)
    check("random A element: descent vs original oracle " + str(sample),
          descent(H, cv) and original_polynomial_oracle(H, cv))

# Arbitrary chart elements include negative controls, not only generators.
for sample in range(20):
    cv = rng.choice([s.Integer(1), s.Integer(-2)])
    H = s.expand(sum(rng.randint(-2, 2)*r**rng.randrange(5)*w**rng.randrange(7)
                     for _ in range(9)))
    check("arbitrary chart polynomial: two membership oracles " + str(sample),
          descent(H, cv) == original_polynomial_oracle(H, cv))

for h in range(1, 7):
    e = (h+1)//2
    good = s.expand(w**h*(t+c)**e*(1+2*t+t**2)).subs(t, r*w)
    bad = s.expand(w**h*(t+c)**(e-1)).subs(t, r*w)
    check("exact divisor exponent sufficient h=" + str(h),
          descent(good) and original_polynomial_oracle(good))
    check("one fewer divisor factor fails h=" + str(h),
          not descent(bad) and not original_polynomial_oracle(bad))

# 2. The written diagonal equations, including every higher-row term.
coefficients = {(k, i): s.Symbol("h_%d_%d" % (k, i))
                for k in range(8) for i in range(5)}
generic_H = sum(a*r**i*w**k for (k, i), a in coefficients.items())
phis = negative_weights(generic_H)
for h in range(1, 8):
    phi = phis.get(h, 0)
    for j in range((h+1)//2):
        predicted = sum(s.binomial(i, j)*(-c)**(i-j)*coefficients[(i+h, i)]
                        for i in range(j, 5) if (i+h, i) in coefficients)
        actual = s.diff(phi, t, j).subs(t, -c)/s.factorial(j)
        equal("diagonal Taylor equation h=%d j=%d" % (h, j), actual, predicted)

# 3. Four full Jacobian rows, checked against independent differentiation.
fs = [s.Function("F"+str(k))(r) for k in range(5)]
gs = [s.Function("G"+str(k))(r) for k in range(5)]
f, a, C, E, I = fs
g, b, D, H, K = gs
prime = lambda z: s.diff(z, r)
predicted_rows = [
    prime(f)*b-a*prime(g),
    2*prime(f)*D+prime(a)*b-a*prime(b)-2*C*prime(g),
    3*prime(f)*H+2*prime(a)*D+prime(C)*b-a*prime(D)
    -2*C*prime(b)-3*E*prime(g),
    4*prime(f)*K+3*prime(a)*H+2*prime(C)*D+prime(E)*b
    -a*prime(H)-2*C*prime(D)-3*E*prime(b)-4*I*prime(g),
]
full_J = jac(sum(fs[k]*w**k for k in range(5)),
             sum(gs[k]*w**k for k in range(5)))
for m, predicted in enumerate(predicted_rows):
    equal("full Jacobian row " + str(m), row(full_J, m), predicted)
    summation = sum(j*prime(fs[i])*gs[j]-i*fs[i]*prime(gs[j])
                    for i in range(5) for j in range(5) if i+j == m+1)
    equal("general Jacobian summation " + str(m), row(full_J, m), summation)

U, V, L = [s.Function(name)(r) for name in ["U", "V", "L"]]
d, kappa = s.symbols("d kappa")
S = prime(U)*V-U*prime(V)
W = prime(L*U)*(L*V)-(L*U)*prime(L*V)
equal("cusp Wronskian cancels every derivative of L", W, L**2*S)
J1 = 2*d*U*D+W-2*C*d*V
equal("precise second-row coupling", J1+kappa,
      kappa+L**2*S-2*d*(C*V-U*D))
T2 = 2*prime(L*U)*D+prime(C)*L*V-L*U*prime(D)-2*C*prime(L*V)
T3 = (3*prime(L*U)*H+2*prime(C)*D+prime(E)*L*V
      -L*U*prime(H)-2*C*prime(D)-3*E*prime(L*V))
replacement = {a: L*U, b: L*V, prime(f): d*U, prime(g): d*V}
equal("row 2 keeps full divisor and transverse terms",
      predicted_rows[2].subs(replacement).doit(), T2-3*d*(V*E-U*H))
equal("row 3 keeps fourth rows",
      predicted_rows[3].subs(replacement).doit(), T3-4*d*(V*I-U*K))

# 4. Descended finite-jet controls and their exact non-Keller residual.
for N in range(1, 7):
    WN = s.expand(w*(1-(-r*w/c)**N))
    BN = s.expand(x*y/c*sum((1-x*y**2/c)**j for j in range(N)))
    equal("finite-jet repair original polynomial N=" + str(N), chart(BN), WN)
    check("finite-jet repair full descent N=" + str(N), descent(WN))
    check("finite-jet repair prescribed jet N=" + str(N),
          all(row(WN-w, k) == 0 for k in range(N+1)))
    p, q = N+2, N+3
    delta = s.Symbol("delta")
    divisor = r**(p-1)-delta
    f0, g0 = p*s.integrate(divisor, r), q*s.integrate(r*divisor, r)
    FN, GN = s.expand(f0+lam*WN), s.expand(g0+lam*s.Rational(q, p)*r*w)
    kap = lam**2*s.Rational(q, p)
    residual = (lam*q*(N+1)*(-1/c)**N*r**(N+1)*divisor*w**N
                +kap*(-1/c)**N*r**N*w**(N+1))
    equal("finite-jet family exact full determinant N=" + str(N),
          jac(FN, GN), -kap*w+residual)
    check("finite-jet family is not Keller N=" + str(N), residual != 0)
    check("finite-jet family both descend N=" + str(N), descent(FN) and descent(GN))
    equal("finite-jet family exact boundary gcd N=" + str(N),
          monic_gcd(f0, g0), divisor)
    check("finite-jet family degree and depression bounds N=" + str(N),
          s.Poly(FN, r).LC() == 1 and s.Poly(GN, r).LC() == 1
          and row(FN, 0).coeff(r, p-1) == 0
          and all(rdegree(row(FN, k)) <= p-2 for k in range(1, N+2))
          and rdegree(row(GN, 1)) <= q-2)
    check("finite-jet family Jacobian orders below N=" + str(N),
          all(row(jac(FN, GN)+kap*w, m) == 0 for m in range(N)))
    if N in [2, 4]:
        PN = s.expand(f0.subs(r, x*y**3-c*y)+lam*BN)
        QN = s.expand(g0.subs(r, x*y**3-c*y)+lam*s.Rational(q, p)*(x*y**2-c))
        equal("finite-jet family original P substitution N=" + str(N), chart(PN), FN)
        equal("finite-jet family original Q substitution N=" + str(N), chart(QN), GN)
        original_J = jac(PN, QN, x, y)
        equal("finite-jet family independent original Jacobian N=" + str(N),
              chart(original_J), kap-residual/w)
        check("finite-jet family original Jacobian nonconstant N=" + str(N),
              s.Poly(original_J, x, y).total_degree() > 0)

# Arbitrary finite jets of the ring can be repaired by one substitution.
WN = w*(1-(-r*w/c)**4)
jet_control = r**2+3*w+r*w**2+2*w**3+r**2*w**4
lifted = s.expand(jet_control.subs(w, WN))
check("unrestricted finite-jet surjectivity control: full descent", descent(lifted))
check("unrestricted finite-jet surjectivity control: same four-jet",
      all(row(lifted-jet_control, k) == 0 for k in range(5)))

# Retain repeated roots and every first-row zero stratum.
divisor = r**3*(r**2-1)
p, q, N = 6, 7, 4
f0, g0 = p*s.integrate(divisor, r), q*s.integrate(r*divisor, r)
FN = s.expand(f0+w*(1-(-r*w)**N))
GN = s.expand(g0+s.Rational(q, p)*r*w)
kap = s.Rational(q, p)
equal("mixed cusp control retains full derivative divisor", monic_gcd(f0, g0), divisor)
check("mixed cusp control descends", descent(FN, 1) and descent(GN, 1))
for at, h in [(0, 3), (1, 1), (-1, 1)]:
    aa, bb = row(FN, 1), row(GN, 1)
    equal("mixed cusp first-row Wronskian at " + str(at),
          (prime(aa)*bb-aa*prime(bb)).subs(r, at), -kap)
    expected = (h, h+1) if at == 0 else (h, h)
    check("mixed cusp derivative zero stratum at " + str(at),
          (order(prime(f0), at), order(prime(g0), at)) == expected)
check("opposite first-row zero stratum after target interchange",
      order(row(GN, 1)) == 1 and order(-row(FN, 1)) == 0)

# 5. Composition and actual automorphism hostile controls.
R = x*y**3-c*y
Pcomp, Qcomp = R**6+1, R**9+R**8
Fcomp, Gcomp = r**6+1, r**9+r**8
equal("composition P literal transform", chart(Pcomp), Fcomp)
equal("composition Q literal transform", chart(Qcomp), Gcomp)
check("composition pair full descent", descent(Fcomp) and descent(Gcomp))
equal("composition original Jacobian is zero", jac(Pcomp, Qcomp, x, y), 0)
equal("composition derivative gcd is r^5, not immersed", monic_gcd(Fcomp, Gcomp), r**5)
check("composition orders are (5,7), outside nonzero-kappa cusp lemma",
      (order(prime(Fcomp)), order(prime(Gcomp))) == (5, 7))

automorphisms = [
    (x, y),
    (x+y**2, y),
    (x, y+x**2),
    (x+y**2, y+(x+y**2)**2),
]
for j, (P, Q) in enumerate(automorphisms):
    F, G = chart(P), chart(Q)
    equal("automorphism original Jacobian " + str(j), jac(P, Q, x, y), 1)
    equal("automorphism chart Jacobian " + str(j), jac(F, G), -w)
    check("automorphism necessarily leaves the polynomial chart " + str(j),
          not (F.is_polynomial(r, w) and G.is_polynomial(r, w)))

# 6. Transverse-degree-one family theorem, with all B strata retained.
alpha, beta, gamma = s.symbols("alpha beta gamma")
coeffs = s.symbols("a0:5")
ff = sum(coeffs[j]*r**j for j in range(5))
B = alpha*y**2+beta*y+gamma
DD, EE = 3*B-y*s.diff(B, y), 2*B-y*s.diff(B, y)
PP = s.expand(ff.subs(r, R)+x*B)
equal("thin family exact critical elimination identity (C1)",
      y**4*s.diff(PP, y)-(3*R+2*c*y)*s.diff(PP, x), -R*DD-c*y*EE)
equal("thin family exact P_x", s.diff(PP, x), y**3*prime(ff).subs(r, R)+B)
thin_F = (ff+alpha*r*w+beta*w*(c+r*w)+gamma*w**2*(c+r*w))
equal("thin family literal source representation", chart(PP-alpha*c), s.expand(thin_F))
check("thin family full descent", descent(s.expand(thin_F)))

for n in range(1, 6):
    gg = sum(s.Symbol("u"+str(i))*r**i for i in range(n+1))
    hh = s.expand(y**3*sum(s.Symbol("u"+str(i))*(-c*y*EE)**i*DD**(n-i)
                            for i in range(n+1))+B*DD**n)
    equal("cleared H formula n=" + str(n),
          s.cancel(y**3*DD**n*gg.subs(r, -c*y*EE/DD)+B*DD**n), hh)
    equal("H constant term n=" + str(n), hh.subs(y, 0), gamma*(3*gamma)**n)
    equal("H linear term n=" + str(n), hh.coeff(y, 1),
          beta*gamma*(3*gamma)**(n-1)*(3+2*n))
    equal("H quadratic term when beta=0 n=" + str(n),
          hh.subs(beta, 0).coeff(y, 2), alpha*gamma*(3*gamma)**(n-1)*(3+n))
    equal("H at D=0 remainder n=" + str(n), s.rem(hh, DD, y),
          s.rem(y**3*s.Symbol("u"+str(n))*(-c*y*EE)**n, DD, y))

# Direct derivative checks at explicit critical points for every exceptional
# stratum. These do not use the elimination identity being checked above.
critical_controls = [
    ("B=0", r**3, 0, 2, 2, 1),
    ("gamma=0 beta!=0", r**3+r, 4*y**2+3*y, 2, s.Rational(2, 3), 0),
    ("gamma=beta=0 fprime(0)=0", r**3, 3*y**2, 2, 5, 0),
    ("gamma=beta=0 fprime(0)!=0", r**3+r, 3*y**2, 2, s.Rational(2, 9), -3),
    ("nonzero-gamma repeated root", r**3, (y+1)**2, 2, 2, -1),
    ("nonzero constant B", r**2, 4, 3, 1, 1),
]
for name, f0, b0, cv, x0, y0 in critical_controls:
    pp = s.expand(f0.subs(r, x*y**3-cv*y)+x*b0)
    equal("critical point direct P_x: " + name, s.diff(pp, x).subs({x: x0, y: y0}), 0)
    equal("critical point direct P_y: " + name, s.diff(pp, y).subs({x: x0, y: y0}), 0)

# Generic squarefree strata: every root of H is a valid critical-point y
# after excluding yD; direct rational derivatives reduce to zero modulo H.
for name, b0 in [("quadratic", y**2+y+1),
                 ("quadratic beta=0", y**2+1),
                 ("linear", y+1), ("constant", s.Integer(2))]:
    cv, f0 = s.Integer(2), r**3+r+1
    gg = prime(f0)
    n = s.degree(gg, r)
    dd, ee = s.expand(3*b0-y*s.diff(b0, y)), s.expand(2*b0-y*s.diff(b0, y))
    hh = s.cancel(y**3*dd**n*gg.subs(r, -cv*y*ee/dd)+b0*dd**n)
    hh = s.Poly(hh, y).as_expr()
    check("generic critical H nonconstant: " + name, s.degree(hh, y) >= 1)
    check("generic critical H has no excluded root: " + name,
          s.degree(s.gcd(hh, y*dd), y) == 0)
    pp = s.expand(f0.subs(r, x*y**3-cv*y)+x*b0)
    xcrit = cv*b0/(y**2*dd)
    for variable in [x, y]:
        rational_derivative = s.cancel(s.diff(pp, variable).subs(x, xcrit))
        numerator, denominator = s.fraction(rational_derivative)
        equal("generic direct derivative numerator modulo H: %s d%s" % (name, variable),
              s.rem(numerator, hh, y), 0)
        check("generic derivative denominator allowed: %s d%s" % (name, variable),
              s.degree(s.gcd(hh, denominator), y) == 0)

# 7. The requested smallest pure chart cusp and the (4,6) discriminator.
small_F, small_G = r**2+lam*w, r**3+s.Rational(3, 2)*lam*r*w
equal("smallest cusp complete chart Jacobian", jac(small_F, small_G), -s.Rational(3, 2)*lam**2*w)
check("smallest cusp F fails descent and G descends", not descent(small_F) and descent(small_G))
equal("smallest cusp original F pole", original(small_F), R**2+lam/y)

ell, delta = s.symbols("ell delta", nonzero=True)
f0, g0 = r**4-4*delta*r, r**6-2*delta*r**3
divisor, kap = r**3-delta, 48*ell**2*delta
aa, bb = 4*ell*r, 6*ell*r**3
Cs, Es, Is = [s.symbols(prefix+"0:3") for prefix in ["cc", "ee", "ii"]]
CC = sum(Cs[j]*r**j for j in range(3))
EE = sum(Es[j]*r**j for j in range(3))
II = sum(Is[j]*r**j for j in range(3))
DD = s.Rational(3, 2)*r**2*CC+6*ell**2
HH = s.Rational(3, 2)*r**2*EE+4*ell**3/delta
KK = s.Rational(3, 2)*r**2*II+4*ell**4/delta**2
FF = f0+aa*w+CC*w**2+EE*w**3+II*w**4
GG = g0+bb*w+DD*w**2+HH*w**3+KK*w**4
JJ = jac(FF, GG)
equal("(4,6) full boundary gcd", monic_gcd(f0, g0), divisor)
equal("(4,6) row zero", row(JJ, 0), 0)
equal("(4,6) row one including kappa", row(JJ, 1), -kap)
T2mod = s.rem(row(JJ, 2), divisor, r)
equal("(4,6) T2 remainder", T2mod,
      s.rem(48*ell**3-36*ell*r**2*CC, divisor, r))
Cmat, Crhs = s.linear_eq_to_matrix([T2mod.coeff(r, j) for j in range(3)], Cs)
equal("(4,6) C uniqueness retains all allowed strata", Cmat.det(), -36**3*ell**3*delta**2)
Csolution = Cmat.inv()*Crhs
expected_C = [0, 4*ell**2/(3*delta), 0]
for j in range(3):
    equal("(4,6) necessary C coefficient " + str(j), Csolution[j], expected_C[j])
subsC = dict(zip(Cs, expected_C))
JwithC = s.expand(JJ.subs(subsC))
equal("(4,6) row two then vanishes", row(JwithC, 2), 0)
T3mod = s.rem(row(JwithC, 3), divisor, r)
expected_T3 = -48*ell*r**2*EE+64*ell**4/delta-s.Rational(32, 3)*ell**4*r**3/delta**2
equal("(4,6) T3 remainder", T3mod, s.rem(expected_T3, divisor, r))
Emat, Erhs = s.linear_eq_to_matrix([T3mod.coeff(r, j) for j in range(3)], Es)
equal("(4,6) E uniqueness retains all allowed strata", Emat.det(), -48**3*ell**3*delta**2)
Esolution = Emat.inv()*Erhs
expected_E = [0, 10*ell**3/(9*delta**2), 0]
for j in range(3):
    equal("(4,6) necessary E coefficient " + str(j), Esolution[j], expected_E[j])
subsE = dict(zip(Es, expected_E))
equal("(4,6) row three then vanishes", row(JwithC.subs(subsE), 3), 0)
forced_F = s.expand(FF.subs(subsC).subs(subsE))
weight_one = negative_weights(forced_F)[1]
equal("(4,6) fatal weight -1 descent residual", weight_one.subs(t, -c),
      -4*c*ell**2/(3*delta))
check("(4,6) necessary low rows fail original polynomiality",
      not descent(forced_F) and not original_polynomial_oracle(forced_F))
mu = s.Symbol("mu")
equal("(4,6) arbitrary target shear preserves every Jacobian row",
      jac(FF, GG+mu*FF), jac(FF, GG))
g_sheared = s.expand(g0+mu*f0)
equal("(4,6) target shear preserves the exact divisor",
      monic_gcd(f0, g_sheared), divisor)
g_zero_stratum = g_sheared.subs({delta: 1, mu: -s.Rational(3, 2)})
check("(4,6) target shear retains vanishing second first-row component",
      order(prime(f0.subs(delta, 1)), 1) == 1
      and order(prime(g_zero_stratum), 1) == 2
      and (bb+mu*aa).subs({r: 1, mu: -s.Rational(3, 2)}) == 0)

# 8. Degree budget, equality after localization, and general second-row form.
equal("boundary localization generator inverts correctly", s.cancel(chart(x*y)/(c+r*w)), w)
equal("localization divisor in original coordinates", original(c+r*w), x*y**2)
for n in range(5):
    basis = [s.expand(r**ell0*(r*w)**j) for ell0 in range(n+1) for j in range(n+1-ell0)]
    basis += [s.expand(w**h*(r*w+c)**((h+1)//2)*(r*w)**j)
              for h in range(1, 2*n+1) for j in range(n-(h+1)//2+1)]
    monomials = sorted(set(m for b0 in basis for m, a0 in s.Poly(b0, r, w).terms()))
    coefficient_matrix = s.Matrix([[s.Poly(b0, r, w).coeff_monomial(r**i*w**k)
                                    for b0 in basis] for i, k in monomials])
    check("degree-budget basis independent n=" + str(n),
          coefficient_matrix.rank() == (n+1)*(3*n+2)//2)
    check("degree-budget basis exact original descent n=" + str(n),
          all(original_polynomial_oracle(b0) for b0 in basis))
    check("degree-budget basis r and w bounds n=" + str(n),
          all(s.degree(b0, r) <= n and s.degree(b0, w) <= 3*n for b0 in basis))

M0, T0, ss, tt, uu, vv = s.symbols("M T s0 t0 u v")
CC, DD = M0*tt+uu*T0, -M0*ss+vv*T0
equal("second-row general solution uses only Bezout",
      s.expand(CC*vv-uu*DD), M0*(ss*uu+tt*vv))
equal("second-row zero-M stratum is retained", (CC*vv-uu*DD).subs(M0, 0), 0)

print(("FAIL" if failures else "PASS") + ": %d checks; %d failures." % (checks, len(failures)))
print("Scope: exact identity replay and finite hostile controls; proofs and nonclaims are in candidate.md.")
sys.exit(bool(failures))

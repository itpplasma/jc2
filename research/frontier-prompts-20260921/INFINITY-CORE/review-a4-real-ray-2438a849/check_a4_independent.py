#!/usr/bin/env python3
"""Clean-room algebra and local-cap checks for the frozen A4 packet.

This is an independent behavioral oracle.  It derives the identities from
the displayed source polynomials and includes deliberate below-wall and
non-A4 mutations.  It does not inspect repository labels and does not test
the global topology or Keller interface.
"""

import sympy as sp


s, t, z, r, e, h, q = sp.symbols("s t z r e h q")
a = sp.sqrt(sp.Rational(2, 3))
c = sp.Rational(4, 27)
wall = sp.Rational(45, 64)

P = s**4 - s**6
Q0 = (s**9 - sp.Rational(3, 2)*s**7 + sp.Rational(3, 8)*s**5
      + s**3 - sp.Rational(3, 2)*s)
Qe = sp.expand(Q0 + e*(s**3 - 2*s))


def must(condition, message):
    if not condition:
        raise AssertionError(message)


def expected_failure(thunk, message):
    try:
        thunk()
    except (AssertionError, ValueError, sp.PolynomialError):
        return
    raise AssertionError("hostile mutation was accepted: " + message)


# Literal endpoint and finite-birational calibration.
must(sp.simplify(Q0.subs(s, 1)) == -sp.Rational(5, 8), "Q(1)")
must(sp.simplify(Q0.subs(s, a)) == -74*sp.sqrt(6)/243, "Q(a)")
must(sp.diff(Q0, s).subs(s, 0) == -sp.Rational(3, 2), "smooth centre")
must(sp.resultant(P, Q0, s) == 0, "common central image")
must(sp.Poly(sp.gcd(P, Q0), s).monic().as_expr() == s, "finite birational gcd")

# A4 primitive jet, independently formed from P and Q rather than copied
# from the author's checker.
X = sp.expand(P.subs(s, a+h) - c)
Y = sp.expand(Q0.subs(s, a+h) - Q0.subs(s, a))
jet = sp.expand(Y + 13*sp.sqrt(6)*X/48
               - 747*sp.sqrt(6)*X**2/1024)
must(all(jet.coeff(h, k) == 0 for k in range(5)), "A4 jet lower terms")
must(jet.coeff(h, 5) == -sp.Rational(81, 2), "A4 fifth-order coefficient")

# The actual fifth-order endpoint motion.  Put c-x=q^2 and solve the two
# inverse branches h=+/-sqrt(3/8) q+... through order q^5.
branch_coeff = sp.symbols("b2:6")
branches = []
for sign in (1, -1):
    hs = sign*sp.sqrt(sp.Rational(3, 8))*q
    hs += sum(branch_coeff[j-2]*q**j for j in range(2, 6))
    residual = sp.expand(X.subs(h, hs) + q**2)
    solved = {}
    for power, variable in zip(range(3, 7), branch_coeff):
        equation = sp.expand(residual.subs(solved)).coeff(q, power)
        solved[variable] = sp.solve(equation, variable)[0]
    branches.append(sp.expand(hs.subs(solved)))
Ybranches = [sp.series(Y.subs(h, value), q, 0, 6).removeO().expand()
             for value in branches]
common_q2 = 13*sp.sqrt(6)/48
must(all(y.coeff(q, 2) == common_q2 for y in Ybranches),
     "common endpoint displacement")
split = sp.expand(Ybranches[0] - Ybranches[1]).coeff(q, 5)
must(split == -sp.Rational(729, 256)*sp.sqrt(6),
     "nonzero fifth-order endpoint split")

# For the open ray the same two inverse branches have a cubic split.  This
# verifies that the wall is the only order change used by the cap argument.
delta = sp.symbols("delta", nonnegative=True)
Yray = sp.expand((Q0 + delta*(s**3-2*s)).subs(s, a+h)
                 - (Q0 + delta*(s**3-2*s)).subs(s, a))
Yray_branches = [sp.series(Yray.subs(h, value), q, 0, 5).removeO().expand()
                 for value in branches]
must(sp.simplify(Yray_branches[0].coeff(q, 2)
                 - sp.sqrt(6)*(18*delta+13)/48) == 0,
     "ray endpoint displacement")
must(sp.simplify(sp.expand(Yray_branches[0] - Yray_branches[1]).coeff(q, 3)
                 + 9*sp.sqrt(6)*delta/8) == 0,
     "ray cubic endpoint split")

# Corridor separation, using the z^2-z^3=x root relation and exact rational
# substitutions.  This also checks the strict sign on the complete real ray.
v2 = (1+r**2)/(1+r**2+r**4)
m = r**2-r+1
p = r**2+r+1
gm = 5*r**4 - 7*r**3 + 13*r**2 - 7*r + 5
gp = 5*r**4 + 7*r**3 + 13*r**2 + 7*r + 5
H = z**4 - sp.Rational(3, 2)*z**3 + sp.Rational(3, 8)*z**2 + z \
    - sp.Rational(3, 2) + e*(z-2)
dm = sp.expand(H.subs(z, v2) - r*H.subs(z, r**2*v2))
dp = sp.expand(H.subs(z, v2) + r*H.subs(z, r**2*v2))
dm_expected = -(1-r)**3*(8*(1-r)**2*gm + 64*e*m**3)/(64*m**4)
dp_expected = -(1+r)**3*(8*(1+r)**2*gp + 64*e*p**3)/(64*p**4)
must(sp.cancel(dm-dm_expected) == 0, "inner/outer difference")
must(sp.cancel(dp-dp_expected) == 0, "central sum")
must(sp.expand(gm - ((1-r)**2*(5*r**2+3*r+5) + 9*r**2)) == 0,
     "positive gm decomposition")
must(all(value > 0 for value in sp.Poly(gp, r).all_coeffs()), "positive gp")
for rv in (sp.Rational(1, 7), sp.Rational(1, 2), sp.Rational(6, 7)):
    must(dm.subs({e: 0, r: rv}) < 0, "wall strict corridor sign")
    must(dp.subs({e: 0, r: rv}) < 0, "wall sum sign")
    must(dm.subs({e: 2, r: rv}) < 0, "ray strict corridor sign")

# Exact complete finite collision divisor at the wall and the retained
# projective infinity contact.
U = 8*z**4 - 12*z**3 + 3*z**2 + 8*z - 12
V = 225*z**4 + 15*z**3 - 119*z**2 + 279*z + 225
divp = sp.cancel((P.subs(s, t)-P)/(t-s))
divq = sp.cancel((Q0.subs(s, t)-Q0)/(t-s))
res = sp.resultant(divp, divq, t)
must(sp.expand(2**15*res - (3*s**2-2)**4*U.subs(z, s**2)*V.subs(z, s**2)) == 0,
     "collision resultant")
must(sp.discriminant(U, z) != 0 and sp.discriminant(V, z) != 0,
     "squarefree collision factors")
must(sp.resultant(U, V, z) != 0, "disjoint collision factors")

qhat = sp.expand(t**9*Q0.subs(s, 1/t))
xinf = t**3*(-1+t**2)/qhat
zinf = t**9/qhat
normal = sp.series(zinf + xinf**3 + (2*wall+sp.Rational(15, 32))*xinf**5,
                   t, 0, 18).removeO().expand()
must(all(normal.coeff(t, k) == 0 for k in range(17)), "infinity contact")
must(normal.coeff(t, 17) == -sp.Rational(135, 64), "infinity order")

# Hostile mutations: below the wall the strict corridor sign changes, and a
# cubic perturbation destroys the primitive (2,5) endpoint jet.
below = sp.cancel(dm.subs(e, -sp.Rational(1, 64)))
must(below.subs(r, sp.Rational(1, 2)) < 0, "below-wall first sign")
must(below.subs(r, sp.Rational(9, 10)) > 0, "below-wall collision sign")
expected_failure(lambda: must(below.subs(r, sp.Rational(9, 10)) < 0,
                               "mutated sign"), "d=44/64")

mutated_jet = sp.expand(jet + (s**3).subs(s, a+h) - a**3)
expected_failure(lambda: must(all(mutated_jet.coeff(h, k) == 0
                                   for k in range(5)), "mutated jet"),
                 "cubic endpoint perturbation")

print("INDEPENDENT_A4_ORACLE_OK")
print("endpoint branch displacement O(q^2), split coefficient", split)
print("hostile mutations rejected: below-wall sign and non-A4 jet")

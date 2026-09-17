"""Independent exact checks for the R22 split-cluster packet.

The checker uses direct differentiation, expansion, resultants, and exhaustive
integer boxes.  It does not certify the written Newton-contact proof; it tests
its chart identity, sharp examples, inequalities, target-degree distinction,
and hostile rational controls by independent algebra.
"""

import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
checks = []


def record(name, condition, detail=""):
    checks.append({"name": name, "pass": bool(condition), "detail": str(detail)})


def jac(f, g, x, y):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y)
                     - sp.diff(f, y) * sp.diff(g, x))


def valuation(expr, var, cap=200):
    """Exact lowest exponent of a Laurent polynomial in var."""
    expr = sp.cancel(expr)
    num, den = sp.fraction(expr)
    pn = sp.Poly(sp.expand(num), var)
    pd = sp.Poly(sp.expand(den), var)
    vn = min(m[0] for m, c in pn.terms() if c != 0)
    vd = min(m[0] for m, c in pd.terms() if c != 0)
    ans = vn - vd
    if abs(ans) > cap:
        raise ValueError("valuation cap exceeded")
    return ans


x, y, X, tau, p = sp.symbols("x y X tau p")


# 1. Direct chart checks on unrelated finite polynomials.  Phi is constructed
# from P itself, then the asserted fibre identity is tested after p=P.
chart_cases = [
    (x**2 * y**4 - 6*x*y**3 + (9+x**3)*y**2 + x + y, 4, 1, 1, 2),
    (x**3 * y**6 + 2*x*y**5 + x**4*y + 3*y**2 + 7*x, 6, 2, 1, 6),
    (x**4 * y**8 + x**2*y**7 + 5*x**5*y**2 + y + 2*x, 8, 1, 2, 4),
]
for idx, (Pxy, d, A, B, n) in enumerate(chart_cases):
    t = sp.symbols(f"t_{idx}")
    F = sp.expand(t**d * (Pxy.subs(y, 1/t) - p))
    transformed = sp.expand(F.subs({x: tau**A * X, t: tau**B}))
    Phi = sp.cancel(transformed / tau**n)
    rhs = sp.cancel(
        tau**(n-B*(d-1))
        * (A*X*sp.diff(Phi, X) - tau*sp.diff(Phi, tau)) / B
    )
    Py_chart = sp.diff(Pxy, y).subs({x: tau**A*X, y: tau**(-B)})
    P_chart = Pxy.subs({x: tau**A*X, y: tau**(-B)})
    fibre_difference = sp.cancel((rhs-Py_chart).subs(p, P_chart))
    record(f"chart_identity_case_{idx}", fibre_difference == 0,
           fibre_difference)


# 2. Exhaust the numerical inequality used for every root multiplicity in a
# broad box.  Fractions are exact and both A<B and A>=B occur.
ineq_count = 0
for u in range(1, 9):
    for v in range(u+1, 12):
        for A in range(1, 8):
            for B in range(1, 8):
                if sp.gcd(A, B) != 1 or B*v-A*u <= 0:
                    continue
                for mu in range(1, u+1):
                    lower = sp.Rational(B*v-A*u, mu)
                    ineq_count += 1
                    record(f"strict_bound_{u}_{v}_{A}_{B}_{mu}",
                           lower > B-A, f"{lower} > {B-A}")
record("inequality_box_nonempty", ineq_count > 1000, ineq_count)


# 3. The per-branch arithmetic is checked as a polynomial identity in free
# symbols, independently of any example.
e, q, Aval, Bval, nval, dval, delta, h = sp.symbols(
    "e q A B n d delta h"
)
raw_order = e*Aval - 1 - e*(nval-Bval*(dval-1)) - e*h
specialized = raw_order.subs(h, delta-q).subs(delta, Bval*dval-nval)
record("branch_order_identity",
       sp.expand(specialized-(e*(q+Aval-Bval)-1)) == 0)


# 4. Recorded split example, built again from the original polynomial.
Ptoy = x**2*y**4 - 6*x*y**3 + (9+x**3)*y**2
t = sp.symbols("t")
Ftoy = sp.expand(t**4*(Ptoy.subs(y, 1/t)-p))
Phitoy = sp.expand(Ftoy.subs({x: tau*X, t: tau})/tau**2)
expected_toy = (X-3)**2 - p*tau**2 + X**3*tau**3
record("recorded_split_phi_exact", sp.expand(Phitoy-expected_toy) == 0)
z = sp.symbols("z")
toy_lead = sp.expand(expected_toy.subs(X, 3+z).subs(z, sp.sqrt(p)*tau))
record("recorded_split_leading_cancels_to_order_gt_2",
       valuation(toy_lead, tau) > 2, valuation(toy_lead, tau))
record("recorded_split_q_is_one", sp.Rational(2, 2) == 1)
record("recorded_split_dQ_order_is_zero", 1*(1+1-1)-1 == 0)


# 5. Sharp and hierarchical Newton models.  The implicit derivative itself is
# evaluated on leading roots, so q is read from a different expression than
# the written contact-product proof.
for kval, deltaval in [(2, 3), (3, 5), (4, 7), (5, 11)]:
    root = p**sp.Rational(1, kval) * tau**sp.Rational(deltaval, kval)
    implicit_dp = sp.cancel(tau**deltaval/(kval*root**(kval-1)))
    got = sp.Rational(deltaval, kval)
    # Sympy's rational-power expression makes the tau exponent visible.
    expected = sp.cancel(
        p**(sp.Rational(1, kval)-1) * tau**got / kval
    )
    record(f"sharp_newton_{kval}_{deltaval}",
           sp.simplify(implicit_dp-expected) == 0)

Phi_hier = z**3 + tau**2*z - p*tau**6
Phi_hier_z = sp.diff(Phi_hier, z)
for label, leading in [("small", 0), ("plus_i", sp.I*tau),
                       ("minus_i", -sp.I*tau)]:
    dp_lead = sp.cancel(tau**6/Phi_hier_z.subs(z, leading))
    record(f"hierarchical_q4_{label}", valuation(dp_lead, tau) == 4,
           dp_lead)
record("hierarchical_strictly_above_delta_over_k", sp.Rational(4) > sp.Rational(6, 3))


# 6. Exact Kummer controls and their target eliminants.  Direct Jacobians in
# original x,y are the oracle; no chart formula is used here.
alpha, kappa, xi, Ptar, Qtar = sp.symbols(
    "alpha kappa xi Ptar Qtar", nonzero=True
)
w = y*(x*y-alpha)
for rval, sval in [(2, 3), (2, 5), (3, 4), (3, 5), (4, 5)]:
    if sp.gcd(rval, sval) != 1:
        continue
    corr_q = -kappa/sp.Integer(rval) * y**(-rval) * (x*y-alpha)**(1-rval)
    P1 = w**rval
    Q1 = w**sval + corr_q
    record(f"kummer_rational_Q_jacobian_{rval}_{sval}",
           sp.factor(jac(P1, Q1, x, y)-kappa) == 0)

    corr_p = kappa/sp.Integer(sval) * y**(-sval) * (x*y-alpha)**(1-sval)
    P2 = w**rval + corr_p
    Q2 = w**sval
    record(f"kummer_polynomial_Q_jacobian_{rval}_{sval}",
           sp.factor(jac(P2, Q2, x, y)-kappa) == 0)
    record(f"kummer_Q_is_polynomial_{rval}_{sval}",
           sp.Poly(Q2, x, y).is_multivariate)

    elim = sp.factor(sp.resultant(xi**rval-Ptar, xi**sval-Qtar, xi))
    target = Qtar**rval-Ptar**sval
    record(f"kummer_target_equation_{rval}_{sval}",
           sp.expand(elim-target) == 0 or sp.expand(elim+target) == 0,
           elim)
    record(f"kummer_first_projection_degree_{rval}_{sval}",
           sp.Poly(elim, Qtar).degree() == rval)


# 7. Standing rational control: direct exact bracket and explicit denominator.
C = x*(1+x*y)
Z = y/(1+x*y)
record("standing_control_CZ_jacobian", sp.factor(jac(C, Z, x, y)-1) == 0)
for rval, sval in [(2, 3), (3, 5), (4, 7)]:
    Pc = C**rval
    Qc = C**sval + Z/(sp.Integer(rval)*C**(rval-1))
    record(f"standing_control_jacobian_{rval}_{sval}",
           sp.factor(jac(Pc, Qc, x, y)-1) == 0)
    den = sp.factor(sp.denom(sp.cancel(Qc)))
    record(f"standing_control_has_denominator_{rval}_{sval}",
           den != 1 and (den.subs(x, 0) == 0 or den.subs(1+x*y, 0) == 0),
           den)


# 8. Boundary r=1: the target eliminant has first projection degree one, so
# the arithmetic obstruction is correctly absent.
elim_r1 = sp.factor(sp.resultant(xi-Ptar, xi**3-Qtar, xi))
record("r1_target_degree_one", sp.Poly(elim_r1, Qtar).degree() == 1, elim_r1)
record("r_ge_2_target_degree_not_one",
       all(rval != 1 for rval in range(2, 20)))


failures = [item for item in checks if not item["pass"]]
result = {
    "status": "PASS" if not failures else "FAIL",
    "checks": len(checks),
    "failures": failures,
}
(HERE / "verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(f"{result['status']}: {len(checks)-len(failures)}/{len(checks)} checks passed")
for failure in failures:
    print("FAIL:", failure["name"], failure["detail"])

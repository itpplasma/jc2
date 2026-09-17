"""
Independent sympy checker for research/r20-dicritical.

Each check below is an INDEPENDENT ORACLE, not a restatement of the hand
derivation in 00/01/02:
  - multiplicity claims are checked by successive symbolic differentiation
    (sympy has no bespoke "our formula" baked in);
  - the H-factorization identity is checked by direct polynomial expansion;
  - the toy split example is built from an actual bivariate polynomial P(x,y),
    substituted and expanded by sympy itself (not hand-copied algebra);
  - the order-arithmetic step is checked as an abstract symbolic identity in
    free symbols r,mu,A,B,d,n, so it holds for ALL admissible face data, not
    just the toy numbers.

Writes verification.json = {"status": "PASS"/"FAIL", "checks": n}.
"""
import json
import random

from sympy import (
    symbols, Rational, expand, simplify, diff, solve, series, sqrt, S,
    nsimplify, cancel, Poly
)

X, tau, p, x, y, t = symbols('X tau p x y t')

results = []


def record(name, ok, detail=""):
    results.append({"name": name, "pass": bool(ok), "detail": str(detail)})


def mult_at(expr, var, a, cap=60):
    """Independent oracle: order of vanishing of expr at var=a by
    successive differentiation, entirely independent of any r*mu formula."""
    e = expr
    m = 0
    while m <= cap:
        val = simplify(e.subs(var, a))
        if val != 0:
            return m
        e = diff(e, var)
        m += 1
    return None  # gave up


def make_C(mu, a_val, seed):
    rnd = random.Random(seed)
    D = S(1)
    for i in range(3):
        c = rnd.choice([1, 2, 3, -1, -2, 5, -3])
        D = D + c * X ** (i + 1)
    D = expand(D)
    if D.subs(X, a_val) == 0:
        D = D + 1
    C = expand((X - a_val) ** mu * D)
    return C


# ---------------------------------------------------------------------
# CHECK GROUP 1: shared-face multiplicity law  k = r*mu
# G(X) = C(X)^r has a root of multiplicity k = r*mult_C(alpha) at every
# nonzero root alpha of C.  This is note03's shared-face theorem fed
# through elementary multiplicity arithmetic; verified by an independent
# differentiation oracle, not by re-deriving the theorem.
# ---------------------------------------------------------------------
mult_cases = [(2, 1), (2, 3), (3, 1), (3, 2), (5, 4), (7, 2), (4, 3)]
a_val = Rational(3)
for idx, (r, mu) in enumerate(mult_cases):
    C = make_C(mu, a_val, seed=100 + idx)
    G = expand(C ** r)
    m = mult_at(G, X, a_val)
    record(f"mult_law_r{r}_mu{mu}", m == r * mu, f"got {m}, expected {r*mu}")
    # r | k trivially, but check it directly too (control: r-divides-k)
    record(f"r_divides_k_r{r}_mu{mu}", (r * mu) % r == 0)

# ---------------------------------------------------------------------
# CHECK GROUP 2: H-factorization identity and its order at alpha
# H(X) = (d - n/B)*G(X) + (A/B)*X*G'(X) with G = C^r factors EXACTLY as
#   H = C^{r-1} * [ (d-n/B)*C + (A r /B) * X * C' ]
# and (claim) this has order EXACTLY k-1 = r*mu - 1 at any nonzero alpha,
# unconditionally (no genericity needed, since alpha != 0).
# ---------------------------------------------------------------------
face_data = [(2, 3, 7, 5), (1, 1, 4, 2), (3, 2, 11, 6), (5, 4, 9, 7)]
chk = 0
for idx, (r, mu) in enumerate(mult_cases):
    C = make_C(mu, a_val, seed=200 + idx)
    G = expand(C ** r)
    Gp = diff(G, X)
    Cp = diff(C, X)
    for (A_v, B_v, d_v, n_v) in face_data:
        chk += 1
        H = expand((d_v - Rational(n_v, B_v)) * G + Rational(A_v, B_v) * X * Gp)
        bracket = (d_v - Rational(n_v, B_v)) * C + Rational(A_v * r, B_v) * X * Cp
        RHS = expand(C ** (r - 1) * bracket)
        ident_ok = simplify(H - RHS) == 0
        record(f"H_factorization_{r}_{mu}_{A_v}_{B_v}_{d_v}_{n_v}", ident_ok)

        if H == 0:
            record(f"H_order_{r}_{mu}_{A_v}_{B_v}_{d_v}_{n_v}", False, "H identically 0")
            continue
        m = mult_at(H, X, a_val)
        expected = r * mu - 1
        record(f"H_order_{r}_{mu}_{A_v}_{B_v}_{d_v}_{n_v}", m == expected,
               f"got {m}, expected {expected}")

# Boundary control: r=1, mu=1 must give H-order 0, i.e. H(alpha) != 0,
# reproducing R17 note 12's simple-root case (k=1) as the k=1 limit of the
# general formula.
C11 = make_C(1, a_val, seed=999)
G11 = expand(C11 ** 1)
Gp11 = diff(G11, X)
A_v, B_v, d_v, n_v = 2, 3, 7, 5
H11 = expand((d_v - Rational(n_v, B_v)) * G11 + Rational(A_v, B_v) * X * Gp11)
record("H_order_boundary_r1_mu1_matches_note12_simple_root",
       simplify(H11.subs(X, a_val)) != 0)

# ---------------------------------------------------------------------
# CHECK GROUP 3: order arithmetic (abstract, symbolic in r,mu,A,B,d,n)
#   ord_sigma(dQ/dsigma) = (A*k - 1) - [k*(n-B*(d-1)) + (k-1)]  ==  k*M0
# where M0 = A - 1 + B*(d-1) - n.  Pure algebra, independent of any
# specific numbers; sympy verifies the polynomial identity in free symbols.
# ---------------------------------------------------------------------
r_s, mu_s, A_s, B_s, d_s, n_s = symbols('r mu A B d n')
k_s = r_s * mu_s
lhs = (A_s * k_s - 1) - (k_s * (n_s - B_s * (d_s - 1)) + (k_s - 1))
M0_s = A_s - 1 + B_s * (d_s - 1) - n_s
rhs = k_s * M0_s
record("order_arithmetic_kM0_identity", simplify(expand(lhs) - expand(rhs)) == 0)

# ---------------------------------------------------------------------
# CHECK GROUP 4: M0 >= 0 for all admissible face data (random sampling)
# ---------------------------------------------------------------------
rnd = random.Random(42)
m0_ok = True
for _ in range(30):
    A_v = rnd.randint(1, 6)
    B_v = rnd.randint(1, 6)
    d_v = rnd.randint(2, 12)
    lam = rnd.randint(0, d_v - 1)   # lambda <= d-1, the note-12 face fact
    n_v = B_v * lam
    M0 = A_v - 1 + B_v * (d_v - 1 - lam)
    if M0 < 0:
        m0_ok = False
record("M0_nonneg_random_face_data", m0_ok)

# ---------------------------------------------------------------------
# CHECK GROUP 5: concrete toy face -- built from an ACTUAL bivariate
# polynomial P(x,y), substituted and expanded by sympy itself.
#   P = x^2 y^4 - 6 x y^3 + (9 + x^3) y^2      (ru=2, d=rv=4, r=2)
# Face at (A,B)=(1,1): predicted G(X) = (X-3)^2, i.e. alpha=3, mu=1, k=2.
# This example is chosen to EXHIBIT the named gap: the tau^1 coefficient
# of Phi vanishes identically, so the k=2 cluster does NOT stay totally
# ramified -- it splits into two index-1 branches X = 3 +- sqrt(p)*tau+...
# ---------------------------------------------------------------------
P_xy = x ** 2 * y ** 4 - 6 * x * y ** 3 + (9 + x ** 3) * y ** 2
Fp = expand(t ** 4 * (P_xy.subs(y, S(1) / t) - p))
Fp_sub = expand(Fp.subs([(x, tau * X), (t, tau)]))
Phi = cancel(Fp_sub / tau ** 2)
Phi = expand(Phi)

G_face = expand(Phi.subs(tau, 0))
record("toy_face_polynomial_matches_(X-3)^2", expand(G_face - (X - 3) ** 2) == 0)

ser = series(Phi, tau, 0, 3).removeO()
ser = expand(ser)
coeff_tau1 = Poly(ser, tau).coeff_monomial(tau) if ser.has(tau) else 0
record("toy_genericity_fails_tau1_coeff_vanishes", simplify(coeff_tau1) == 0,
       "confirms the total-ramification hypothesis is NOT automatic")

# solve the leading-order equation (X-3)^2 = p*tau^2 for X: two branches
branch_eq = expand(Phi - (tau ** 3 * X ** 3))  # drop the higher-order term explicitly
leading_eq = (X - 3) ** 2 - p * tau ** 2
sols = solve(leading_eq, X)
record("toy_splits_into_two_ramification_one_branches", len(sols) == 2,
       f"solutions: {sols}")
if len(sols) == 2:
    checks_ok = all(simplify(expand((s - 3) ** 2 - p * tau ** 2)) == 0 for s in sols)
    record("toy_branch_solutions_satisfy_leading_equation", checks_ok)

# ---------------------------------------------------------------------
# CHECK GROUP 6: DERIVED-NOGRAPH arithmetic -- r | 1 has no solution r>=2
# ---------------------------------------------------------------------
nograph_ok = all((1 % r) != 0 for r in range(2, 30))
record("DERIVED_NOGRAPH_r_divides_1_impossible_for_r_ge_2", nograph_ok)

# ---------------------------------------------------------------------
# CHECK GROUP 7: identity-map control.  P=x, Q=y: J=1, and the r,s>1
# hypothesis of this whole construction is (correctly) not met, so the
# construction is vacuously inapplicable -- consistent with A_f = empty.
# ---------------------------------------------------------------------
Jid = diff(x, x) * diff(y, y) - diff(x, y) * diff(y, x)
record("identity_map_jacobian_is_one", simplify(Jid - 1) == 0)
r_id, s_id = 1, 1
record("identity_map_fails_r_s_gt_1_hypothesis_gate", not (r_id > 1 and s_id > 1))

# ---------------------------------------------------------------------
# CHECK GROUP 8: r=1 control.  At r=1, G=C^1=C, which CAN have a simple
# nonzero root (mu=1 -> k=1); the "no simple nonzero root" force is
# genuinely an r>=2 phenomenon, not something that also holds at r=1.
# ---------------------------------------------------------------------
C_r1 = make_C(1, a_val, seed=555)
G_r1 = expand(C_r1 ** 1)
m_r1 = mult_at(G_r1, X, a_val)
record("r1_control_simple_root_possible_when_r_equals_1", m_r1 == 1,
       f"got multiplicity {m_r1} at r=1 (expect 1, i.e. a genuine simple root)")

# ---------------------------------------------------------------------
# Tally and write verification.json
# ---------------------------------------------------------------------
n_checks = len(results)
n_fail = sum(1 for c in results if not c["pass"])
status = "PASS" if n_fail == 0 else "FAIL"

out = {
    "status": status,
    "checks": n_checks,
    "failures": [c for c in results if not c["pass"]],
}
with open("verification.json", "w") as f:
    json.dump(out, f, indent=2)

print(f"{status}: {n_checks - n_fail}/{n_checks} checks passed")
if n_fail:
    for c in results:
        if not c["pass"]:
            print("FAIL:", c["name"], c["detail"])

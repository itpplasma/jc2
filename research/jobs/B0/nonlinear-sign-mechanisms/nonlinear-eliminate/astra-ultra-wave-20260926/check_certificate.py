#!/usr/bin/env python3
"""Exact replay for the quadratic/odd elimination packet; no solver search."""
import hashlib
import json
import subprocess
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
x, y, z, d, w, c = s.symbols("x y z d w c")
mu, lam, nu = s.symbols("mu lam nu")


def jac(p, q):
    return s.cancel(s.diff(p, x) * s.diff(q, y)
                    - s.diff(p, y) * s.diff(q, x))


def is_zero(value):
    return s.cancel(s.expand(value)) == 0


checks = {}
# Independent coefficient oracle: differentiate the original, unrestricted
# quadratic/cubic pair, without the completed-square coordinate change.
a, b, cc, dd, e, f, g = [s.Function(n)(x) for n in
                         ("a", "b", "c", "d", "e", "f", "g")]
p = a * y**2 + b * y + cc
q = dd * y**3 + e * y**2 + f * y + g
raw = s.Poly(s.expand(jac(p, q)), y)
expected = {
    4: 3*s.diff(a, x)*dd - 2*a*s.diff(dd, x),
    3: 2*s.diff(a, x)*e + 3*s.diff(b, x)*dd
       - 2*a*s.diff(e, x) - b*s.diff(dd, x),
    2: s.diff(a, x)*f + 2*s.diff(b, x)*e + 3*s.diff(cc, x)*dd
       - 2*a*s.diff(f, x) - b*s.diff(e, x),
    1: s.diff(b, x)*f + 2*s.diff(cc, x)*e
       - 2*a*s.diff(g, x) - b*s.diff(f, x),
    0: s.diff(cc, x)*f - b*s.diff(g, x),
}
checks["five_original_y_rows"] = all(
    is_zero(raw.nth(k) - value) for k, value in expected.items())

# Check their full rational normal form by independent differentiation in x,y.
h = s.Function("h")(x)
ww = b/(2*h)
zz = h*y + ww
D = cc - ww**2
pn = zz**2 + D
qn = zz**3 + (s.Rational(3, 2)*D + mu)*zz + lam*pn + nu
checks["cubic_full_jacobian"] = is_zero(
    jac(pn, qn) - h*s.diff(D, x)*(s.Rational(3, 2)*D + mu))
checks["cubic_constant_coefficient"] = is_zero(
    qn.subs(y, 0) - (-ww**3/2 + (s.Rational(3, 2)*cc + mu)*ww
                    + lam*cc + nu))

# Finite replay of the n-symbolic recurrence proved in result.md. These
# samples do not prove the uniform statement; the recurrence does.
replays = []
for n in range(1, 13):
    rn = sum(s.binomial(s.Rational(2*n+1, 2), j)*d**j*z**(2*n+1-2*j)
             for j in range(n+1))
    cn = s.binomial(s.Rational(2*n+1, 2), n)
    sn = (-1)**n*s.binomial(s.Rational(2*n-1, 2), n)
    recurrence = is_zero(s.diff(rn, z) - 2*z*s.diff(rn, d) - cn*d**n)
    pole = s.Poly(s.expand(rn.subs({z: w, d: c-w**2})), w).LC()
    replays.append({"n": n, "recurrence": recurrence,
                    "pole_leading_coefficient": str(pole),
                    "pole_formula": bool(pole == sn and sn != 0)})
checks["recurrence_replay_1_to_12"] = all(r["recurrence"] for r in replays)
checks["pole_replay_1_to_12"] = all(r["pole_formula"] for r in replays)

# Positive polynomial control outside the forbidden odd-degree scope.
p_positive, q_positive = x+y**2, x+y**2+y
checks["polynomial_positive_control"] = jac(p_positive, q_positive) == 1

# Exact rational Keller control with a repeated-root h: residue-only
# obstruction is insufficient here, and removing the pole destroys J!=0.
p_rational = x**10*y**2 + x**4*y
q_rational = (x**15*y**3 + s.Rational(3, 2)*x**9*y**2
              + s.Rational(3, 8)*x**3*y - 1/(16*x**3))
kappa = s.Rational(-3, 16)
checks["rational_positive_control"] = jac(p_rational, q_rational) == kappa
q_truncated = q_rational + 1/(16*x**3)
checks["polynomial_truncation_negative_control"] = (
    jac(p_rational, q_truncated) == s.Rational(3, 8)*x**6*y)
checks["rational_exactness_repeated_root"] = (
    s.diff(-1/(4*x**4), x) == 1/x**5)

# Deliberate mutation of the recurrence coefficient 3/2 -> 1.
r_mutated = z**3+d*z
checks["mutation_detected"] = not is_zero(
    s.diff(r_mutated, z)-2*z*s.diff(r_mutated, d)-s.Rational(3, 2)*d)

# Full source-factor identity and its quotient term on the rational control.
# This does not turn that control into a polynomial A^2 source.
T = s.cancel(q_rational**2 - p_rational**3)
checks["whole_source_T_identity"] = is_zero(jac(p_rational, T)-2*kappa*q_rational)

receipt = {
    "field": "Q for executable examples; C for theorem",
    "sympy_version": s.__version__,
    "variable_order": ["y", "x"],
    "runtime_base_commit": subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": checks,
    "rational_control_jacobian": str(jac(p_rational, q_rational)),
    "truncated_control_jacobian": str(jac(p_rational, q_truncated)),
    "recurrence_replays": replays,
    "all_passed": all(checks.values()),
}
(HERE / "receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps({"all_passed": receipt["all_passed"],
                  "checks": len(checks), "receipt": str(HERE/"receipt.json")},
                 indent=2))
assert receipt["all_passed"], checks

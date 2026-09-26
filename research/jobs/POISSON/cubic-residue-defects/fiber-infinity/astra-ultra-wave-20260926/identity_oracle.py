"""Exact finite identity checks; the all-parameter proof is in result.md."""
import json
from pathlib import Path

import sympy as s

q, w, X, Z, u, z, t = s.symbols("q w X Z u z t")
lam, v, a, b, c0, c1, c2, e0, e1, e2, e3 = s.symbols(
    "lambda v a b c0 c1 c2 e0 e1 e2 e3"
)
A = w - v
B = a*w + b
C = c2*w**2 + c1*w + c0
E = e3*w**3 + e2*w**2 + e1*w + e0
H = lam*w**3*(w - 1)
F = H/q**2 + q**3*A**3 + q**2*A**2*B + q*A*C + E
K = X**5 + B*X**4 + C*X**3 + (E-t)*X**2 + H*A**2

def zero(expr):
    return s.cancel(expr) == 0

checks = {}
checks["source_identity"] = zero(K.subs(X, q*A) - q**2*A**2*(F-t))
checks["time_adapter_chain_rule"] = zero(
    A*s.diff(K, X).subs(X, q*A)
    - q**2*A**2*s.diff(F, q) - 2*q*A**2*(F-t)
)

# Homogenize by substitution independently of the displayed local formula.
Kh = s.Poly(s.cancel(Z**6*K.subs({X: X/Z, w: w/Z})), X, w, Z).as_expr()
L = Kh.subs({X: 1, w: u, Z: z})
checks["only_projective_infinity"] = zero(Kh.subs(Z, 0) - lam*w**6)
checks["infinity_smooth"] = zero(s.diff(L, z).subs({u: 0, z: 0}) - 1)
checks["infinity_initial_term"] = zero(L.subs(z, 0) - lam*u**6)
expected = z*(1+a*u+b*z+c2*u**2+c1*u*z+c0*z**2
              +e3*u**3+e2*u**2*z+e1*u*z**2+(e0-t)*z**3)
expected += lam*u**3*(u-z)*(u-v*z)**2
checks["homogeneous_chart_identity"] = zero(L - expected)

# The q-infinity cubic stays squarefree for transcendental t even when
# coefficient degrees drop. Its discriminant has leading coefficient -27.
pv = X**3 + B.subs(w, v)*X**2 + C.subs(w, v)*X + E.subs(w, v)-t
discriminant = s.Poly(s.discriminant(pv, X), t)
checks["three_distinct_q_infinity_points"] = (
    discriminant.degree() == 2 and discriminant.LC() == -27
)

# Positive behavioral control for the sign and Hamiltonian convention.
Fc, Gc = q, w/q**2
checks["positive_rational_mate_control"] = zero(
    q**2*(s.diff(Fc, q)*s.diff(Gc, w)-s.diff(Fc, w)*s.diff(Gc, q))-1
)

# Deliberately corrupt the cleared negative term: this must be rejected.
K_mutated = K - H*A**2 + H*A
checks["mutated_source_identity_rejected"] = not zero(
    K_mutated.subs(X, q*A) - q**2*A**2*(F-t)
)

result = {
    "arithmetic": "exact symbolic rational functions over Q(parameters)",
    "checks": checks,
    "all_passed": all(checks.values()),
    "scope": "finite algebraic identities; not a substitute for curve proof",
}
out = Path(__file__).with_name("oracle-results.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
assert result["all_passed"]

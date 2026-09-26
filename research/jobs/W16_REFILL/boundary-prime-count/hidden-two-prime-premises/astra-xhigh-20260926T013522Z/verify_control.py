"""Exact cubic-map oracle; no hypothetical Keller source is constructed."""
import json
import sympy as s

u, t, v, T = s.symbols("u t v T")
outputs = s.Matrix([u, t**3 + u*t])
jacobian = s.expand(outputs.jacobian([u, t]).det())
boundary = s.Matrix([-3*t**2, -2*t**3])
branch = 4*u**3 + 27*v**2
discriminant = s.discriminant(T**3 + u*T - v, T)
assert jacobian == u + 3*t**2
assert s.expand(outputs.subs(u, -3*t**2)[1]) == boundary[1]
assert s.expand(branch.subs({u: boundary[0], v: boundary[1]})) == 0
assert discriminant == -branch
assert s.gcd(branch, s.diff(branch, v)) == 1
assert s.factor_list(branch)[1] == [(branch, 1)]
assert boundary.diff(t).subs(t, 0) == s.zeros(2, 1)

# Positive control: identity is Keller. Mutation: the full cubic map is not.
assert s.Matrix([u, t]).jacobian([u, t]).det() == 1
assert not jacobian.is_number

print(json.dumps({
    "field": "QQ, hence characteristic-zero identity over CC",
    "finite_map": [str(f) for f in outputs],
    "monic_equation": str(T**3 + u*T - v),
    "jacobian": str(jacobian),
    "boundary_parameterization": [str(f) for f in boundary],
    "branch_equation": str(branch),
    "discriminant": str(discriminant),
    "branch_squarefree": True,
    "boundary_tangent_zero_at_origin": True,
    "retained_open_ring": "CC[u,t,1/(u+3*t**2)]",
    "missing_Keller_hypothesis": "retained open is not A2: u+3*t**2 is a nonconstant unit",
    "scope": "exact finite-map control; not a Keller map or a universal proof",
}, indent=2))

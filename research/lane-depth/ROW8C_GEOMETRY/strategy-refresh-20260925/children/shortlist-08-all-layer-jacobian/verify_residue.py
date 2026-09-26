#!/usr/bin/env python3
"""Exact QQ check that the shortlist-01 control fails the R coefficient."""
import importlib.util
from pathlib import Path
import sympy as sp

here = Path(__file__).resolve().parent
control_path = here.parent / "shortlist-01-signed-factor" / "verify_control.py"
spec = importlib.util.spec_from_file_location("signed_factor_control", control_path)
control = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(control)

x, y = control.x, control.y
P, Q = sp.Poly(control.P, x, y), sp.Poly(control.Q, x, y)

def source_coefficients(poly):
    """Map x^i y^j to t^k D^m, with k=-2i+3j and m=i-j."""
    out = {}
    for (i, j), coefficient in poly.terms():
        key = (-2 * i + 3 * j, i - j)
        out[key] = out.get(key, 0) + coefficient
    return out

def residue_value(p_expr, q_expr):
    p, q = source_coefficients(sp.Poly(p_expr, x, y)), source_coefficients(sp.Poly(q_expr, x, y))
    return sum(m * coefficient * q.get((1 - k, -m), 0)
               for (k, m), coefficient in p.items())

residue = residue_value(control.P, control.Q)
assert residue == 0
J = sp.diff(control.P, x) * sp.diff(control.Q, y) - sp.diff(control.P, y) * sp.diff(control.Q, x)
assert J.subs({x: 0, y: 0}) == 0
assert residue_value(x, y) == 1  # Positive Keller control.
assert residue_value(x, 2 * y) == 2  # Mutated determinant and matching residue.
print(f"shortlist-01 R left side: {residue}; exact-J demand: 1")
print(f"J(P,Q)(0,0): {J.subs({x: 0, y: 0})}")
print("positive Keller control: 1; determinant-2 mutation: 2")

#!/usr/bin/env python3
"""Exact spot checks for the flagwise vanishing of polynomial 2-form residues.

The theorem in result.md is general and proved by exactness, not this finite test.
Run with the repository .venv's Python (SymPy required).
"""
import sympy as sp

t, z = sp.symbols("t z")


def jac(u, v):
    return sp.diff(u, t) * sp.diff(v, z) - sp.diff(u, z) * sp.diff(v, t)


def double_residue(expr):
    """Coefficient of t^-1 z^-1 for the Laurent polynomials below."""
    return sp.expand(expr).coeff(t, -1).coeff(z, -1)


count = 0
for x, y in [(1 / t, t * z), (t, t * z)]:
    J = sp.cancel(jac(x, y))
    for a in range(6):
        for b in range(6):
            g = sp.expand(x**a * y**b)
            omega = sp.cancel(g * J)
            assert double_residue(omega) == 0, (x, y, a, b, omega)
            count += 1

x, y = 1 / t, t * z
J = sp.cancel(jac(x, y))
assert J == -1 / t
omega = sp.expand(sp.cancel((1 + x**2 * y) * J))
assert omega == -1 / t - z / t**2
assert omega.coeff(t, -1) == -1  # Nonzero first residue, zero double residue.
assert double_residue(omega) == 0
logomega = sp.cancel(J / (x * y))
assert logomega == -1 / (t * z)
assert double_residue(logomega) == -1
print(f"PASS: {count} exact polynomial-form cases, first residue, and nonzero log control.")

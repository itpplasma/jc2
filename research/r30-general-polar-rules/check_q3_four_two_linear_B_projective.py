#!/usr/bin/env python3
"""Scoped exact replay for the q=3 [4,2] linear-first-band boundary.

The first packet band is treated homogeneously as ``beta*t + gamma*t**2``
at the separate double root.  The boundary ``gamma=0, beta=p != 0`` is
entered directly, so its second zero is the projective point at infinity;
no finite ``j`` or ``u=1/j`` coordinate is used.  The checker keeps the
absolute fourfold-root position ``a`` in the packet tails, derives the
smooth double-root polar contact coefficients, and asks characteristic-zero
msolve to exclude the legal system needed for contact at least ten.

This is an exact computation at a fixed literal packet-13 chart.  It is not
an unrestricted JC2 proof and does not assert the source-to-chart bridge.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import sympy as sp


# Freeze identity for this candidate evidence.  The checker is deliberately
# self-contained; the base pin records the repository state whose packet
# conventions were inspected when this file was written.
BASE_COMMIT = "79b835006a41c0613f0ae6d34963074d51b62ae2"
MSOLVE_TIMEOUT_SECONDS = 60


# ---------------------------------------------------------------------------
# Position-honest literal packet-13 source and projective degree drop.
# ---------------------------------------------------------------------------
U, t, s = sp.symbols("U t s")
a, p = sp.symbols("a p")
C0, C1, C2, D0 = sp.symbols("C0 C1 C2 D0")
beta, gamma = sp.symbols("beta gamma")
c0g, c1g, c2g, d0g = sp.symbols("c0g c1g c2g d0g")

# The fourfold root is U=a and the separate double root is U=c=a+1.  The
# nonzero separation is normalized to one; the absolute value a is retained.
c = a + 1
A_global = sp.expand((U - a) ** 4 * (U - c) ** 2)
a0, a1, a2, a3, a4, a5 = [
    sp.Poly(A_global, U).coeff_monomial(U**j) for j in range(6)
]

# Homogeneous first-band coordinates at t=U-c.  For gamma != 0 the second
# zero is t=-beta/gamma; [beta:gamma]=[1:0] is that zero at infinity.
B_homogeneous = sp.expand(beta * (U - c) + gamma * (U - c) ** 2)
B_boundary = sp.expand(B_homogeneous.subs({beta: p, gamma: 0}))
assert sp.factor(B_boundary - p * (U - c)) == 0

# Literal packet-13 coefficient relations in the global source coordinate.
# The local C-jets below are only an invertible triangular reparameterization
# of c0g,c1g,c2g; no translation of the source family is made.
C_global_template = sp.expand(
    c0g + c1g * U + c2g * U**2 - 2 * a4 * U**3 - 2 * a5 * U**4 - 2 * U**5
)
E_global_template = sp.expand(
    U**4 + a5 * U**3 + a4 * U**2 - (c2g + a3) * U - (c1g + a2)
)
D_global_template = sp.expand(d0g - gamma * U)

C_jets_global = [
    sp.expand(C_global_template.subs(U, c)),
    sp.expand(sp.diff(C_global_template, U).subs(U, c)),
    sp.expand(sp.diff(C_global_template, U, 2).subs(U, c) / 2),
]
C_global_solution = sp.solve(
    [C_jets_global[i] - [C0, C1, C2][i] for i in range(3)],
    [c0g, c1g, c2g],
    dict=True,
)[0]
C_global = sp.expand(C_global_template.subs(C_global_solution))
E_global = sp.expand(E_global_template.subs(C_global_solution))

# Enter the local polar coordinate t only after the global packet relations
# have been imposed.  This is a direct local-polar calculation, not a finite
# chart limit of the quadratic band.
A = sp.expand(A_global.subs(U, t + c))
B = sp.expand(B_boundary.subs(U, t + c))
C = sp.expand(C_global.subs(U, t + c))
D = sp.expand(D_global_template.subs({gamma: 0, d0g: D0}).subs(U, t + c))
E = sp.expand(E_global.subs(U, t + c))

C_expected = sp.expand(
    C0
    + C1 * t
    + C2 * t**2
    + (-2 * a**2 + 4 * a - 6) * t**3
    + (2 * a - 6) * t**4
    - 2 * t**5
)
E_expected = sp.expand(
    (-C1 + C2 * a + C2 + a**4 + 4 * a**3 + 2)
    + (-C2 - 2 * a**3 - 2 * a**2 + 2 * a - 2) * t
    + (3 * a**2 - 2 * a + 1) * t**2
    + (-2 * a + 2) * t**3
    + t**4
)
assert sp.factor(A - t**2 * (t + 1) ** 4) == 0
assert sp.factor(B - p * t) == 0
assert sp.factor(C - C_expected) == 0
assert sp.factor(D - D0) == 0
assert sp.factor(E - E_expected) == 0

# In the degree-drop chart b2=gamma=0 and the global coefficient b1 is p.
# Thus the literal packet leakage scalar is lambda=p+D0.
assert sp.factor(sp.Poly(B_boundary, U).coeff_monomial(U) - p) == 0
assert sp.factor(D_global_template.subs({gamma: 0, d0g: D0}) - D0) == 0

Psi = sp.expand(A + s * B + s**2 * C + s**3 * D + s**4 * E)
F = sp.expand(sp.diff(Psi, t))
G = sp.expand(4 * Psi - s * sp.diff(Psi, s))
assert sp.diff(F, t).subs({s: 0, t: 0}) == 2
assert sp.factor(B.subs(t, -1) + p) == 0


# ---------------------------------------------------------------------------
# Exact implicit graph and local contact coefficients.
# ---------------------------------------------------------------------------
def coeff_lists(expr: sp.Expr):
    poly = sp.Poly(sp.expand(expr), s)
    return [
        sp.Poly(poly.coeff_monomial(s**i), t, domain="EX")
        for i in range(poly.degree() + 1)
    ]


def conv(left, right, order):
    out = [sp.S.Zero] * (order + 1)
    for i, left_value in enumerate(left):
        if left_value == 0:
            continue
        for j, right_value in enumerate(right):
            if i + j > order:
                break
            if right_value != 0:
                out[i + j] += left_value * right_value
    return out


def powers(series, exponent, order):
    out = [sp.S.One] + [sp.S.Zero] * order
    for _ in range(exponent):
        out = conv(out, series, order)
    return out


def compose(poly, series, order):
    out = [sp.S.Zero] * (order + 1)
    for (power,), coefficient in poly.terms():
        pp = powers(series, power, order)
        for i in range(order + 1):
            out[i] += coefficient * pp[i]
    return out


def total(polys, series, order):
    return sp.expand(
        sum(
            compose(poly, series, order - i)[order - i]
            for i, poly in enumerate(polys)
            if i <= order
        )
    )


# F_t(0,0)=2, so the graph t=t(s) is unique.  Nine orders suffice to bound
# the contact: if g5,...,g9 do not all vanish, then I_c <= 9.
f_coeffs = coeff_lists(F)
branch = [sp.S.Zero]
for order in range(1, 10):
    coefficient = sp.Symbol(f"hensel_t_{order}")
    branch.append(coefficient)
    residual = total(f_coeffs, branch, order)
    linear = sp.expand(residual).coeff(coefficient)
    constant = sp.expand(residual).subs(coefficient, 0)
    assert sp.factor(linear - 2) == 0
    branch[order] = sp.cancel(-constant / linear)

g_coeffs = coeff_lists(G)
g = {order: sp.factor(total(g_coeffs, branch, order)) for order in range(1, 10)}
assert g[1] == 0
assert sp.factor(g[2] - (4 * C0 - p**2) / 2) == 0
assert sp.factor(g[3] - (2 * D0 - C1 * p - p**3) / 2) == 0
assert g[4] == 0

# I_c >= 5 forces these two low coefficients to vanish.  The legal chart has
# p != 0 and lambda != 0, with lambda=p*(C1+p^2+2)/2 after this substitution.
forced = {C0: p**2 / 4, D0: (C1 * p + p**3) / 2}
g_forced = {order: sp.factor(g[order].subs(forced)) for order in range(5, 10)}
leakage = sp.factor(p + forced[D0])
L = C1 + p**2 + 2
assert sp.factor(leakage - p * L / 2) == 0


def primitive_poly(expr: sp.Expr, variables):
    numerator, denominator = sp.fraction(sp.cancel(expr))
    # The recurrence has only nonzero rational constants in its denominators.
    assert denominator.free_symbols.isdisjoint(set(variables))
    poly = sp.Poly(sp.expand(numerator), *variables, domain=sp.QQ)
    _, primitive = poly.primitive()
    return sp.factor(primitive.as_expr())


contact_variables = (a, p, C1, C2)
contact_equations = {
    order: primitive_poly(g_forced[order], contact_variables)
    for order in range(5, 10)
}

# Independent structural fingerprints make the direct equations auditable
# without importing a precomputed list from the finite-j chart.
assert [
    (sp.Poly(contact_equations[order], *contact_variables).total_degree(),
     len(sp.Poly(contact_equations[order], *contact_variables).terms()))
    for order in range(5, 10)
] == [(5, 13), (6, 24), (7, 35), (8, 71), (9, 88)]


def msolve_no_solution(variables, equations):
    """Replay a saturated exact system and require msolve's ``[-1]`` marker."""
    msolve = shutil.which("msolve")
    if msolve is None:
        raise RuntimeError("msolve is required for this scoped characteristic-zero replay")
    payload = (
        ",".join(str(variable) for variable in variables)
        + "\n0\n"
        + ",\n".join(str(sp.expand(eq)).replace("**", "^") for eq in equations)
        + "\n"
    )
    with tempfile.TemporaryDirectory(prefix="jc2_linear_B_projective_") as temporary:
        input_path = Path(temporary) / "linear_B.ms"
        output_path = Path(temporary) / "linear_B.out"
        input_path.write_text(payload)
        completed = subprocess.run(
            [msolve, "-f", str(input_path), "-o", str(output_path), "-v", "0"],
            text=True,
            capture_output=True,
            timeout=MSOLVE_TIMEOUT_SECONDS,
            check=False,
        )
        if completed.returncode != 0:
            raise AssertionError(
                "msolve failed with exit "
                f"{completed.returncode}:\n{completed.stdout}\n{completed.stderr}"
            )
        result = output_path.read_text().strip()
    if not re.fullmatch(r"\[-1\]:?", result):
        raise AssertionError(f"expected exact [-1], got {result!r}")
    return result


# Saturation by z*p*L-1 records p!=0 and lambda!=0 without dividing either
# factor.  This is the complete direct local system; no rank split or finite
# second-zero chart is needed.
z = sp.symbols("z")
legal_inverse = sp.expand(z * p * L - 1)
result = msolve_no_solution(
    (a, p, C1, C2, z),
    [contact_equations[order] for order in range(5, 10)] + [legal_inverse],
)


if __name__ == "__main__":
    print("PASS R30 candidate [4,2] linear-B projective degree-drop chart")
    print("base commit:", BASE_COMMIT)
    print("homogeneous band: beta*t + gamma*t^2; boundary gamma=0, beta=p!=0")
    print("forced contacts: C0=p^2/4, D0=(C1*p+p^3)/2, lambda=p*(C1+p^2+2)/2")
    print("direct legal system g5=...=g9=0:", result)
    print("bound: I_c<=9, I_a=3, total opposite-face contact<=12<24")
    print("scope: literal q=3, ell=0, r=2 packet-13 [4,2] chart; b2=0 only")

#!/usr/bin/env python3
"""Exact scoped replay of the q=3 [4,2] linear-B degree-drop chart.

This checker stays in the literal packet-13 source.  It takes the coefficient
of the quadratic term of the first band to be zero directly, so the second
projective zero is at infinity; no ``u=1/j`` coordinate is introduced.  It
reconstructs the smooth double-root polar graph through contact nine, splits
the ``C2`` pivot rank drop, and asks msolve for exact characteristic-zero
emptiness on each legal locus.  This is not a JC2 proof.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp


# ---------------------------------------------------------------------------
# Literal position-honest packet-13 source and direct degree-drop chart.
# ---------------------------------------------------------------------------
U, t, s = sp.symbols("U t s")
a, p = sp.symbols("a p")
C0, C1, C2, D0 = sp.symbols("C0 C1 C2 D0")
c0g, c1g, c2g, d0g = sp.symbols("c0g c1g c2g d0g")
beta, gamma = sp.symbols("beta gamma")

# The fourfold root is U=a and the distinct double root is U=a+1.  The
# absolute position a is retained throughout; only the nonzero separation is
# normalized to one.
c = a + 1
A_global = sp.expand((U - a) ** 4 * (U - c) ** 2)
a_coeff = list(reversed(sp.Poly(A_global, U).all_coeffs()))[:6]
a0, a1, a2, a3, a4, a5 = a_coeff

# In a local coordinate t=U-c, a degree-at-most-two band with a zero at the
# double root is beta*t + gamma*t^2.  gamma != 0 is the finite second-zero
# chart; gamma=0 is the projective second zero at infinity.  We specialize
# beta=p, gamma=0 directly, with p != 0, and never divide by gamma or u=1/j.
B_global_quadratic = sp.expand(beta * (U - c) + gamma * (U - c) ** 2)
B_global = sp.expand(B_global_quadratic.subs({beta: p, gamma: 0}))

# The literal packet-13 C,D,E relations in global coordinates.  The packet
# relation is D=d0-b2*U; b2=gamma, hence D=d0g in this degree-drop stratum.
C_global_template = sp.expand(
    c0g + c1g * U + c2g * U**2 - 2 * a4 * U**3 - 2 * a5 * U**4 - 2 * U**5
)
# With gamma=0 the global d0 coefficient is the local D0 parameter; rename
# this free coefficient explicitly when entering the local chart.
D_global_template = sp.expand(d0g - gamma * U)
D_global = sp.expand(D_global_template.subs({gamma: 0, d0g: D0}))
E_global_template = sp.expand(
    U**4 + a5 * U**3 + a4 * U**2 - (c2g + a3) * U - (c1g + a2)
)

# Reparameterize only the three free C-jets at the actual double root.  This
# is an invertible triangular affine change, not a translation of the source
# family: c0g,c1g,c2g remain the global packet coefficients and are solved
# from C(c), C'(c), C''(c)/2 = C0,C1,C2.
C_global_at_c = [
    sp.expand(C_global_template.subs(U, c)),
    sp.expand(sp.diff(C_global_template, U).subs(U, c)),
    sp.expand(sp.diff(C_global_template, U, 2).subs(U, c) / 2),
]
C_global_solution = sp.solve(
    [C_global_at_c[0] - C0, C_global_at_c[1] - C1, C_global_at_c[2] - C2],
    [c0g, c1g, c2g],
    dict=True,
)[0]

C_global = sp.expand(C_global_template.subs(C_global_solution))
E_global = sp.expand(E_global_template.subs(C_global_solution))

# Shift only for local expansion at the actual double root.  The resulting
# expressions are the literal position-honest local family used below.
A = sp.expand(A_global.subs(U, t + c))
B = sp.expand(B_global.subs(U, t + c))
C = sp.expand(C_global.subs(U, t + c))
D = sp.expand(D_global.subs(U, t + c))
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
assert sp.factor(D_global_template.subs({gamma: 0, d0g: D0}) - D0) == 0
assert sp.factor(E - E_expected) == 0

# The projective bookkeeping is checked without using it as a coordinate
# change.  For gamma != 0, beta*t+gamma*t^2 has second zero -beta/gamma;
# gamma=0 is exactly the homogeneous point at infinity.  The computation uses
# only the direct gamma=0 specialization above.
assert sp.factor(B_global_quadratic.subs({beta: p, gamma: 0}) - p * (U - c)) == 0

Psi = sp.expand(A + s * B + s**2 * C + s**3 * D + s**4 * E)
F = sp.expand(sp.diff(Psi, t))
G = sp.expand(4 * Psi - s * sp.diff(Psi, s))
assert sp.diff(F, t).subs({s: 0, t: 0}) == 2
assert sp.factor(B.subs(t, -1) + p) == 0  # B at the fourfold root is -p.


# ---------------------------------------------------------------------------
# Exact smooth critical graph t=t(s) and contact coefficients.
# ---------------------------------------------------------------------------
def coeff_lists(expr: sp.Expr):
    poly = sp.Poly(sp.expand(expr), s)
    return [sp.Poly(poly.coeff_monomial(s**i), t, domain="EX") for i in range(poly.degree() + 1)]


def conv(left, right, N):
    out = [sp.S.Zero] * (N + 1)
    for i, lv in enumerate(left):
        if lv == 0:
            continue
        for k, rv in enumerate(right):
            if i + k > N:
                break
            if rv != 0:
                out[i + k] += lv * rv
    return out


def powers(series, exponent, N):
    out = [sp.S.One] + [sp.S.Zero] * N
    for _ in range(exponent):
        out = conv(out, series, N)
    return out


def compose(poly, series, N):
    out = [sp.S.Zero] * (N + 1)
    for (power,), coefficient in poly.terms():
        pp = powers(series, power, N)
        for i in range(N + 1):
            out[i] += coefficient * pp[i]
    return out


def total(polys, series, N):
    return sp.expand(
        sum(compose(poly, series, N - i)[N - i] for i, poly in enumerate(polys) if i <= N)
    )


f_coeffs = coeff_lists(F)
branch = [sp.S.Zero]
for n in range(1, 10):
    # F_t(0,0)=2, so the implicit graph coefficient is uniquely determined.
    branch.append(sp.cancel(-total(f_coeffs, branch, n) / 2))

g_coeffs = coeff_lists(G)
g = {n: sp.factor(total(g_coeffs, branch, n)) for n in range(1, 10)}
assert g[1] == 0
assert sp.factor(g[2] - (4 * C0 - p**2) / 2) == 0
assert sp.factor(g[3] - (2 * D0 - C1 * p - p**3) / 2) == 0
assert g[4] == 0

# High contact first forces these two equations.  The leakage scalar is the
# literal lambda=b1+d0: here b1=p and d0=D0.
C0_solution = p**2 / 4
D0_solution = (C1 * p + p**3) / 2
forced = {C0: C0_solution, D0: D0_solution}
gh = {n: sp.factor(g[n].subs(forced)) for n in range(5, 10)}
leakage = sp.factor(p + D0_solution)
L = C1 + p**2 + 2
assert sp.factor(leakage - p * L / 2) == 0


def primitive_poly(expr, variables):
    """Return a primitive exact polynomial after clearing scalar content."""
    numerator, _ = sp.fraction(sp.cancel(expr))
    poly = sp.Poly(sp.expand(numerator), *variables, domain=sp.QQ)
    _, primitive = poly.primitive()
    return sp.factor(primitive.as_expr())


# P_n are the direct, unsaturated contact equations.  In particular P_5
# retains its factor p; the legal inverse equation below records p != 0.
contact_vars = (a, p, C1, C2)
P = {n: primitive_poly(gh[n], contact_vars) for n in range(5, 10)}
N5 = sp.factor(8 * gh[5] / p)
H = C1 + 3 * p**2 + 1  # coefficient pivot: coeff_{C2}(N5) = -4 H.
assert sp.factor(
    N5
    - (
        12 * C1**2
        - 4 * C1 * C2
        + 60 * C1 * p**2
        - 12 * C2 * p**2
        - 4 * C2
        - 8 * a**3
        - 2 * a**2 * p**2
        - 8 * a**2
        + 4 * a * p**2
        + 8 * a
        + 73 * p**4
        - 6 * p**2
        - 8
    )
) == 0
assert sp.factor(sp.diff(N5, C2) + 4 * H) == 0

P_fingerprints = {
    5: (5, 13, (3, 5, 2, 1)),
    6: (6, 24, (3, 6, 3, 2)),
    7: (7, 35, (3, 7, 3, 2)),
    8: (8, 71, (6, 8, 4, 3)),
    9: (9, 88, (6, 9, 4, 3)),
}
for n, (total_degree, terms, degrees) in P_fingerprints.items():
    poly = sp.Poly(P[n], *contact_vars, domain=sp.QQ)
    assert (
        poly.total_degree(),
        len(poly.terms()),
        tuple(poly.degree(v) for v in contact_vars),
    ) == (total_degree, terms, degrees)


# ---------------------------------------------------------------------------
# Rank-drop split: H=0 and H!=0, plus a direct branch-complete replay.
# ---------------------------------------------------------------------------
def msolve_no_solution(variables, equations, label):
    """Require msolve's exact algebraic-closure no-solution marker [-1]."""
    msolve = shutil.which("msolve")
    if msolve is None:
        raise RuntimeError("msolve is required for this scoped characteristic-zero check")
    payload = (
        ",".join(str(v) for v in variables)
        + "\n0\n"
        + ",\n".join(str(sp.expand(eq)).replace("**", "^") for eq in equations)
        + "\n"
    )
    with tempfile.TemporaryDirectory(prefix="r30_linear_b_msolve_") as tmp:
        input_path = Path(tmp) / "input.ms"
        output_path = Path(tmp) / "output.txt"
        input_path.write_text(payload)
        completed = subprocess.run(
            [msolve, "-f", str(input_path), "-o", str(output_path), "-v", "0"],
            text=True,
            capture_output=True,
            timeout=180,
            check=False,
        )
        if completed.returncode != 0:
            raise AssertionError(
                f"{label}: msolve failed with exit {completed.returncode}:\n"
                f"{completed.stdout}\n{completed.stderr}"
            )
        result = output_path.read_text().strip()
    if not re.fullmatch(r"\[-1\]:?", result):
        raise AssertionError(f"{label}: expected exact [-1], got {result!r}")
    return result


z = sp.symbols("z")

# H=0: g5 is retained in full, and the legal factor becomes p*(1-2*p^2).
H0_substitution = {C1: -3 * p**2 - 1}
H0_equations = [primitive_poly(gh[n].subs(H0_substitution), (a, p, C2)) for n in range(5, 9)]
H0_legal = p * (1 - 2 * p**2)
H0_result = msolve_no_solution(
    (a, p, C2, z),
    H0_equations + [sp.expand(z * H0_legal - 1)],
    "H=0 rank-drop system",
)
H0_fingerprints = {
    5: (5, 8, (3, 5, 0)),
    6: (6, 13, (3, 6, 2)),
    7: (7, 21, (3, 7, 2)),
    8: (8, 33, (6, 8, 3)),
}
for n, (total_degree, terms, degrees) in H0_fingerprints.items():
    poly = sp.Poly(H0_equations[n - 5], a, p, C2, domain=sp.QQ)
    assert (
        poly.total_degree(),
        len(poly.terms()),
        tuple(poly.degree(v) for v in (a, p, C2)),
    ) == (total_degree, terms, degrees)

# H!=0: solve the pivot equation N5=0 for C2, then retain H in the legal
# inverse equation.  No leakage factor L is divided out.
C2_solution = sp.factor(sp.solve(N5, C2)[0])
assert sp.factor(sp.denom(C2_solution) - 4 * H) == 0
R = {n: primitive_poly(gh[n].subs(C2, C2_solution), (a, p, C1)) for n in range(6, 10)}
R_fingerprints = {
    6: (10, 56, (6, 10, 5)),
    7: (11, 61, (6, 11, 5)),
    8: (14, 136, (9, 14, 7)),
    9: (15, 157, (9, 15, 7)),
}
for n, (total_degree, terms, degrees) in R_fingerprints.items():
    poly = sp.Poly(R[n], a, p, C1, domain=sp.QQ)
    assert (
        poly.total_degree(),
        len(poly.terms()),
        tuple(poly.degree(v) for v in (a, p, C1)),
    ) == (total_degree, terms, degrees)
generic_legal = p * H * L
generic_result = msolve_no_solution(
    (a, p, C1, z),
    [R[n] for n in range(6, 10)] + [sp.expand(z * generic_legal - 1)],
    "H!=0 pivot system",
)

# Direct replay without solving for C2.  This is the branch-complete audit:
# it includes H=0, H!=0, and every C2 rank-drop component at once.
direct_legal = p * L
direct_result = msolve_no_solution(
    (a, p, C1, C2, z),
    [P[n] for n in range(5, 10)] + [sp.expand(z * direct_legal - 1)],
    "direct legal contact system",
)


if __name__ == "__main__":
    print("PASS R30 [4,2] (0,1) linear-B degree-drop chart")
    print("literal chart: B=p*t, p!=0; projective second zero is infinity")
    print("contact pivot: H=C1+3*p^2+1; leakage factor: L=C1+p^2+2")
    print("direct fingerprints P5..P9:", {n: P_fingerprints[n][:2] for n in P_fingerprints})
    print("H=0 fingerprints:", {n: H0_fingerprints[n][:2] for n in H0_fingerprints})
    print("H!=0 fingerprints R6..R9:", {n: R_fingerprints[n][:2] for n in R_fingerprints})
    print("H=0 rank-drop system g5..g8:", H0_result)
    print("H!=0 pivot system R6..R9:", generic_result)
    print("direct branch-complete system g5..g9:", direct_result)
    print("scope: fixed packet-13 q=3, ell=0, r=2 [4,2] (0,1), b2=0 only")

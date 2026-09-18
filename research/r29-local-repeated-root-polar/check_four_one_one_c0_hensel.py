#!/usr/bin/env python3
"""Exact scoped replay of the position-honest ``[4,1,1]`` C0=0 chart.

This checker is not a JC2 proof.  It reconstructs the literal packet-13
fourfold local family with a general quadratic cofactor, checks the finite and
infinite Newton charts, derives the six Hensel contact numerators on the
exceptional C0=0 branch, and tests their legal saturation over characteristic
zero with ``msolve``.

The legal locus used by the final certificate is

    b*rho*e*(d**2-4*e)*(rho**2-a) != 0.

The factors respectively retain the nonzero quadratic B coefficient, the
nonzero linear-chart contact parameter, exact multiplicity four, the two
distinct remaining roots, and packet-13 leakage lambda=b*(rho**2-a) != 0.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp


s, v, w = sp.symbols("s v w")
a, d, e, b, rho, C2 = sp.symbols("a d e b rho C2")

# Literal position-honest packet-13 family at u=a, v=u-a.  No source
# translation is used: these coefficients are the local expansion of the
# original global packet-13 relations.
A = v**4 * (v**2 + d*v + e)
B = b*v**2
C = sp.expand(
    2*b*rho*v + C2*v**2
    + (-2*a**2 + 2*a*d - 2*e)*v**3
    + (2*a - 2*d)*v**4 - 2*v**5
)
D = b*rho**2 - b*v
E = sp.expand(
    (-2*b*rho + a*C2 + a**4 - a**2*e)
    + (-C2 - 2*a**3 + a**2*d)*v
    + (3*a**2 - 2*a*d + e)*v**2
    + (-2*a + d)*v**3 + v**4
)
Psi = sp.expand(A + s*B + s**2*C + s**3*D + s**4*E)
F = sp.diff(Psi, v)
G = sp.expand(4*Psi - s*sp.diff(Psi, s))

# The two charts needed when C0=0.  The first is the ramified branch and the
# second is the chart at z=infinity in s=v^2 z, namely v=s w.
# Keep a separate symbol for the ramified chart to avoid confusing it with
# the auxiliary inverse variable used in the final saturation.
z = sp.symbols("z")
# Before specializing C0=0, verify the complete chart split.  This is the
# audit point: for C0=0 the linear chart is one order deeper, so a calculation
# made only in s=v^2 z loses a branch at z=infinity.
C0g = sp.symbols("C0g")
C1g, D0g = sp.symbols("C1g D0g")
Cgen = sp.expand(
    C0g + C1g*v + C2*v**2
    + (-2*a**2 + 2*a*d - 2*e)*v**3
    + (2*a - 2*d)*v**4 - 2*v**5
)
Dgen = D0g - b*v
Egen = sp.expand(
    (-C1g + a*C2 + a**4 - a**2*e)
    + (-C2 - 2*a**3 + a**2*d)*v
    + (3*a**2 - 2*a*d + e)*v**2
    + (-2*a + d)*v**3 + v**4
)
Psig = sp.expand(A + s*B + s**2*Cgen + s**3*Dgen + s**4*Egen)
Fg = sp.diff(Psig, v)
Gg = sp.expand(4*Psig - s*sp.diff(Psig, s))
Frg = sp.cancel(Fg.subs(s, z*v**2)/v**3)
Grg = sp.cancel(Gg.subs(s, z*v**2)/v**4)
assert sp.factor(Frg.subs(v, 0) - 2*(b*z + 2*e)) == 0
assert sp.factor(Grg.subs(v, 0) - (4*e + 3*b*z + 2*C0g*z**2)) == 0
shared_value = sp.factor(Grg.subs({v: 0, z: -2*e/b}))
assert sp.factor(shared_value - 2*e*(4*C0g*e - b**2)/b**2) == 0
Kg = sp.cancel(Fg.subs(v, s*w)/s**2)
Hg2 = sp.cancel(Gg.subs(v, s*w)/s**2)
assert sp.factor(Kg.subs(s, 0) - (2*b*w + C1g)) == 0
assert sp.factor(Hg2.subs(s, 0) - 2*C0g) == 0

# Now specialize to C0=0.  The ramified chart is finite, while v=s w is the
# companion chart at z=infinity.
Fr = sp.cancel(F.subs(s, z*v**2)/v**3)
Gr = sp.cancel(G.subs(s, z*v**2)/v**4)
assert sp.factor(Fr.subs(v, 0) - 2*(b*z + 2*e)) == 0
assert sp.factor(Gr.subs(v, 0) - (3*b*z + 4*e)) == 0
assert sp.factor(Fr.subs({v: 0, z: -4*e/(3*b)}) - 4*e/3) == 0

K = sp.cancel(F.subs(v, s*w)/s**2)
H = sp.cancel(G.subs(v, s*w)/s**3)
assert sp.factor(K.subs(s, 0) - 2*b*(w + rho)) == 0
assert sp.factor(H.subs(s, 0) - b*(w + rho)*(3*w + rho)) == 0
assert sp.factor(sp.diff(H, w).subs({s: 0, w: -rho}) + 2*b*rho) == 0
assert sp.factor(K.subs({s: 0, w: -rho/3}) - 4*b*rho/3) == 0


def coeff_lists(expr: sp.Expr, t: sp.Symbol, x: sp.Symbol):
    p = sp.Poly(sp.expand(expr), t)
    return [sp.Poly(p.coeff_monomial(t**i), x, domain="EX")
            for i in range(p.degree() + 1)]


def conv(left, right, N):
    out = [sp.S.Zero] * (N + 1)
    for i, xi in enumerate(left):
        if xi == 0:
            continue
        for j, yj in enumerate(right):
            if i + j > N:
                break
            if yj != 0:
                out[i + j] += xi * yj
    return out


def powers(series, n, N):
    out = [sp.S.One] + [sp.S.Zero] * N
    for _ in range(n):
        out = conv(out, series, N)
    return out


def compose(poly, series, N):
    out = [sp.S.Zero] * (N + 1)
    for (n,), coef in poly.terms():
        pp = powers(series, n, N)
        for i in range(N + 1):
            out[i] += coef * pp[i]
    return out


def total(polys, series, N):
    return sp.expand(sum(
        compose(poly, series, N - i)[N - i]
        for i, poly in enumerate(polys) if i <= N
    ))


def implicit_branch(poly, t, x, x0, N, deriv0):
    """Return x0,...,xN for the formal root poly(t,x(t))=0."""
    ps = coeff_lists(poly, t, x)
    branch = [x0]
    for n in range(1, N + 1):
        branch.append(sp.cancel(-total(ps, branch, n) / deriv0))
    return branch


# The shared root w=-rho is Hensel-simple precisely when b*rho != 0.
branch = implicit_branch(H, s, w, -rho, 7, -2*b*rho)
ks = coeff_lists(K, s, w)
kcoef = {n: sp.factor(total(ks, branch, n)) for n in range(8)}
assert kcoef[0] == 0 and kcoef[1] == 0

# Primitive numerators of k2,...,k7.  Keep all variables: this is a literal
# general-cofactor computation, not a square-cofactor specialization.
P = {}
denominators = {}
for n in range(2, 8):
    num, den = sp.fraction(sp.cancel(kcoef[n]))
    denominators[n] = sp.factor(den)
    content, primitive = sp.Poly(
        sp.expand(num), C2, a, b, rho, d, e, domain=sp.QQ
    ).primitive()
    assert content == 1
    P[n] = sp.factor(primitive.as_expr())

# The fingerprints are an independent replay anchor.  They prevent an
# accidental translated family, a dropped parameter, or a truncated contact.
fingerprints = {}
for n in range(2, 8):
    poly = sp.Poly(P[n], C2, a, b, rho, d, e, domain=sp.QQ)
    fingerprints[n] = (poly.total_degree(), len(poly.terms()))
assert fingerprints == {
    2: (8, 9),
    3: (12, 18),
    4: (16, 45),
    5: (20, 84),
    6: (24, 153),
    7: (28, 254),
}


def msolve_text(expr: sp.Expr, variables: tuple[sp.Symbol, ...]) -> str:
    """Serialize an expanded integer polynomial in msolve syntax."""
    poly = sp.Poly(sp.expand(expr), *variables, domain=sp.QQ)
    assert all(sp.denom(c) == 1 for _, c in poly.terms())
    pieces = []
    for monomial, coefficient in poly.terms():
        coeff = int(coefficient)
        assert coeff != 0
        sign = "-" if coeff < 0 else ""
        factors = [str(abs(coeff))]
        for variable, exponent in zip(variables, monomial):
            if exponent:
                factor = str(variable)
                if exponent != 1:
                    factor += f"^{exponent}"
                factors.append(factor)
        pieces.append(sign + "*".join(factors))
    return "+".join(pieces).replace("+-", "-") or "0"


def characteristic_zero_no_solution() -> str:
    """Replay the exact legal system over Q and require msolve's [-1]."""
    msolve = shutil.which("msolve")
    if msolve is None:
        raise RuntimeError("msolve is required for the scoped characteristic-zero check")

    q = sp.symbols("q")
    variables = (C2, a, b, rho, d, e, q)
    generators = [P[n] for n in range(2, 8)]
    # Expanded inverse equation: b*rho*e*(d^2-4e)*(rho^2-a) != 0.
    auxiliary = sp.expand(q*b*rho*e*(d**2 - 4*e)*(rho**2 - a) - 1)
    equations = [msolve_text(poly, variables) for poly in generators]
    equations.append(msolve_text(auxiliary, variables))
    payload = "C2,a,b,rho,d,e,q\n0\n" + ",\n".join(equations) + "\n"

    with tempfile.TemporaryDirectory(prefix="r29_411_c0_msolve_") as tmp:
        input_path = Path(tmp) / "legal_Q.ms"
        output_path = Path(tmp) / "legal_Q.out"
        input_path.write_text(payload)
        completed = subprocess.run(
            [msolve, "-f", str(input_path), "-o", str(output_path), "-t", "1"],
            text=True,
            capture_output=True,
            timeout=300,
            check=False,
        )
        if completed.returncode != 0:
            raise AssertionError(
                f"msolve failed with exit {completed.returncode}:\n"
                f"{completed.stdout}\n{completed.stderr}"
            )
        result = output_path.read_text().strip()

    assert re.fullmatch(r"\[-1\]:?", result), result
    return result


if __name__ == "__main__":
    char_zero = characteristic_zero_no_solution()
    print("PASS R29 [4,1,1] C0=0 position-honest Hensel chart")
    print("contact fingerprints:", fingerprints)
    print("Q characteristic-zero legal system:", char_zero)
    print("scope: fixed P2..P7 legal system on b*rho*e*(d^2-4e)*(rho^2-a)!=0")

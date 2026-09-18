#!/usr/bin/env python3
"""Exact scoped replay of the generic triple-root simple-tangent k7 filter.

This is not a JC2 proof.  It reuses note 08 only to reconstruct the literal
packet-13 local family and exact k4--k6 numerators, extends the same Hensel
recursion to k7, and runs the original N4--N7 system through msolve over Q.
It also records the corrected Y^2+1 projection factor from the note-09 audit.
"""
from __future__ import annotations

import contextlib
import io
import re
import runpy
import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
BASE = HERE / "check_triple_root_generic_contact_compression.py"


def load_base():
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        return runpy.run_path(str(BASE))


D = load_base()
v, c, Y = D["v"], D["c"], D["Y"]
r = D["r"]
H, K = D["H"], D["K"]
FD = D["FD"]
hterms, kterms = D["hterms"], D["kterms"]
powcoef = D["powcoef"]
zero = D["zero"]
hz = D["hz"]
q = list(D["q"])
ks = dict(D["ks"])
N = dict(D["N"])
A2, A1, S0 = D["A2"], D["A1"], D["S0"]
lam = D["lam"]


# One more exact Hensel coefficient.  The recurrence is the same one used by
# note 08; q[0]=0 and q[n] is the coefficient of v^n in z_*(v)-1.
n = 7
known = zero
for (iv, iw), coefficient in hterms:
    if iv <= n and not (iv == 0 and iw == 1):
        known += coefficient * powcoef(q, iw, n - iv)
q.append(-known / hz)

value = zero
for (iv, iw), coefficient in kterms:
    if iv <= n:
        value += coefficient * powcoef(q, iw, n - iv)
ks[7] = value

k7 = ks[7]
assert sp.factor(k7.denom.as_expr() - 512 * Y**8 * c**4 * r**5) == 0
content, primitive = sp.Poly(
    k7.numer.as_expr(), c, r, Y, domain=sp.QQ
).primitive()
N[7] = primitive.as_expr()
N7 = sp.Poly(N[7], c, r, Y, domain=sp.QQ)
assert content == 1
assert (
    N7.total_degree(),
    len(N7.terms()),
    N7.degree(c),
    N7.degree(r),
    N7.degree(Y),
) == (25, 706, 5, 15, 15)
assert N7.content() == 1

fingerprints = {
    4: (10, 52, 2, 6, 6),
    5: (15, 170, 3, 9, 9),
    6: (20, 376, 4, 12, 12),
    7: (25, 706, 5, 15, 15),
}
for index, expected in fingerprints.items():
    poly = sp.Poly(N[index], c, r, Y, domain=sp.QQ)
    assert (
        poly.total_degree(), len(poly.terms()), poly.degree(c),
        poly.degree(r), poly.degree(Y),
    ) == expected
    assert poly.content() == 1


def msolve_text(expression: sp.Expr, variables: tuple[sp.Symbol, ...]) -> str:
    """Serialize an expanded integer polynomial in msolve syntax."""
    polynomial = sp.Poly(sp.expand(expression), *variables, domain=sp.QQ)
    assert all(sp.denom(coefficient) == 1 for _, coefficient in polynomial.terms())
    parts: list[str] = []
    for monomial, coefficient in polynomial.terms():
        integer = int(coefficient)
        sign = "-" if integer < 0 else ""
        factors = [str(abs(integer))]
        for variable, exponent in zip(variables, monomial):
            if exponent:
                factor = str(variable)
                if exponent != 1:
                    factor += f"^{exponent}"
                factors.append(factor)
        parts.append(sign + "*".join(factors))
    return "+".join(parts).replace("+-", "-") or "0"


def characteristic_zero_no_solution() -> str:
    msolve = shutil.which("msolve")
    if msolve is None:
        raise RuntimeError("msolve is required for this exact scoped replay")

    z = sp.symbols("q")
    legal = sp.expand(r * c * Y * lam * A2)
    auxiliary = sp.expand(z * legal - 1)
    variables = (r, c, Y, z)
    equations = [msolve_text(N[index], variables) for index in (4, 5, 6, 7)]
    equations.append(msolve_text(auxiliary, variables))
    payload = "r,c,Y,q\n0\n" + ",\n".join(equations) + "\n"

    with tempfile.TemporaryDirectory(prefix="r29_generic_k7_msolve_") as tmp:
        input_path = Path(tmp) / "legal_Q.ms"
        output_path = Path(tmp) / "legal_Q.out"
        input_path.write_text(payload)
        completed = subprocess.run(
            [msolve, "-f", str(input_path), "-o", str(output_path), "-t", "1"],
            text=True,
            capture_output=True,
            timeout=180,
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


def audit_y2_plus_1_factor() -> None:
    """Audit the omitted projection factor on the original curve equations."""
    modulus = sp.Poly(Y**2 + 1, Y, domain=sp.QQ)

    def rem(expression):
        return sp.Poly(
            sp.expand(expression), Y, domain=sp.QQ[r, c]
        ).rem(modulus).as_expr()

    assert sp.expand(rem(A2) - 12 * r**2) == 0
    assert sp.expand(rem(A1.subs(r, 0)) - 32) == 0
    assert sp.expand(rem(S0.subs(r, 0)) + 8 * Y) == 0
    # Note 08's normalized fourth numerator is exactly A2*c^2+A1*c+S^2.
    P4 = D["Q4"]
    assert sp.expand(P4 - (A2 * c**2 + A1 * c + S0**2)) == 0
    assert sp.expand(rem(P4.subs(r, 0)) - 32 * (c - 2)) == 0
    assert sp.expand(rem(N[5].subs(r, 0)) + 256 * Y * (c - 2)) == 0
    assert sp.expand(rem(N[6].subs(r, 0)) + 2560 * (c - 8) * (c - 2)) == 0
    assert sp.expand(rem(lam.subs(r, 0)) - 2 * (c - 2)) == 0
    assert sp.expand(rem(N[5].subs({r: 0, c: 2}))) == 0
    assert sp.expand(rem(N[6].subs({r: 0, c: 2}))) == 0
    # Saturating the curve by the legal coordinate r excludes the factor.
    qaux = sp.symbols("qaux")
    GB = sp.groebner(
        [Y**2 + 1, A2, qaux * r - 1], Y, r, qaux,
        order="lex", domain=sp.QQ,
    )
    assert len(GB.polys) == 1 and GB.polys[0].as_expr() == 1


if __name__ == "__main__":
    audit_y2_plus_1_factor()
    result = characteristic_zero_no_solution()
    print("PASS R29 triple-root generic A2!=0 k7 filter")
    print("N7 fingerprint: degree 25, 706 terms, degrees (5,15,15)")
    print("Q characteristic-zero legal N4..N7 system:", result)
    print("Y^2+1 audit: A2=12*r^2; projected point has c=2, lambda=0")
    print("scope: fixed packet-13 generic simple-tangent chart only; review pending")

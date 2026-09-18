#!/usr/bin/env python3
"""Exact scoped replay of the next `(2,0), C0=0` Hensel contact.

This is not a JC2 proof.  It reuses note 03's literal packet-13 checker to
extend the Hensel graph by one coefficient, verifies the P7 and resultant
fingerprints, and invokes msolve over characteristic zero on the expanded
legal-divisor equation.  The displayed [-1] is scoped to P2,...,P7 on the
legal locus b*rho*(rho^2-a) != 0.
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
BASE = HERE / "check_four_two_open_allocation_compression.py"


def load_base():
    """Run note 03's checker quietly and return its exact namespace."""
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        return runpy.run_path(str(BASE))


D = load_base()
s, v, w = D["s"], D["v"], D["w"]
a, b, rho, C2 = D["a"], D["b"], D["r"], D["C2"]
K, H = D["K"], D["H"]
coeff_lists, total = D["coeff_lists"], D["total"]
implicit_branch = D["implicit_branch"]
P = D["P"]


# Extend exactly the same formal branch used for P2,...,P6.
branch = implicit_branch(H, s, w, -rho, 7, -2 * b * rho)
ks = coeff_lists(K, s, w)
k7 = sp.cancel(total(ks, branch, 7))
num, den = sp.fraction(k7)
assert sp.factor(den - 512 * b**6 * rho**6) == 0

content, primitive = sp.Poly(
    sp.expand(num), C2, a, b, rho, domain=sp.QQ
).primitive()
P7 = sp.factor(primitive.as_expr())
P7_poly = sp.Poly(P7, C2, a, b, rho, domain=sp.QQ)
assert content == 1
assert (
    P7_poly.total_degree(),
    len(P7_poly.terms()),
    P7_poly.degree(C2),
    P7_poly.degree(a),
    P7_poly.degree(b),
    P7_poly.degree(rho),
) == (21, 200, 7, 6, 7, 21)
assert P7_poly.content() == 1

# Direct resultant cross-check. Only the already nonzero b and rho factors
# are stripped; rho^2-a is retained for the later legal saturation.
resultant = sp.expand(sp.resultant(P[2], P7, C2))
resultant_poly = sp.Poly(resultant, a, b, rho, domain=sp.QQ)
vb = min(mon[1] for mon, _ in resultant_poly.terms())
vr = min(mon[2] for mon, _ in resultant_poly.terms())
assert (vb, vr) == (2, 14)
core = sp.cancel(resultant / (b**vb * rho**vr))
_, core_primitive = sp.Poly(
    sp.expand(core), a, b, rho, domain=sp.QQ
).primitive()
F27 = sp.factor(core_primitive.as_expr())
F27_poly = sp.Poly(F27, a, b, rho, domain=sp.QQ)
assert (
    F27_poly.total_degree(),
    len(F27_poly.terms()),
    F27_poly.degree(a),
    F27_poly.degree(b),
    F27_poly.degree(rho),
) == (40, 793, 21, 12, 40)
assert F27_poly.content() == 1


def msolve_text(expr: sp.Expr, variables: tuple[sp.Symbol, ...]) -> str:
    """Serialize an expanded integer polynomial in msolve syntax."""
    poly = sp.Poly(sp.expand(expr), *variables, domain=sp.QQ)
    assert all(sp.denom(c) == 1 for _, c in poly.terms())
    pieces: list[str] = []
    for monomial, coefficient in poly.terms():
        coeff = int(coefficient)
        assert coeff != 0
        sign = "-" if coeff < 0 else ""
        body = str(abs(coeff))
        factors = [body]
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

    z = sp.symbols("z")
    variables = (C2, a, b, rho, z)
    generators = [P[n] for n in range(2, 7)] + [P7]
    # Expanded form is deliberate: it is the exact inverse equation for the
    # legal divisor and avoids parser ambiguity in factored input.
    auxiliary = sp.expand(z * b * rho * (rho**2 - a) - 1)
    assert auxiliary == -a * b * rho * z + b * rho**3 * z - 1
    equations = [msolve_text(poly, variables) for poly in generators]
    equations.append(msolve_text(auxiliary, variables))
    payload = "C2,a,b,rho,z\n0\n" + ",\n".join(equations) + "\n"

    with tempfile.TemporaryDirectory(prefix="r30_c0_p7_msolve_") as tmp:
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


if __name__ == "__main__":
    char_zero = characteristic_zero_no_solution()
    print("PASS R30 [4,2] (2,0), C0=0 next Hensel coefficient")
    print("P7 fingerprint: total degree 21, 200 terms, degrees (7,6,7,21)")
    print("F27 fingerprint: total degree 40, 793 terms, degrees (21,12,40)")
    print("Q characteristic-zero legal system:", char_zero)
    print("scope: fixed P2..P7 legal system only; fresh Luna review pending")

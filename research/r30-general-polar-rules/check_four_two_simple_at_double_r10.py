#!/usr/bin/env python3
"""Exact scoped replay of the next R30 (0,1) Hensel coefficient.

This checker is not a JC2 proof. It reconstructs the literal smooth branch
through g_10, checks the primitive R_10 fingerprint, verifies the unit
finite-field saturation, and replays the legal augmented system over Q.
The Singular check is deliberately interpreted through
``reduce(1,S[1]) == 0``: a standard basis with one generator is not assumed
to be printed literally as ``[1]``. The characteristic-zero msolve result is
scoped computation pending independent review.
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
BASE = HERE / "check_four_two_simple_at_double.py"


def load_base():
    """Run the predecessor checker quietly and return its exact namespace."""
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured):
        return runpy.run_path(str(BASE))


D = load_base()
s, t = D["s"], D["t"]
a, b, j = D["a"], D["b"], D["j"]
C0, C1, C2, D0 = D["C0"], D["C1"], D["C2"], D["D0"]
q, u, x = D["q"], D["u"], D["x"]
F, G = D["F"], D["G"]
coeff_lists, total = D["coeff_lists"], D["total"]
transform = D["transform"]
C0sol, D0sol = D["C0sol"], D["D0sol"]
C2sol = D["C2sol"]
R = D["R"]


# Extend the exact implicit graph from order 9 to order 10.  The predecessor
# checker has already verified the source family, g_2--g_9, and R_6--R_9.
fs = coeff_lists(F)
branch = list(D["branch"])
for n in range(len(branch), 11):
    branch.append(sp.cancel(-total(fs, branch, n) / 2))

gs = coeff_lists(G)
g10 = sp.factor(total(gs, branch, 10).subs({C0: C0sol, D0: D0sol}))
T10 = transform(g10, odd=False)
H = q * u + 3 * q + x + 1

# The generic H != 0 branch has C2=R0/(4H), as checked by note 04.
T10_after_C2 = sp.cancel(T10.subs(C2, C2sol))
num, den = sp.fraction(T10_after_C2)
num_poly = sp.Poly(sp.expand(num), a, q, u, x, domain=sp.QQ)
content, primitive = num_poly.primitive()
R10 = sp.factor(primitive.as_expr())

assert sp.factor(sp.denom(T10) - 512) == 0
assert sp.factor(den - 512 * H**4) == 0
assert content == 3
assert sp.factor(num - 3 * R10) == 0

R10_poly = sp.Poly(R10, a, q, u, x, domain=sp.QQ)
assert (
    R10_poly.total_degree(),
    len(R10_poly.terms()),
    R10_poly.degree(a),
    R10_poly.degree(q),
    R10_poly.degree(u),
    R10_poly.degree(x),
) == (21, 1366, 12, 9, 12, 9)
assert R10_poly.content() == 1

# The predecessor fingerprints are repeated here so a changed base checker
# cannot silently feed a different four-equation system to Singular.
assert {n: (sp.Poly(R[n], a, q, u, x).total_degree(), len(sp.Poly(R[n], a, q, u, x).terms()))
        for n in (6, 7, 8, 9)} == {
            6: (11, 142),
            7: (12, 212),
            8: (16, 515),
            9: (16, 699),
        }

# On the legal generic branch, q*u*(u+1)*H*L is nonzero.  The factor L is
# the packet-13 leakage numerator from note 04:
# 4*u*lambda/b = -L.
L = 2 * x + 2 * q + q * u + 4 * a * u + 4 * u + 4
h = q * u * (u + 1) * H * L
z = sp.symbols("z")


def singular_text(poly: sp.Expr) -> str:
    """Convert an integer SymPy expression to Singular syntax."""
    return str(poly).replace("**", "^")


def msolve_text(poly: sp.Expr) -> str:
    """Convert an expanded integer expression to msolve syntax."""
    return str(poly).replace("**", "^")


def finite_field_saturation() -> tuple[int, str]:
    """Run the exact F_32003 saturation and return (exponent, output)."""
    singular = shutil.which("Singular")
    if singular is None:
        raise RuntimeError("Singular is required for the scoped finite-field check")

    lines = [
        "ring r=32003,(a,q,u,x),dp;",
        *(f"poly R{n}={singular_text(R[n])};" for n in (6, 7, 8, 9)),
        f"poly R10={singular_text(R10)};",
        f"poly H={singular_text(H)};",
        f"poly L={singular_text(L)};",
        'LIB "elim.lib";',
        "option(redSB);",
        "ideal I=R6,R7,R8,R9,R10;",
        "ideal h=q*u*(u+1)*H*L;",
        "list S=sat_with_exp(I,ideal(h));",
        'print("R30_UNIT_BEGIN");',
        "reduce(1,S[1]);",
        'print("R30_UNIT_END");',
        'print("R30_EXP_BEGIN");',
        "print(S[2]);",
        'print("R30_EXP_END");',
        "quit;",
    ]
    completed = subprocess.run(
        [singular, "-q"],
        input="\n".join(lines) + "\n",
        text=True,
        capture_output=True,
        timeout=180,
        check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(
            f"Singular failed with exit {completed.returncode}:\n"
            f"{completed.stdout}\n{completed.stderr}"
        )

    output = completed.stdout + completed.stderr
    unit = re.search(r"R30_UNIT_BEGIN\s*\n\s*0\s*\nR30_UNIT_END", output)
    if unit is None:
        raise AssertionError(
            "finite-field saturation did not satisfy reduce(1,S[1])==0:\n"
            + output
        )
    exponent_match = re.search(r"R30_EXP_BEGIN\s*\n\s*(\d+)\s*\nR30_EXP_END", output)
    if exponent_match is None:
        raise AssertionError("Singular did not report a saturation exponent:\n" + output)
    exponent = int(exponent_match.group(1))
    assert exponent == 3
    return exponent, output


def characteristic_zero_no_solution() -> str:
    """Replay the legal system over Q and require msolve's exact [-1] result.

    msolve's parser must receive the expanded auxiliary equation. Passing
    ``z*h-1`` in factored form can be mishandled as a positive-dimensional
    system, so the expansion is part of this replay's checked input.
    """
    msolve = shutil.which("msolve")
    if msolve is None:
        raise RuntimeError("msolve is required for the scoped characteristic-zero check")

    generators = [R[n] for n in (6, 7, 8, 9)] + [R10]
    auxiliary = sp.Poly(sp.expand(z * h - 1), z, a, q, u, x, domain=sp.ZZ)
    assert auxiliary.total_degree() == 8
    assert len(auxiliary.terms()) == 27

    # msolve accepts one comma-separated polynomial stream. Keep every
    # generator expanded, especially z*h-1; the factored form is not replayable
    # reliably by the installed parser.
    equations = [msolve_text(sp.expand(poly)) for poly in generators]
    equations.append(msolve_text(auxiliary.as_expr()))
    payload = "a,q,u,x,z\n0\n" + ",\n".join(equations) + "\n"

    with tempfile.TemporaryDirectory(prefix="r30_r10_msolve_") as tmp:
        input_path = Path(tmp) / "legal_Q.ms"
        output_path = Path(tmp) / "legal_Q.out"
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
                f"msolve failed with exit {completed.returncode}:\n"
                f"{completed.stdout}\n{completed.stderr}"
            )
        result = output_path.read_text().strip()

    assert re.fullmatch(r"\[-1\]:?", result), result
    return result


if __name__ == "__main__":
    exponent, _ = finite_field_saturation()
    char_zero = characteristic_zero_no_solution()
    print("PASS R30 [4,2] (0,1) next Hensel coefficient")
    print("R10 fingerprint: total degree 21, 1366 terms, degrees (12,9,12,9)")
    print("F_32003 saturation: reduce(1,S[1])=0, exponent", exponent)
    print("Q characteristic-zero legal system:", char_zero)
    print("scope: fixed R6..R10 legal system only; fresh Luna review pending")

#!/usr/bin/env python3
"""Emit/run finite beta5 local jet ideals without dropping zero strata."""

from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

import sympy as sp


def cube_root_36(prime: int) -> int:
    for value in range(1, prime):
        if pow(value, 3, prime) == 36 % prime:
            return value
    raise ValueError(f"36 has no cube root modulo {prime}; choose another prime")


def truncate(poly: sp.Expr, u: sp.Symbol, stored_degree: int) -> sp.Expr:
    return sp.expand(
        sum(sp.expand(poly).coeff(u, j) * u**j for j in range(stored_degree + 1))
    )


def build(rho: int, precision: int, multiplicity: int, prime: int, groebner: bool) -> str:
    if rho not in (4, 5, 6):
        raise ValueError("rho must be 4, 5, or 6")
    if precision < 1 or multiplicity < 1:
        raise ValueError("precision and multiplicity must be positive")

    scalar_jet = 20 - 3 * rho
    # The remainder enters the square convolution at relative row rho. Keep
    # rows through both that contact and the (possibly earlier) scalar row.
    square_jet = max(scalar_jet, rho)
    stored_degree = precision
    u = sp.Symbol("u")
    gamma = cube_root_36(prime)
    variable_names: list[str] = []

    def symbols(prefix: str, count: int) -> list[sp.Symbol]:
        names = [f"{prefix}{j}" for j in range(count)]
        variable_names.extend(names)
        return [sp.Symbol(name) for name in names]

    d_coeff = symbols("d", stored_degree + 1)
    dinv, jac, jinv = symbols("aux", 3)
    D = sum(d_coeff[j] * u**j for j in range(stored_degree + 1))
    T = u**multiplicity

    def unknown_series(prefix: str, max_index: int) -> list[sp.Expr]:
        result = [sp.Integer(0)]
        for index in range(1, max_index + 1):
            coeff = symbols(f"{prefix}{index}_", stored_degree + 1)
            result.append(sum(coeff[j] * u**j for j in range(stored_degree + 1)))
        return result

    h = [truncate(D * T**3, u, stored_degree)] + unknown_series("h", square_jet)[1:]
    n = [truncate(sp.Rational(gamma * gamma, 6) * D * T**2, u, stored_degree)] + unknown_series("n", square_jet)[1:]
    q = [truncate(gamma * D * T, u, stored_degree)] + unknown_series("q", square_jet)[1:]
    r = [D] + unknown_series("r", square_jet)[1:]

    equations: list[sp.Expr] = [d_coeff[0] * dinv - 1, jac * jinv - 1]

    def add_coefficients(expr: sp.Expr) -> None:
        expanded = sp.expand(expr)
        equations.extend(expanded.coeff(u, j) for j in range(precision))

    for jet in range(square_jet + 1):
        square = sum(n[a] * n[jet - a] for a in range(jet + 1))
        square -= sum(h[a] * q[jet - a] for a in range(jet + 1))
        if jet >= rho:
            square -= r[jet - rho]
        add_coefficients(square)

    def b_nq(a: int, b: int, f: sp.Expr, g: sp.Expr) -> sp.Expr:
        return (rho + a - 8) * f * sp.diff(g, u) + (12 - (2 * rho + b)) * sp.diff(f, u) * g

    def b_hr(a: int, b: int, f: sp.Expr, g: sp.Expr) -> sp.Expr:
        return (a - 4) * f * sp.diff(g, u) + (16 - (3 * rho + b)) * sp.diff(f, u) * g

    for jet in range(scalar_jet + 1):
        bracket = sum(b_nq(a, jet - a, n[a], q[jet - a]) for a in range(jet + 1))
        bracket -= 2 * sum(b_hr(a, jet - a, h[a], r[jet - a]) for a in range(jet + 1))
        if jet == scalar_jet:
            bracket -= jac
        add_coefficients(bracket)

    # Remove literal zero equations only; no variable or coefficient stratum is localized away.
    equations = [sp.expand(eq) for eq in equations if sp.expand(eq) != 0]

    def singular(expr: sp.Expr) -> str:
        return sp.sstr(expr).replace("**", "^")

    lines = [
        f"ring R={prime},({','.join(variable_names)}),dp;",
        f"// rho={rho}, square_jet={square_jet}, scalar_jet={scalar_jet}, precision={precision}, T-root multiplicity={multiplicity}",
        f"// gamma={gamma} mod {prime}; D(0)!=0 and scalar!=0 are explicit inverse equations",
        "ideal I=" + ",\n  ".join(singular(eq) for eq in equations) + ";",
        'print("variables="+string(nvars(basering)));',
        'print("equations="+string(size(I)));',
    ]
    if groebner:
        lines.extend([
            "option(redSB);",
            "ideal GI=slimgb(I);",
            'print("groebner_size="+string(size(GI)));',
            f'print("scalar_remainder="+string(reduce({jac},GI)));',
        ])
    lines.append("quit;")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rho", type=int, required=True, choices=(4, 5, 6))
    parser.add_argument("--precision", type=int, default=1)
    parser.add_argument("--multiplicity", type=int, default=1)
    parser.add_argument("--prime", type=int, default=1013)
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--groebner", action="store_true", help="ask Singular to compute slimgb after loading the ideal")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()
    program = build(args.rho, args.precision, args.multiplicity, args.prime, args.groebner)
    if args.emit or not args.run:
        print(program, end="")
    if args.run:
        with tempfile.TemporaryDirectory(prefix="jc2-singular-") as tmp:
            path = Path(tmp) / "jet.sing"
            path.write_text(program)
            try:
                completed = subprocess.run(
                    ["Singular", "-q", str(path)],
                    check=False,
                    text=True,
                    capture_output=True,
                    timeout=args.timeout,
                )
            except subprocess.TimeoutExpired as exc:
                if exc.stdout:
                    print(exc.stdout.decode() if isinstance(exc.stdout, bytes) else exc.stdout, end="")
                raise SystemExit(f"Singular timed out after {args.timeout}s") from None
        print(completed.stdout, end="")
        if completed.stderr:
            print(completed.stderr, end="")
        raise SystemExit(completed.returncode)


if __name__ == "__main__":
    main()

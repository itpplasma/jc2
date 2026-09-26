#!/usr/bin/env python3
"""Bounded finite-field Groebner probe for the quartic R21--R27 fiber ideal.

This is discovery-only: a unit ideal modulo p is not reported as a Q result.
"""
from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import shutil
import subprocess
import time

import sympy as sp


def build_equations():
    z = sp.symbols("z")
    xs = sp.symbols("f2:9")
    f = [sp.Integer(1), sp.Integer(2), *xs]
    f5 = sp.Poly(sum(f[i] * z**i for i in range(9)) ** 5, z)
    # R2 (the z^2 coefficient) uniquely determines g2.
    g = [sp.Integer(1), sp.Integer(5), (5 * xs[0] + 15) / 2] + [sp.Integer(0)] * 18
    for m in range(3, 21):
        cross = sum(g[i] * g[m - i] for i in range(1, m))
        g[m] = sp.expand((f5.nth(m) - cross) / 2)

    c = sp.Rational(1, 2**52 * 3**13)
    equations = []
    for m in range(21, 28):
        g2 = sum(g[i] * g[m - i] for i in range(1, 21) if 1 <= m - i <= 20)
        row = sp.expand(g2 - f5.nth(m))
        if m == 26:
            row -= c
        elif m == 27:
            row -= c * sp.Rational(57, 16)
        equations.append(sp.Poly(row, *xs))
    return xs, equations


def singular_poly(poly: sp.Poly, p: int) -> str:
    terms = []
    for monomial, coefficient in poly.terms():
        q = sp.Rational(coefficient)
        n = (int(q.p) * pow(int(q.q), -1, p)) % p
        factors = [str(n)]
        factors.extend(
            f"f{i}^{power}"
            for i, power in zip(range(2, 9), monomial)
            if power
        )
        terms.append("*".join(factors))
    return "(" + "+".join(terms or ["0"]) + ")"


def check_fixed_prefix_specialization(xs, equations) -> None:
    """Cross-check the f2=7/4 slice against the reviewed R21--R28 builder."""
    repo = Path(__file__).resolve().parents[6]
    control_path = repo / (
        "research/jobs/W16/delta-one-survivor-lifts/quartic-two-simple/"
        "continuation-r28-fiber-obstruction-20260925/verify_r28_fiber.py"
    )
    spec = importlib.util.spec_from_file_location("reviewed_r28_builder", control_path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"cannot load fixed-prefix control: {control_path}")
    control = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(control)
    f2 = xs[0]
    for j in range(7):
        specialized = sp.Poly(
            equations[j].as_expr().subs(f2, sp.Rational(7, 4)), *xs[1:]
        )
        reference = control.equations[j]
        if specialized != reference:
            raise SystemExit(f"fixed-prefix cross-check failed at R{21+j}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("prime", type=int)
    parser.add_argument("--algorithm", choices=("std", "slimgb"), default="std")
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    p = args.prime
    if p in (2, 3):
        raise SystemExit("p must not divide the fixed rational denominators 2 or 3")
    if not sp.isprime(p):
        raise SystemExit("prime must be prime")
    singular = shutil.which("Singular")
    if singular is None:
        raise SystemExit("Singular is required")

    started = time.monotonic()
    xs, equations = build_equations()
    build_seconds = time.monotonic() - started
    check_fixed_prefix_specialization(xs, equations)
    print("PASS exact f2=7/4 specialization matches reviewed R21-R27 builder", flush=True)
    if args.check_only:
        return
    lines = [f"ring r={p},(f2,f3,f4,f5,f6,f7,f8),dp;"]
    lines += [
        f"poly e{m}={singular_poly(equations[m - 21], p)};"
        for m in range(21, 28)
    ]
    lines += [
        "ideal I=e21,e22,e23,e24,e25,e26,e27;",
        f"I={args.algorithm}(I);",
        'print("BASIS_SIZE "+string(size(I)));',
        'print("ONE_REMAINDER "+string(reduce(1,I)));',
        "quit;",
    ]
    print(f"START prime={p} algorithm={args.algorithm} build_seconds={build_seconds:.1f}", flush=True)
    try:
        run = subprocess.run(
            [singular, "-q"], input="\n".join(lines) + "\n", text=True,
            capture_output=True, check=True, timeout=args.timeout,
        )
    except subprocess.TimeoutExpired:
        print(f"TIMEOUT prime={p} algorithm={args.algorithm} seconds={args.timeout}")
        return
    elapsed = time.monotonic() - started
    print(f"DONE prime={p} algorithm={args.algorithm} elapsed_seconds={elapsed:.1f}")
    print(run.stdout.strip())
    if run.stderr.strip():
        print("STDERR:", run.stderr.strip()[:1000])
    if "ONE_REMAINDER 0" in run.stdout:
        print("LIMIT: modular unit only; no characteristic-zero conclusion.")
    else:
        print("LIMIT: modular nonunit only; no characteristic-zero conclusion.")


if __name__ == "__main__":
    main()

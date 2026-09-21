#!/usr/bin/env python3
"""Exact bounded search for collar-integral Poisson-bracket obstructions.

This is a discovery instrument, not a proof of a universal statement.
All linear algebra is over QQ using SymPy.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

import sympy as sp

x, y, t, z = sp.symbols("x y t z")


def monomials_xy(degree: int):
    return [x**i * y**j for j in range(degree + 1) for i in range(degree + 1 - j)]


def coeff_dict(expr, variables):
    poly = sp.Poly(sp.expand(expr), *variables, domain=sp.QQ)
    return {mon: sp.Rational(c) for mon, c in poly.terms()}


def collar_negative_rows(mons, a: int, g):
    """Matrix whose kernel is the degree-bounded collar-integral space."""
    expanded = []
    keys = set()
    for mon in mons:
        e = sp.expand(mon.subs({x: 1 / t, y: g + t ** (a + 1) * z}))
        terms = {}
        for term in sp.Add.make_args(e):
            powers = term.as_powers_dict()
            et = int(powers.get(t, 0))
            ez = int(powers.get(z, 0))
            coeff = sp.Rational(term / (t**et * z**ez))
            if et < 0:
                terms[(et, ez)] = terms.get((et, ez), 0) + coeff
                keys.add((et, ez))
        expanded.append(terms)
    keys = sorted(keys)
    return sp.Matrix([[expanded[j].get(k, 0) for j in range(len(mons))] for k in keys]), keys


def vector_to_poly(v, mons):
    return sp.expand(sum(v[i] * mons[i] for i in range(len(mons))))


def bracket(f, h):
    return sp.expand(sp.diff(f, x) * sp.diff(h, y) - sp.diff(f, y) * sp.diff(h, x))


@dataclass
class CaseResult:
    a: int
    degree: int
    g_coeffs: list[int]
    ambient_dim: int
    integral_dim: int
    bracket_count: int
    bracket_rank: int
    augmented_rank: int
    constant_in_span: bool
    witness: dict | None


def run_case(a: int, degree: int, g_coeffs: list[int], mutate: str = "none") -> CaseResult:
    g = sum(sp.Integer(c) * t ** (i + 2) for i, c in enumerate(g_coeffs))
    mons = monomials_xy(degree)
    rows, _ = collar_negative_rows(mons, a, g)
    basis_vecs = rows.nullspace()
    basis = [vector_to_poly(v, mons) for v in basis_vecs]
    brackets = [bracket(f, h) for f, h in combinations(basis, 2)]

    if mutate == "drop_integrality":
        basis = mons
        brackets = [bracket(f, h) for f, h in combinations(basis, 2)]
    elif mutate == "zero_constant":
        brackets = [sp.expand(b - b.subs({x: 0, y: 0})) for b in brackets]

    out_mons = monomials_xy(max(0, 2 * degree - 2))
    index = {sp.Poly(m, x, y).monoms()[0]: i for i, m in enumerate(out_mons)}
    cols = []
    for b in brackets:
        vec = [sp.Rational(0)] * len(out_mons)
        for mon, c in coeff_dict(b, (x, y)).items():
            vec[index[mon]] = c
        cols.append(vec)
    mat = sp.Matrix.hstack(*[sp.Matrix(c) for c in cols]) if cols else sp.zeros(len(out_mons), 0)
    one = sp.zeros(len(out_mons), 1)
    one[index[(0, 0)], 0] = 1
    rank = mat.rank()
    augmented = mat.row_join(one).rank()
    inside = rank == augmented

    witness = None
    if not inside:
        # A left-null vector annihilating all bracket columns but not 1.
        for ell in mat.T.nullspace():
            pairing = (ell.T * one)[0]
            if pairing:
                ell = ell / pairing
                support = {}
                for i, c in enumerate(ell):
                    if c:
                        support[str(sp.Poly(out_mons[i], x, y).monoms()[0])] = str(c)
                witness = support
                break

    return CaseResult(
        a=a,
        degree=degree,
        g_coeffs=g_coeffs,
        ambient_dim=len(mons),
        integral_dim=len(basis_vecs),
        bracket_count=len(brackets),
        bracket_rank=rank,
        augmented_rank=augmented,
        constant_in_span=inside,
        witness=witness,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-a", type=int, default=6)
    ap.add_argument("--max-degree", type=int, default=10)
    ap.add_argument("--mutation", choices=["none", "drop_integrality", "zero_constant"], default="none")
    ap.add_argument("--output")
    args = ap.parse_args()

    cases = []
    # For each a, include every possible first collar order m, plus one dense
    # signed profile.  Coefficients are c_2,...,c_a.
    for a in range(2, args.max_a + 1):
        profiles = []
        for m in range(2, a + 1):
            profiles.append([0] * (m - 2) + [1])
        profiles.append([(-1) ** j * (j + 1) for j in range(a - 1)])
        for coeffs in profiles:
            for degree in range(2, args.max_degree + 1):
                cases.append(run_case(a, degree, coeffs, args.mutation).__dict__)

    payload = {
        "schema": 1,
        "arithmetic": "QQ exact via SymPy",
        "sympy": sp.__version__,
        "mutation": args.mutation,
        "cases": cases,
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    text = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()

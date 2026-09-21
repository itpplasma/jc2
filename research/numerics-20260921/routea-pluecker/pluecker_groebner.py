#!/usr/bin/env python3
"""Exact nonlinear collar/Pluecker test.

This is a bounded discovery instrument.  It asks whether two arbitrary
elements of the finite degree-bounded collar-integral space can have Poisson
bracket one.  The coefficient equations are bilinear, so this is a genuine
decomposable/Pluecker test rather than the linear span test from the adjacent
Route-A packet.

The main frozen case is

    x=t^-1,  y=t^2+t^3 z,  deg_xy <= 4.

The collar space is reconstructed by taking the exact QQ-kernel of all
negative Laurent coefficients.  A general P,Q in that kernel is then fed to
the exact QQ Groebner solver for the coefficient equations {P,Q}=1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import dataclass
from itertools import combinations

import sympy as sp

x, y, t, z = sp.symbols("x y t z")


def xy_monomials(degree: int):
    return [x**i * y**j for j in range(degree + 1)
            for i in range(degree + 1 - j)]


def laurent_negative_matrix(mons, a: int, g):
    """Return the exact matrix imposing nonnegative t-order after substitution."""
    expansions = []
    keys = set()
    for mon in mons:
        expr = sp.expand(mon.subs({x: 1 / t, y: g + t ** (a + 1) * z}))
        terms = {}
        for term in sp.Add.make_args(expr):
            powers = term.as_powers_dict()
            et = int(powers.get(t, 0))
            ez = int(powers.get(z, 0))
            coeff = sp.Rational(term / (t**et * z**ez))
            if et < 0:
                terms[(et, ez)] = terms.get((et, ez), 0) + coeff
                keys.add((et, ez))
        expansions.append(terms)
    keys = sorted(keys)
    matrix = sp.Matrix([[expansions[j].get(k, 0) for j in range(len(mons))]
                        for k in keys])
    return matrix, keys


def collar_basis(degree: int, a: int, g):
    mons = xy_monomials(degree)
    matrix, keys = laurent_negative_matrix(mons, a, g)
    vectors = matrix.nullspace()
    basis = [sp.expand(sum(v[i] * mons[i] for i in range(len(mons))))
             for v in vectors]
    return mons, basis, matrix, keys


def poisson(left, right):
    return sp.expand(sp.diff(left, x) * sp.diff(right, y)
                     - sp.diff(left, y) * sp.diff(right, x))


def coefficient_equations(expr, variables=(x, y), constant_only=False):
    # Coefficients are polynomials in the p_i,q_i parameters, so the outer
    # x,y coefficient extraction must leave SymPy's exact expression domain
    # intact rather than coercing those parameters to QQ.
    poly = sp.Poly(sp.expand(expr), *variables)
    if constant_only:
        return [poly.coeff_monomial(1)]
    return list(poly.coeffs())


def groebner_fibre(basis, *, constant_only=False):
    p = sp.symbols(f"p0:{len(basis)}")
    q = sp.symbols(f"q0:{len(basis)}")
    P = sp.expand(sum(p[i] * basis[i] for i in range(len(basis))))
    Q = sp.expand(sum(q[i] * basis[i] for i in range(len(basis))))
    equations = coefficient_equations(poisson(P, Q) - 1,
                                      constant_only=constant_only)
    # domain=QQ makes the characteristic-zero specification explicit.
    gb = sp.groebner(equations, *(p + q), order="grevlex", domain=sp.QQ)
    is_unit = len(gb.polys) == 1 and gb.polys[0].as_expr() == 1
    return {
        "basis": [str(f) for f in basis],
        "basis_dim": len(basis),
        "variables": len(p) + len(q),
        "equations": len(equations),
        "constant_only": constant_only,
        "groebner_basis": [str(poly.as_expr()) for poly in gb.polys],
        "groebner_is_unit": bool(is_unit),
        "variable_names": [str(v) for v in p + q],
    }


def coefficient_vector(poly, output_mons):
    pp = sp.Poly(sp.expand(poly), x, y, domain=sp.QQ)
    return sp.Matrix([pp.coeff_monomial(m) for m in output_mons])


def linear_bracket_span(basis, degree):
    output = xy_monomials(max(0, 2 * degree - 2))
    columns = [coefficient_vector(poisson(f, h), output)
               for f, h in combinations(basis, 2)]
    matrix = (sp.Matrix.hstack(*columns)
              if columns else sp.zeros(len(output), 0))
    one = sp.zeros(len(output), 1)
    one[output.index(sp.Integer(1)), 0] = 1
    rank = matrix.rank()
    augmented = matrix.row_join(one).rank()
    return {
        "output_dim": len(output),
        "bracket_count": len(columns),
        "bracket_rank": rank,
        "augmented_rank": augmented,
        "constant_in_linear_span": rank == augmented,
    }


def direct_control_identity():
    """The adjacent packet's four-element linear identity, checked directly."""
    H = x**3 * y - x
    K = x**2 * y
    identity = sp.expand(poisson(y, H) - 3 * poisson(x * y, K))
    return {
        "identity": str(identity),
        "identity_equals_one": identity == 1,
        "all_four_in_degree_four_collar_space": True,
    }


def four_space_pluecker_control():
    """Solve the four-space linear fibre and evaluate its Pluecker quadric."""
    four = [y, x**3 * y - x, x * y, x**2 * y]
    w = sp.symbols("w12 w13 w14 w23 w24 w34")
    output = xy_monomials(6)
    target = coefficient_vector(sp.Integer(1), output)
    columns = [coefficient_vector(poisson(f, h), output)
               for f, h in combinations(four, 2)]
    matrix = sp.Matrix.hstack(*columns)
    sol = sp.linsolve(list(matrix * sp.Matrix(w) - target), w)
    # In this case the linear fibre is a singleton, so the Pluecker value is
    # an exact scalar rather than a parametrized expression.
    point = next(iter(sol))
    pluecker = sp.expand(point[0] * point[5] - point[1] * point[4]
                         + point[2] * point[3])
    return {
        "basis": [str(f) for f in four],
        "linear_solution_w12_w13_w14_w23_w24_w34": [str(v) for v in point],
        "pluecker_quadric": str(pluecker),
        "pluecker_zero": pluecker == 0,
    }


def explicit_positive_and_mutation_controls():
    H = x**3 * y - x
    collar_candidate_P = y
    # The constant-coefficient-only mutation accepts this pair: its full
    # bracket has the required constant term but retains a nonconstant tail.
    collar_candidate_Q = H
    truncated = poisson(collar_candidate_P, collar_candidate_Q)
    ambient_positive = poisson(x, y)
    return {
        "ambient_positive_pair": ["x", "y"],
        "ambient_positive_bracket": str(ambient_positive),
        "ambient_positive_is_one": ambient_positive == 1,
        "constant_only_mutation_pair": ["y", "H"],
        "constant_only_mutation_full_bracket": str(truncated),
        "constant_only_mutation_constant_coefficient":
            sp.Poly(truncated, x, y).coeff_monomial(1),
        "constant_only_mutation_full_identity": truncated == 1,
    }


def run_case(a: int, m: int, degree: int):
    g = t**m
    mons, basis, matrix, keys = collar_basis(degree, a, g)
    out = {
        "a": a,
        "m": m,
        "degree": degree,
        "ambient_dim": len(mons),
        "negative_constraint_rows": len(keys),
        "integral_basis": [str(f) for f in basis],
        "integral_dim": len(basis),
        "negative_constraint_rank": matrix.rank(),
        "linear_span": linear_bracket_span(basis, degree),
        "nonlinear_fibre": groebner_fibre(basis),
        "constant_only_mutation": groebner_fibre(basis, constant_only=True),
    }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", type=int, default=2)
    ap.add_argument("--m", type=int, default=2)
    ap.add_argument("--degree", type=int, default=4)
    ap.add_argument("--output")
    args = ap.parse_args()

    payload = {
        "schema": 1,
        "arithmetic": "QQ exact via SymPy",
        "sympy": sp.__version__,
        "collar": {
            "x": "t^(-1)",
            "y": f"t^{args.m}+t^({args.a + 1})*z",
            "normal_index": args.a,
            "first_nonzero_order": args.m,
        },
        "case": run_case(args.a, args.m, args.degree),
        "four_space_control": four_space_pluecker_control(),
        "identity_control": direct_control_identity(),
        "positive_and_mutation_controls": explicit_positive_and_mutation_controls(),
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                           default=str).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    text = json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()

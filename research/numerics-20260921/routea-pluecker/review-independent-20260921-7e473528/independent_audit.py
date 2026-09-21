#!/usr/bin/env python3
"""Clean-room audit of the bounded Route-A decomposable-bracket test.

This oracle reconstructs the Laurent kernel with Fraction arithmetic and
builds the Poisson coefficient equations from exponent pairs.  It does not
import either packet implementation or its Sage oracle.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import combinations

import sympy as sp


def monomials(degree: int):
    return [(i, j) for j in range(degree + 1)
            for i in range(degree + 1 - j)]


def add_fraction(dst, key, value):
    dst[key] = dst.get(key, Fraction(0)) + value
    if not dst[key]:
        del dst[key]


def substituted_monomial(i: int, j: int, a: int, m: int):
    """Expansion of x^i y^j at x=t^-1, y=t^m+t^(a+1)z."""
    out = {}
    for q in range(j + 1):
        exponent = -i + m * (j - q) + (a + 1) * q
        add_fraction(out, (exponent, q), Fraction(sp.binomial(j, q)))
    return out


def rref(rows, columns):
    """Reduced row echelon form over Q, with pivot column indices."""
    a = [[Fraction(v) for v in row] for row in rows]
    pivot_columns = []
    row = 0
    for col in range(columns):
        pivot = next((r for r in range(row, len(a)) if a[r][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        scale = a[row][col]
        a[row] = [v / scale for v in a[row]]
        for other in range(len(a)):
            if other == row or not a[other][col]:
                continue
            scale = a[other][col]
            a[other] = [u - scale * v for u, v in zip(a[other], a[row])]
        pivot_columns.append(col)
        row += 1
        if row == len(a):
            break
    return a, pivot_columns


def collar_basis(degree: int, a: int, m: int):
    mons = monomials(degree)
    expansions = [substituted_monomial(i, j, a, m) for i, j in mons]
    keys = sorted({key for expansion in expansions for key in expansion
                   if key[0] < 0})
    rows = [[expansion.get(key, Fraction(0)) for expansion in expansions]
            for key in keys]
    reduced, pivots = rref(rows, len(mons))
    free = [col for col in range(len(mons)) if col not in pivots]
    vectors = []
    for free_col in free:
        vector = [Fraction(0)] * len(mons)
        vector[free_col] = Fraction(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_col]
        vectors.append(vector)
    basis = []
    for vector in vectors:
        poly = {(i, j): coefficient for (i, j), coefficient
                in zip(mons, vector) if coefficient}
        basis.append(poly)
    return mons, keys, rows, basis


def polynomial_add(dst, key, value):
    dst[key] = sp.expand(dst.get(key, 0) + value)
    if dst[key] == 0:
        del dst[key]


def bracket(left, right):
    """Return {left,right}=left_x right_y-left_y right_x."""
    out = {}
    for (i, j), left_coefficient in left.items():
        for (k, ell), right_coefficient in right.items():
            if i and ell:
                polynomial_add(out, (i - 1 + k, j + ell - 1),
                               left_coefficient * right_coefficient * i * ell)
            if j and k:
                polynomial_add(out, (i + k - 1, j - 1 + ell),
                               -left_coefficient * right_coefficient * j * k)
    return out


def source_expression(poly, coefficients):
    out = {}
    for (i, j), coefficient in poly.items():
        polynomial_add(out, (i, j), coefficient)
    return out


def symbolic_system(basis, constant_only=False):
    count = len(basis)
    p = sp.symbols(f"p0:{count}")
    q = sp.symbols(f"q0:{count}")
    P = {}
    Q = {}
    for index, poly in enumerate(basis):
        for monomial, coefficient in poly.items():
            polynomial_add(P, monomial, p[index] * sp.Rational(coefficient.numerator,
                                                               coefficient.denominator))
            polynomial_add(Q, monomial, q[index] * sp.Rational(coefficient.numerator,
                                                               coefficient.denominator))
    determinant = bracket(P, Q)
    if constant_only:
        equations = [sp.expand(determinant.get((0, 0), 0) - 1)]
    else:
        keys = sorted(set(determinant) | {(0, 0)})
        equations = [sp.expand(determinant.get(key, 0) -
                               (1 if key == (0, 0) else 0)) for key in keys]
        equations = [equation for equation in equations if equation != 0]
    return p + q, equations, determinant


def polynomial_to_string(poly):
    terms = []
    for (i, j), coefficient in sorted(poly.items(), key=lambda item: item[0]):
        monomial = []
        if i:
            monomial.append("x" if i == 1 else f"x^{i}")
        if j:
            monomial.append("y" if j == 1 else f"y^{j}")
        label = " ".join(monomial) or "1"
        terms.append(f"{coefficient}*{label}")
    return " + ".join(terms) if terms else "0"


def bracket_span(basis):
    columns = []
    keys = sorted({key for left, right in combinations(basis, 2)
                   for key in bracket(left, right)} | {(0, 0)})
    index = {key: position for position, key in enumerate(keys)}
    for left, right in combinations(basis, 2):
        vector = [0] * len(keys)
        for key, value in bracket(left, right).items():
            vector[index[key]] = value
        columns.append(vector)
    matrix = sp.Matrix(columns).T if columns else sp.zeros(len(keys), 0)
    target = sp.zeros(len(keys), 1)
    if (0, 0) in index:
        target[index[(0, 0)], 0] = 1
    return {
        "output_terms": len(keys),
        "bracket_count": len(columns),
        "bracket_rank": int(matrix.rank()),
        "augmented_rank": int(matrix.row_join(target).rank()),
        "constant_in_span": matrix.rank() == matrix.row_join(target).rank(),
    }


def four_space_control():
    # The four functions displayed in the packet, ordered as (y,H,xy,K).
    one = Fraction(1)
    four = [
        {(0, 1): one},
        {(3, 1): one, (1, 0): -one},
        {(1, 1): one},
        {(2, 1): one},
    ]
    keys = sorted({key for left, right in combinations(four, 2)
                   for key in bracket(left, right)} | {(0, 0)})
    index = {key: position for position, key in enumerate(keys)}
    cols = []
    for left, right in combinations(four, 2):
        value = bracket(left, right)
        cols.append([value.get(key, 0) for key in keys])
    matrix = sp.Matrix(cols).T
    target = sp.zeros(len(keys), 1)
    target[index[(0, 0)], 0] = 1
    solution = next(iter(sp.linsolve(list(matrix * sp.Matrix(sp.symbols("w12 w13 w14 w23 w24 w34")) - target),
                          sp.symbols("w12 w13 w14 w23 w24 w34"))))
    pluecker = sp.expand(solution[0] * solution[5] - solution[1] * solution[4]
                         + solution[2] * solution[3])
    return {
        "brackets": [polynomial_to_string(bracket(left, right))
                     for left, right in combinations(four, 2)],
        "linear_solution": [str(value) for value in solution],
        "pluecker": str(pluecker),
        "pluecker_zero": pluecker == 0,
    }


def run(degree=4, a=2, m=2):
    mons, negative_keys, rows, basis = collar_basis(degree, a, m)
    variables, equations, determinant = symbolic_system(basis)
    groebner = sp.groebner(equations, *variables, order="grevlex", domain=sp.QQ)
    c_variables, c_equations, c_det = symbolic_system(basis, constant_only=True)
    c_groebner = sp.groebner(c_equations, *c_variables,
                              order="grevlex", domain=sp.QQ)
    # A direct mutation oracle: dropping the collar constraints admits (x,y),
    # while keeping only the constant coefficient admits (y,x^3*y-x) but not
    # the full identity.
    H = {(3, 1): Fraction(1), (1, 0): Fraction(-1)}
    y = {(0, 1): Fraction(1)}
    mutated_pair_bracket = bracket(y, H)
    ambient_pair_bracket = bracket({(1, 0): Fraction(1)}, y)
    return {
        "ambient_monomials": len(mons),
        "negative_constraint_terms": negative_keys,
        "constraint_rank": len(rref(rows, len(mons))[1]),
        "basis_dimension": len(basis),
        "basis": [polynomial_to_string(poly) for poly in basis],
        "linear_span": bracket_span(basis),
        "equation_count": len(equations),
        "variable_count": len(variables),
        "groebner_is_unit": len(groebner.polys) == 1 and groebner.polys[0].as_expr() == 1,
        "groebner_basis": [str(poly.as_expr()) for poly in groebner.polys],
        "constant_only_groebner_is_unit": len(c_groebner.polys) == 1 and c_groebner.polys[0].as_expr() == 1,
        "constant_only_groebner_basis": [str(poly.as_expr()) for poly in c_groebner.polys],
        "mutation_constant_pair": {
            "bracket": polynomial_to_string(mutated_pair_bracket),
            "constant_coefficient": str(mutated_pair_bracket.get((0, 0), 0)),
            "full_identity": mutated_pair_bracket == {(0, 0): 1},
        },
        "mutation_drop_integrality": {
            "ambient_pair": ["x", "y"],
            "bracket": polynomial_to_string(ambient_pair_bracket),
            "full_identity": ambient_pair_bracket == {(0, 0): 1},
        },
        "four_space": four_space_control(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--a", type=int, default=2)
    parser.add_argument("--m", type=int, default=2)
    parser.add_argument("--degree", type=int, default=4)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    payload = {"schema": 1, "arithmetic": "Fraction kernel + SymPy QQ Groebner",
               "case": run(args.degree, args.a, args.m)}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"),
                           default=str).encode()
    payload["payload_sha256"] = hashlib.sha256(canonical).hexdigest()
    with open(args.output, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True, default=str)
        handle.write("\n")


if __name__ == "__main__":
    main()

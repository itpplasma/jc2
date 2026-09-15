#!/usr/bin/env python3
"""Exact controls for note 06's horizontal-jet/local-cohomology theorem.

The all-order proof is in note 06. These finite checks do not establish
H9/H10 nonvanishing. Dependency: check_integral_marked_complex.py.
"""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import json
import sympy as s
from check_integral_marked_complex import COUNTS, equal, require, jac, x, y


def divisible(category: str, name: str, numerator, denominator):
    """Return a polynomial quotient only after exact polynomial division."""
    quotient, remainder = s.Poly(numerator, x, y).div(s.Poly(denominator, x, y))
    require(category, name, remainder.is_zero)
    return quotient.as_expr()


def lift(separator, minimum_order: int):
    e = s.Poly(separator, x, y)
    order = 1
    while order < minimum_order:
        e = 3*e**2 - 2*e**3
        order *= 2
    return e.as_expr(), order


def main() -> None:
    category = "horizontal_idempotents"
    E, f = s.symbols("E f")
    phi = 3*E**2-2*E**3
    equal(category,"lifting_difference",phi-E,-(2*E-1)*(E**2-E))
    equal(category,"squared_error",phi**2-phi,(E**2-E)**2*(4*E**2-4*E-3))
    for b in range(1,4):
        Z = 1+x**b*y
        P = x*Z
        for k in range(1,5):
            e, order = lift(Z,k)
            divisible(category,f"idempotent_b{b}_k{k}",e*e-e,P**k)
            source = divisible(category,f"horizontal_b{b}_k{k}",jac(P,e),P**k)
            require(category,f"literal_polynomial_b{b}_k{k}",source.is_polynomial(x,y))
            equal(category,f"source_boundary_b{b}_k{k}",P**k*source,jac(P,e))
            equal(category,f"component_one_b{b}_k{k}",e.subs(x,0),1)
            equal(category,f"component_zero_b{b}_k{k}",e.subs(y,-1/x**b))
            e_next, unused = lift(Z,k+1)
            divisible(category,f"compatible_jets_b{b}_k{k}",e_next-e,P**k)
            for j in range(k):
                divisible(category,f"all_horizontal_modes_b{b}_k{k}_j{j}",
                          jac(P,P**j*e),P**k)
        eb, order = lift(Z,b)
        divisible(category,f"exact_source_coordinate_b{b}",Z**b-eb,P**b)
        # The residue dual has exactly the required order; no pole-free selector.
        equal(category,f"source_residue_b{b}",s.expand(f**(-b)*f**(b-1)/b).coeff(f,-1),s.Rational(1,b))
    for k in range(1,8):
        pairing=s.Matrix(k,k,lambda i,j: s.expand(f**(-i-1)*f**j).coeff(f,-1))
        require(category,f"perfect_principal_parts_pairing_{k}",pairing==s.eye(k))
    directory=Path(__file__).resolve().parent
    files=(Path(__file__).name,"check_integral_marked_complex.py")
    print(json.dumps({"status":"PASS","checks":sum(COUNTS.values()),"failures":0,
                      "categories":dict(COUNTS),"sympy_version":s.__version__,
                      "sha256":{name:sha256((directory/name).read_bytes()).hexdigest() for name in files},
                      "scope":"Finite exact controls for the written all-order theorem; not JC2"},
                     sort_keys=True,indent=2))


if __name__ == "__main__":
    main()

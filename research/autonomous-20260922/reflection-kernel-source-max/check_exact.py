#!/usr/bin/env python3
"""Exact eliminations for one finite ramified plane-map control.

Field: Q[a]/(27*a**6-90*a**2-40), with the positive root selected in prose.
All eliminations are over Q. No localization or denominator saturation is
needed: denominators are nonzero rational constants, and the degree-six
lift equation already forces the proposed affine multiplier to be nonzero.
"""

import sys

import sympy as sp


def require(condition, message):
    if not condition:
        raise AssertionError(message)
    print(f"PASS {message}")


z, a, v, affine_a, affine_b = sp.symbols("z a v affine_a affine_b")
relation = 27 * a**6 - 90 * a**2 - 40
p = (
    z**6 / sp.Integer(6)
    - a * z**5 / sp.Integer(5)
    - z**4 / sp.Integer(3)
    + a * z**3 / sp.Integer(3)
    + z**2 / sp.Integer(6)
)


def reduce_parameter(expression):
    return sp.rem(sp.expand(expression), relation, a)


print(f"Python {sys.version.split()[0]}; SymPy {sp.__version__}")
require(
    relation.subs(a, sp.Rational(7, 5)) < 0
    and relation.subs(a, sp.Rational(3, 2)) > 0,
    "the stated rational interval brackets a positive parameter root",
)
require(sp.gcd(relation, sp.diff(relation, a)) == 1, "parameter roots are simple")

# This uses elimination from the original polynomial, rather than the
# proof's list of five critical points or its paired-value calculation.
raw_resultant = sp.resultant(sp.diff(p, z), p - v, z)
critical_values = reduce_parameter(raw_resultant)
require(sp.degree(critical_values, v) == 5, "five finite critical values counted")
require(
    reduce_parameter(critical_values + critical_values.subs(v, -v)) == 0,
    "the critical-value divisor is reflection invariant",
)
require(
    sp.gcd(relation, sp.discriminant(critical_values, v)) == 1,
    "all five critical values are distinct at every parameter root",
)
require(
    sp.gcd(relation, sp.discriminant(sp.diff(p, z), z)) == 1,
    "all five critical points are simple at every parameter root",
)

# A separate elimination uses all original affine-lift coefficient
# equations; it does not import the centred-coefficient proof.
lift_equations = sp.Poly(p.subs(z, affine_a * z + affine_b) + p, z).all_coeffs()
lift_ideal = sp.groebner(
    [relation, *lift_equations], affine_b, affine_a, a, domain=sp.QQ
)
require(list(lift_ideal) == [1], "the complete affine-lift equations have no solution")

# Positive mutation: a polynomial source and symmetric branching can also
# admit a lift. Work over the exact algebra Q[A]/(A**6+1).
monomial = z**6
require(
    sp.rem(monomial.subs(z, affine_a * z) + monomial, affine_a**6 + 1, affine_a)
    == 0,
    "the monomial positive control has its expected reflected lift",
)
monomial_ideal = sp.groebner(
    sp.Poly(monomial.subs(z, affine_a * z + affine_b) + monomial, z).all_coeffs(),
    affine_b,
    affine_a,
    domain=sp.QQ,
)
require(list(monomial_ideal) != [1], "the no-lift elimination accepts the positive control")

# Mutate the original coefficients before imposing the parameter relation.
mutated = raw_resultant.subs(a, 2)
require(
    sp.expand(mutated + mutated.subs(v, -v)) != 0,
    "the unconstrained coefficient mutation loses branch reflection symmetry",
)
require(sp.degree(sp.diff(p, z), z) == 5, "the control is ramified and is not Keller")
print("PASS exact finite polynomial-source control; no Keller-profile exclusion claimed")

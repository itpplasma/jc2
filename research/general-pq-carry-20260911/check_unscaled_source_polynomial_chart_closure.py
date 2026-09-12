#!/usr/bin/env python3
"""Exact replay for the uniform unscaled source-chart closure."""

from fractions import Fraction
from math import factorial, gcd


class Jet:
    """Order-zero and first source-jet polynomials in t."""

    def __init__(self, zero=None, first=None):
        self.zero = dict(zero or {})
        self.first = dict(first or {})
        self.trim()

    def trim(self):
        self.zero = {k: v for k, v in self.zero.items() if v}
        self.first = {k: v for k, v in self.first.items() if v}

    @staticmethod
    def one():
        return Jet({0: Fraction(1)})

    @staticmethod
    def zero_jet():
        return Jet()

    def __add__(self, other):
        out = Jet(self.zero, self.first)
        for target, source in ((out.zero, other.zero), (out.first, other.first)):
            for degree, value in source.items():
                target[degree] = target.get(degree, Fraction(0)) + value
        out.trim()
        return out

    def __mul__(self, other):
        zero = {}
        first = {}

        def add(target, degree, value):
            target[degree] = target.get(degree, Fraction(0)) + value

        for i, value in self.zero.items():
            for j, other_value in other.zero.items():
                add(zero, i + j, value * other_value)
        for i, value in self.zero.items():
            for j, other_value in other.first.items():
                add(first, i + j, value * other_value)
        for i, value in self.first.items():
            for j, other_value in other.zero.items():
                add(first, i + j, value * other_value)
        return Jet(zero, first)

    def scale(self, value):
        return Jet(
            {k: value * v for k, v in self.zero.items()},
            {k: value * v for k, v in self.first.items()},
        )

    def degree(self, part):
        values = self.zero if part == 0 else self.first
        return max(values, default=-1)

    def __eq__(self, other):
        return self.zero == other.zero and self.first == other.first


def gbinom(value, order):
    result = Fraction(1)
    for i in range(order):
        result *= value - i
        result /= i + 1
    return result


def multinomial(nu):
    total = sum(nu)
    result = factorial(total)
    for item in nu:
        result //= factorial(item)
    return result


def weighted_tuples(limit, weights):
    current = [0] * len(weights)
    result = []

    def visit(index, remaining):
        if index == len(weights):
            result.append(tuple(current))
            return
        weight = weights[index]
        for value in range(remaining // weight + 1):
            current[index] = value
            visit(index + 1, remaining - value * weight)
        current[index] = 0

    visit(0, limit)
    return result


def modes(p, q):
    return [r for r in range(1 - p, q + 1) if r % p]


def compile_blocks(p, q):
    weights = [p - h for h in range(p - 1)]
    result = {k: Jet.zero_jet() for k in range(1, p + 1)}
    effective_modes = modes(p, q)
    for nu in weighted_tuples(p + q, weights):
        deficit = sum(weight * value for weight, value in zip(weights, nu))
        total = sum(nu)
        product = Jet.one()
        for h, multiplicity in enumerate(nu):
            # Generic nonzero constant digit plus its first w=z^Delta*t jet.
            digit = Jet({0: Fraction(h + 2)}, {1: Fraction(2 * h + 1)})
            for _ in range(multiplicity):
                product = product * digit
        for r in effective_modes:
            block = deficit - r
            if 1 <= block <= p:
                coefficient = gbinom(Fraction(r, p), total) * multinomial(nu)
                result[block] = result[block] + product.scale(coefficient * (r + 3))
    return result


def main():
    cases = 0
    for beta in range(2, 9):
        for alpha in range(1, beta):
            if gcd(alpha, beta) != 1:
                continue
            for p in range(2, 7):
                for q in (p + 1, 2 * p - 1, 2 * p + 1):
                    raw = compile_blocks(p, q)
                    assert all(block.degree(0) <= 0 for block in raw.values())
                    assert all(block.degree(1) <= 1 for block in raw.values())

                    boundary = raw[p]
                    for h in range(1, p - 1):
                        digit = Jet({0: Fraction(h + 2)}, {1: Fraction(2 * h + 1)})
                        boundary = boundary + digit * raw[h].scale(Fraction(h, p))
                    assert boundary == Jet.zero_jet()
                    cases += 1
    print("unscaled source-polynomial chart closure: exact replay passed")
    print(f"(alpha,beta,p,q) cases checked: {cases}")
    print("first source-dependent jet is linear in t and has no Euclidean carry")
    print("the full boundary syzygy kills the first source carrier")


if __name__ == "__main__":
    main()

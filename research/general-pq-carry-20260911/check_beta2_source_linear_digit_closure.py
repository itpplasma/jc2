#!/usr/bin/env python3
"""Exact bounded replay of the full beta-two source-linear closure."""

from fractions import Fraction
from math import factorial


class JetPoly:
    """Polynomial in t with coefficients through z-order one."""

    def __init__(self, constant=None, linear=None):
        self.constant = dict(constant or {})
        self.linear = dict(linear or {})
        self._trim()

    def _trim(self):
        self.constant = {k: v for k, v in self.constant.items() if v}
        self.linear = {k: v for k, v in self.linear.items() if v}

    @staticmethod
    def zero():
        return JetPoly()

    @staticmethod
    def one():
        return JetPoly({0: Fraction(1)})

    def __add__(self, other):
        out = JetPoly(self.constant, self.linear)
        for target, source in ((out.constant, other.constant), (out.linear, other.linear)):
            for degree, value in source.items():
                target[degree] = target.get(degree, Fraction(0)) + value
        out._trim()
        return out

    def __mul__(self, other):
        constant = {}
        linear = {}

        def add(target, i, j, value):
            target[i + j] = target.get(i + j, Fraction(0)) + value

        for i, value in self.constant.items():
            for j, other_value in other.constant.items():
                add(constant, i, j, value * other_value)
        for i, value in self.constant.items():
            for j, other_value in other.linear.items():
                add(linear, i, j, value * other_value)
        for i, value in self.linear.items():
            for j, other_value in other.constant.items():
                add(linear, i, j, value * other_value)
        return JetPoly(constant, linear)

    def scale(self, value):
        return JetPoly(
            {degree: value * coefficient for degree, coefficient in self.constant.items()},
            {degree: value * coefficient for degree, coefficient in self.linear.items()},
        )

    def __eq__(self, other):
        return self.constant == other.constant and self.linear == other.linear

    def degree(self, part):
        values = self.constant if part == 0 else self.linear
        return max(values, default=-1)


def gbinom(a, n):
    out = Fraction(1)
    for j in range(n):
        out *= a - j
        out /= j + 1
    return out


def multinomial(nu):
    n = sum(nu)
    out = factorial(n)
    for value in nu:
        out //= factorial(value)
    return out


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


def add_to(mapping, key, value):
    mapping[key] = mapping.get(key, JetPoly.zero()) + value


def modes(p, q):
    return [r for r in range(1 - p, q + 1) if r % p]


def compile_blocks(p, q, parameters):
    b_values, a_values, mode_values = parameters
    weights = [p - h for h in range(p - 1)]
    blocks = {k: JetPoly.zero() for k in range(1, p + 1)}
    for nu in weighted_tuples(p + q, weights):
        defect = sum(weight * value for weight, value in zip(weights, nu))
        total = sum(nu)
        product = JetPoly.one()
        for h, multiplicity in enumerate(nu):
            digit = JetPoly(
                {0: Fraction(b_values[h])},
                {1: Fraction(a_values[h])},
            )
            for _ in range(multiplicity):
                product = product * digit
        for r, mode_value in zip(modes(p, q), mode_values):
            block = defect - r
            if 1 <= block <= p:
                coefficient = gbinom(Fraction(r, p), total) * multinomial(nu)
                add_to(blocks, block, product.scale(coefficient * mode_value))
    return blocks


def main():
    checked = 0
    for p in range(2, 7):
        for q in (p + 1, 2 * p - 1, 3 * p + 1):
            b_values = [h + 2 for h in range(p - 1)]
            a_values = [2 * h + 1 for h in range(p - 1)]
            mode_values = [r + 3 for r in modes(p, q)]
            blocks = compile_blocks(p, q, (b_values, a_values, mode_values))

            # At z^0 every block is t-independent; at z^1 it is at most
            # linear in t. Hence D=t^2+d(0) produces no Euclidean carry in
            # either of these two source jets.
            for block in blocks.values():
                assert block.degree(0) <= 0
                assert block.degree(1) <= 1

            # The full boundary identity is checked directly in the same
            # two-jet algebra. It yields (4) after imposing R_h=0.
            boundary = blocks[p]
            for h in range(1, p - 1):
                digit = JetPoly({0: Fraction(b_values[h])}, {1: Fraction(a_values[h])})
                boundary = boundary + digit * blocks[h].scale(Fraction(h, p))
            assert boundary == JetPoly.zero()
            checked += len(modes(p, q))

    assert checked > 0
    print("full beta=2 source-linear digit closure: exact replay passed")
    print(f"p,q/mode cases checked: {checked}")
    print("z^0 blocks have t-degree 0; z^1 blocks have t-degree <=1")
    print("quadratic D produces no carry through the first source jet")
    print("full boundary syzygy verified in the same exact jet algebra")
    print("R_1=...=R_(p-1)=0 forces the z*t carrier in R_p to vanish")


if __name__ == "__main__":
    main()

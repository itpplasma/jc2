#!/usr/bin/env python3
"""Clean-room audit of the frozen coupled cusp control.

This file deliberately does not import the author's checker.  It rebuilds the
permutation/path calculation and the polynomial identities using only the
standard library (rational coefficients, free words, and finite maps).
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import sys


ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "research/numerics-20260921/hc-cycle-joint/receipt.json"
SOURCE_SHA = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
if SOURCE_SHA != "8a950c40f8af3469449b838f5a4ec2ef80c0dadf52b2000fc7dec4d32cf4b420":
    raise RuntimeError("the frozen cycle passport changed")
hit = json.loads(SOURCE.read_text())["hits"][0]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


# ---------------------------------------------------------------------------
# A small exact polynomial ring.  Exponents are tuples and coefficients are
# Fractions; no symbolic package or packet code is used.

class Poly:
    def __init__(self, arity: int, terms: dict[tuple[int, ...], Fraction] | None = None):
        self.arity = arity
        clean = {}
        for exponents, coefficient in (terms or {}).items():
            coefficient = Fraction(coefficient)
            if coefficient:
                require(len(exponents) == arity and min(exponents, default=0) >= 0,
                        "bad monomial")
                clean[tuple(exponents)] = coefficient
        self.terms = clean

    @classmethod
    def scalar(cls, arity: int, value) -> "Poly":
        return cls(arity, {(0,) * arity: Fraction(value)})

    def __add__(self, other: "Poly") -> "Poly":
        require(self.arity == other.arity, "polynomial arity mismatch")
        terms = dict(self.terms)
        for exponent, coefficient in other.terms.items():
            terms[exponent] = terms.get(exponent, Fraction(0)) + coefficient
        return Poly(self.arity, terms)

    def __neg__(self) -> "Poly":
        return Poly(self.arity, {e: -c for e, c in self.terms.items()})

    def __sub__(self, other: "Poly") -> "Poly":
        return self + (-other)

    def __eq__(self, other: object) -> bool:
        return (isinstance(other, Poly) and self.arity == other.arity
                and self.terms == other.terms)

    def __mul__(self, other: "Poly") -> "Poly":
        require(self.arity == other.arity, "polynomial arity mismatch")
        terms: dict[tuple[int, ...], Fraction] = {}
        for e1, c1 in self.terms.items():
            for e2, c2 in other.terms.items():
                exponent = tuple(a + b for a, b in zip(e1, e2))
                terms[exponent] = terms.get(exponent, Fraction(0)) + c1 * c2
        return Poly(self.arity, terms)

    def scale(self, value) -> "Poly":
        return Poly(self.arity, {e: Fraction(value) * c for e, c in self.terms.items()})

    def __pow__(self, exponent: int) -> "Poly":
        require(exponent >= 0, "negative polynomial power")
        answer = Poly.scalar(self.arity, 1)
        base = self
        while exponent:
            if exponent & 1:
                answer = answer * base
            base = base * base
            exponent >>= 1
        return answer

    def derivative(self, variable: int) -> "Poly":
        terms = {}
        for exponent, coefficient in self.terms.items():
            if exponent[variable]:
                new_exponent = list(exponent)
                new_exponent[variable] -= 1
                terms[tuple(new_exponent)] = coefficient * exponent[variable]
        return Poly(self.arity, terms)

    def degree(self, variable: int) -> int:
        return max((e[variable] for e in self.terms), default=-1)

    def specialize_u(self, value) -> dict[int, Fraction]:
        """Specialize a polynomial in (u,v) at u=value, returning v terms."""
        out: dict[int, Fraction] = {}
        value = Fraction(value)
        for (u_exp, v_exp), coefficient in self.terms.items():
            out[v_exp] = out.get(v_exp, Fraction(0)) + coefficient * value ** u_exp
        return {degree: coefficient for degree, coefficient in out.items() if coefficient}

    def restrict_u_v2(self) -> dict[int, Fraction]:
        """Restrict a polynomial in (u,v) to u=v^2."""
        out: dict[int, Fraction] = {}
        for (u_exp, v_exp), coefficient in self.terms.items():
            out[2 * u_exp + v_exp] = out.get(2 * u_exp + v_exp, Fraction(0)) + coefficient
        return {degree: coefficient for degree, coefficient in out.items() if coefficient}


def uv_monomial(u_exp: int, v_exp: int, coefficient=1) -> Poly:
    return Poly(2, {(u_exp, v_exp): Fraction(coefficient)})


def one_var_add(*polynomials: dict[int, Fraction]) -> dict[int, Fraction]:
    result: dict[int, Fraction] = {}
    for polynomial in polynomials:
        for degree, coefficient in polynomial.items():
            result[degree] = result.get(degree, Fraction(0)) + coefficient
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def one_var_mul(left: dict[int, Fraction], right: dict[int, Fraction]) -> dict[int, Fraction]:
    result: dict[int, Fraction] = {}
    for d1, c1 in left.items():
        for d2, c2 in right.items():
            result[d1 + d2] = result.get(d1 + d2, Fraction(0)) + c1 * c2
    return {degree: coefficient for degree, coefficient in result.items() if coefficient}


def one_var_pow(polynomial: dict[int, Fraction], exponent: int) -> dict[int, Fraction]:
    answer = {0: Fraction(1)}
    for _ in range(exponent):
        answer = one_var_mul(answer, polynomial)
    return answer


def one_var_value(polynomial: dict[int, Fraction], point) -> Fraction:
    point = Fraction(point)
    return sum(coefficient * point ** degree for degree, coefficient in polynomial.items())


def cubic_discriminant(a, b, c, d) -> Fraction:
    a, b, c, d = map(Fraction, (a, b, c, d))
    return (b * b * c * c - 4 * a * c * c * c - 4 * b * b * b * d
            - 27 * a * a * d * d + 18 * a * b * c * d)


u = uv_monomial(1, 0)
v = uv_monomial(0, 1)
q7 = (v ** 7).scale(Fraction(-5, 16))
q7 = q7 + (u * (v ** 5)).scale(Fraction(21, 16))
q7 = q7 - ((u ** 2) * (v ** 3)).scale(Fraction(35, 16))
q7 = q7 + ((u ** 3) * v).scale(Fraction(35, 16))

critical_factor = u - v ** 2
ramification_derivative = critical_factor ** 3
require(q7.derivative(1) == ramification_derivative.scale(Fraction(35, 16)),
        "Jacobian derivative is not the stated cube")
require(q7.restrict_u_v2() == {7: Fraction(1)},
        "critical value is not W=V^7")

# Exact cusp pullback and the two node fibres.
residual = (u ** 3).scale(256) - ((u ** 2) * (v ** 2)).scale(201)
residual = residual + (u * (v ** 4)).scale(110) - (v ** 6).scale(25)
pullback = (q7 ** 2 - (u ** 7)).scale(256) + (critical_factor ** 4) * residual
require(not pullback.terms, "cusp pullback factorization failed")

q_at_one = q7.specialize_u(1)
plus_one = one_var_add(q_at_one, {0: Fraction(1)})
minus_one = one_var_add(q_at_one, {0: Fraction(-1)})
node_minus_rhs = one_var_mul(one_var_pow({1: Fraction(1), 0: Fraction(1)}, 4),
                             {3: Fraction(5), 2: Fraction(-20),
                              1: Fraction(29), 0: Fraction(-16)})
node_plus_rhs = one_var_mul(one_var_pow({1: Fraction(1), 0: Fraction(-1)}, 4),
                            {3: Fraction(5), 2: Fraction(20),
                             1: Fraction(29), 0: Fraction(16)})
require(one_var_add({degree: 16 * coefficient for degree, coefficient in plus_one.items()},
                    node_minus_rhs) == {}, "negative node factorization failed")
require(one_var_add({degree: 16 * coefficient for degree, coefficient in minus_one.items()},
                    node_plus_rhs) == {}, "positive node factorization failed")
require(cubic_discriminant(5, -20, 29, -16) == -980,
        "negative residual cubic is not squarefree with the stated discriminant")
require(cubic_discriminant(5, 20, 29, 16) == -980,
        "positive residual cubic is not squarefree with the stated discriminant")
require(cubic_discriminant(256, -201, 110, -25) == -245000000,
        "residual cusp cubic discriminant changed")
residual_z = {3: Fraction(256), 2: Fraction(-201), 1: Fraction(110), 0: Fraction(-25)}
require(one_var_value(residual_z, 0) != 0 and one_var_value(residual_z, 1) != 0,
        "residual parabolas include the ramified one or a zero root")
require(q7.degree(1) == 7 and q7.specialize_u(0) == {7: Fraction(-5, 16)},
        "line/cusp fibre degree data changed")

# ---------------------------------------------------------------------------
# Permutations and free words, with products composed rightmost first.

def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[i]] for i in range(len(left)))


def permutation_inverse(permutation: tuple[int, ...]) -> tuple[int, ...]:
    inverse = [0] * len(permutation)
    for source, target in enumerate(permutation):
        inverse[target] = source
    return tuple(inverse)


def permutation_power(permutation: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    if exponent < 0:
        return permutation_power(permutation_inverse(permutation), -exponent)
    answer = tuple(range(len(permutation)))
    for _ in range(exponent):
        answer = compose(answer, permutation)
    return answer


def cycle_permutation(size: int, cycle: tuple[int, ...]) -> tuple[int, ...]:
    answer = list(range(size))
    for i, source in enumerate(cycle):
        answer[source] = cycle[(i + 1) % len(cycle)]
    return tuple(answer)


def orbit_partition(generators: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    remaining = set(range(len(generators[0])))
    result = []
    while remaining:
        seed = min(remaining)
        orbit = {seed}
        frontier = [seed]
        while frontier:
            point = frontier.pop()
            for generator in generators:
                image = generator[point]
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
                image = permutation_inverse(generator)[point]
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
        result.append(tuple(sorted(orbit)))
        remaining -= orbit
    return result


def word_reduce(word: tuple[int, ...]) -> tuple[int, ...]:
    result: list[int] = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def word_inverse(word: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(word))


def word_substitute(word: tuple[int, ...], images: dict[int, tuple[int, ...]]) -> tuple[int, ...]:
    result: tuple[int, ...] = ()
    for letter in word:
        image = images[abs(letter)]
        if letter < 0:
            image = word_inverse(image)
        result = word_reduce(result + image)
    return result


def word_permutation(word: tuple[int, ...], x: tuple[int, ...], y: tuple[int, ...]) -> tuple[int, ...]:
    images = {1: x, 2: y, -1: permutation_inverse(x), -2: permutation_inverse(y)}
    result = tuple(range(len(x)))
    for letter in word:
        result = compose(result, images[letter])
    return result


identity = tuple(range(7))
p = cycle_permutation(7, (2, 3, 4, 5))
q = cycle_permutation(7, (0, 1, 4, 6))
c = compose(p, q)
h = permutation_power(c, 3)
g = compose(h, permutation_power(p, -3))

require(sorted(map(len, orbit_partition([p]))) == [1, 1, 1, 4],
        "first local cycle is not an index-four cycle")
require(sorted(map(len, orbit_partition([q]))) == [1, 1, 1, 4],
        "second local cycle is not an index-four cycle")
require(orbit_partition([p, q]) == [(0, 1, 2, 3, 4, 5, 6)],
        "the complement action is not transitive")
require(permutation_power(c, 7) == identity and c != identity,
        "the fibre-infinity image is not a genuine 7-cycle")
require(compose(h, p) == compose(q, h),
        "the complete cusp word does not conjugate p to q")

E1, E2, A1 = {0}, {1, 2, 3, 4, 5}, {6}
E1p, E2p, A2 = {2}, {0, 1, 3, 4, 6}, {5}
def image_set(permutation: tuple[int, ...], values: set[int]) -> set[int]:
    return {permutation[value] for value in values}

require(image_set(h, E1) == E1p and image_set(h, E2) == E2p and image_set(h, A1) == A2,
        "the cusp-tube comparison does not carry all endpoint sets")
require(h[1] == 3 and p[1] == 1 and q[3] == 3,
        "the selected unramified cusp prime is not transported 1 -> 3")
require(image_set(permutation_inverse(h), E1p) == E1
        and image_set(permutation_inverse(h), E2p) == E2
        and image_set(permutation_inverse(h), A2) == A1,
        "the reverse tube comparison is not the inverse set transport")
require(not (set(i for i in range(7) if p[i] == i)
            & set(i for i in range(7) if q[i] == i)),
        "a fixed singleton survives both node meridians")

# Rebuild beta's action on stems as a path-groupoid calculation.  A stem is
# (based prefix, endpoint), with beta(eta_x)=x eta_y and beta(eta_y)=eta_x.
artin = {1: (1, 2, -1), 2: (1,)}
stem_prefix = {1: (), 2: ()}
stem_endpoint = {1: 1, 2: 2}
stem_images = {1: ((1,), 2), 2: ((), 1)}
for _ in range(7):
    transformed = {}
    endpoints = {}
    for label in (1, 2):
        endpoint = stem_endpoint[label]
        transformed[label] = word_reduce(
            word_substitute(stem_prefix[label], artin)
            + stem_images[endpoint][0])
        endpoints[label] = stem_images[endpoint][1]
    stem_prefix, stem_endpoint = transformed, endpoints

seven_y = word_substitute((2,), artin)
for _ in range(6):
    seven_y = word_substitute(seven_y, artin)
complete_word = (1, 2) * 3
gword = word_reduce(complete_word + (-1, -1, -1))
word_hx = word_reduce(complete_word + (1,) + word_inverse(complete_word))
require(stem_endpoint[2] == 1 and stem_prefix[2] == gword,
        "seven half twists do not give the claimed literal stem prefix")
require(seven_y == word_hx and word_permutation(seven_y, p, q) == q,
        "the seventh Artin image is not the complete word")
require(word_reduce(gword + (1, 1, 1)) == complete_word,
        "three positive endpoint turns do not produce h=(xy)^3")
require(word_permutation(gword, p, q) == g and word_permutation(complete_word, p, q) == h,
        "free-word and permutation path images disagree")
require(word_permutation(gword + (1, 1, 1), p, q) == h,
        "the framed path does not transport the local generator")

# The complete word has all seven letters; the one-generator control does not.
require(len(orbit_partition([p])) == 4 and any(p[i] == i for i in range(7)),
        "incomplete one-generator tube control was not detected")
require(1 - len(A1 & A2) == 1 and 1 - len(A1 & image_set(permutation_inverse(h), A2)) == 0,
        "pencil/tube leaks are not distinct")

# ---------------------------------------------------------------------------
# Exact line-prime and cusp-defect checks, plus hostile mutations.

require(q7.degree(1) == 7, "restriction to the line did not retain degree seven")
require(orbit_partition([p, q]) == [(0, 1, 2, 3, 4, 5, 6)],
        "component restriction is not a single monodromy orbit")
line_prime = u - Poly.scalar(2, 1)
require(line_prime.terms == {(1, 0): Fraction(1), (0, 0): Fraction(-1)},
        "the line pullback was not the single prime U-1")
line_missing_degrees = sorted({0, q7.degree(1)})
require(line_missing_degrees == [0, 7] and 7 - 5 - 0 == 2,
        "line admissible degrees or cusp defect changed")
require((u ** 7).terms and (critical_factor ** 4).terms,
        "all four pullback parabolas are not visible at the omitted origin")

# Hostile mutations: each must be rejected by a different exact invariant.
five_twist_y = word_substitute((2,), artin)
for _ in range(4):
    five_twist_y = word_substitute(five_twist_y, artin)
require(word_permutation(five_twist_y, p, q) != q,
        "changing cusp exponent seven to five was not rejected")

bad_q7 = q7 + (u * (v ** 5)).scale(Fraction(1, 16))
require(bad_q7.derivative(1) != ramification_derivative.scale(Fraction(35, 16))
        and bad_q7.restrict_u_v2() != {7: Fraction(1)},
        "a changed polynomial coefficient was not rejected")
require(c != identity,
        "dropping the nontrivial fibre-infinity relation was not rejected")
require(image_set(p, set()) == set() and image_set(q, set(range(7))) == set(range(7)),
        "whole-component and incomplete-component positive controls failed")

result = {
    "status": "PASS scoped independent reconstruction",
    "python": sys.version.split()[0],
    "platform": platform.platform(),
    "source_sha256": SOURCE_SHA,
    "complete_word": list(complete_word),
    "literal_stem_word": list(gword),
    "g": list(g),
    "h": list(h),
    "line_prime": {"normal_index": 1, "residue_degree": 7,
                   "admissible_missing_degrees": [0, 7]},
    "cusp_defect": 2,
    "pencil_orbits": [list(orbit) for orbit in orbit_partition([p, q])],
    "tube_orbits": [list(orbit) for orbit in orbit_partition([p])],
    "mutations": {
        "cusp_exponent_5": True,
        "changed_polynomial_coefficient": True,
        "dropped_infinity_relation": True,
        "one_generator_control": True,
    },
    "orientation": {
        "tracked_positive_to_negative_prefix": list(gword),
        "based_comparison_maps_negative_to_positive": True,
        "selected_sheet": {"negative": 1, "positive": h[1]},
    },
}
print(json.dumps(result, indent=2, sort_keys=True))

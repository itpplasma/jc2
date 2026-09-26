#!/usr/bin/env python3
"""Exact checks for the chosen one-fibre residue-map control.

This checks only polynomial identities and critical-value separation for the
displayed U.  It does not check a surface family or a Keller source.
"""

import sympy as s

z, t = s.symbols("z t")
x = s.symbols("x")
r = s.Rational(203, 256)
U = 1 + (z - 2) ** 2 * (z + r) * z * (z - r)
Up = s.diff(U, z)
P = 3 * x**5 / 256 - 5 * x**3 / 32 + 15 * x / 16
critical_value_polynomial = s.factor(s.resultant(Up, U - t, z))

assert s.expand(s.diff(P, x) - s.Rational(15, 256) * (x**2 - 4) ** 2) == 0
assert [P.subs(x, q) for q in (2, -2, -1, 0, 1)] == [1, -1, -r, 0, r]
assert s.degree(U, z) == 5
assert [U.subs(z, q) for q in (2, -r, 0, r)] == [1, 1, 1, 1]
assert s.diff(U, z, 2).subs(z, 2) != 0
assert s.factor(Up) == (z - 2) * (
    327680 * z**3 - 393216 * z**2 - 123627 * z + 82418
) / 65536
assert s.gcd(Up, s.diff(Up, z)) == 1
assert critical_value_polynomial == (
    (t - 1)
    * (
        1934281311383406679529881600000 * t**3
        - 8476307754216724628841663823872 * t**2
        + 10965265592264273435010819483648 * t
        - 3668547071553819517201761536401
    )
    / 618970019642690137449562112
)
assert s.discriminant(critical_value_polynomial, t) != 0
assert critical_value_polynomial.subs(t, 0) != 0

# Independent squarefreeness certificate: reduce the integer numerator of
# the displayed resultant modulo a prime and compute gcd(R,R') by Euclidean
# division using plain integer arithmetic.
A = 1934281311383406679529881600000
B = 8476307754216724628841663823872
C = 10965265592264273435010819483648
D = 3668547071553819517201761536401
R_num = [D, -(C + D), B + C, -(A + B), A]  # ascending powers of t


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def remainder_mod(dividend, divisor, prime):
    out = [a % prime for a in dividend]
    divisor = trim([a % prime for a in divisor])
    inverse_lead = pow(divisor[-1], -1, prime)
    while len(trim(out)) >= len(divisor):
        shift = len(out) - len(divisor)
        scale = out[-1] * inverse_lead % prime
        for j, coefficient in enumerate(divisor):
            out[shift + j] = (out[shift + j] - scale * coefficient) % prime
        trim(out)
    return trim(out)


def gcd_degree_mod(poly, prime):
    left = trim([a % prime for a in poly])
    right = trim([(i * poly[i]) % prime for i in range(1, len(poly))])
    while right:
        left, right = right, remainder_mod(left, right, prime)
    return len(left) - 1


prime = next(
    p
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)
    if A % p and gcd_degree_mod(R_num, p) == 0
)
up_integer = s.together(65536 * Up)
up_coefficients = [int(a) for a in reversed(s.Poly(up_integer, z).all_coeffs())]
prime_up = next(
    p
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)
    if up_coefficients[-1] % p and gcd_degree_mod(up_coefficients, p) == 0
)

print("deg(U)=5; deg(U')=4; U' is square-free")
print("critical values are pairwise distinct; one is 1, none is 0")
print(f"independent squarefree reduction: gcd(R,R') mod {prime} has degree 0")
print(f"independent squarefree reduction: gcd(U',U'') mod {prime_up} has degree 0")
print("U(2)=1, U'(2)=0, U''(2)!=0")
print("U^{-1}(1): z=2 (multiplicity 2), z=-203/256, 0, 203/256 (simple)")
print("P'(x)=15/256*(x^2-4)^2; P(2),P(-2),P(-1),P(0),P(1)=1,-1,-r,0,r")

"""Exact example oracles for the common-odd-centre marked descent.

These examples test polynomial inverses, root multiplicities, and explicit
collisions. They do not certify the universal proof or its source adapter.
"""

import sympy as s


z, t, x, y, a, b = s.symbols("z t x y a b")
rho = s.sqrt(3) / 3
kappa = 8 * rho**3
checks = 0


def check(label, condition):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1
    print("PASS", label)


def zero(poly):
    return s.expand(poly) == 0


def almost_square(poly):
    factors = s.sqf_list(poly, z, extension=s.sqrt(3))[1]
    return (
        sum(s.degree(factor, z) for factor, exponent in factors if exponent == 1)
        == 1
        and all(exponent in (1, 2) for _, exponent in factors)
    )


R = lambda value: 4 * value**3 - 4 * value
P = lambda value: value**3 - 2 * value
v = y**2 - R(x)
c1, c2 = x - P(v), v - kappa
b1, b2 = [s.expand(c.subs({x: z, y: 0})) for c in (c1, c2)]
check("old control branch polynomials almost-square", almost_square(b1) and almost_square(b2))
check("old control branch polynomials coprime", s.degree(s.gcd(b1, b2), z) == 0)
check("old control common odd centre", zero(b1 + b1.subs(z, -z)) and zero(b2 + b2.subs(z, -z) + 2 * kappa))
check("selected nonzero central value", s.simplify(b2.subs(z, 0) + kappa) == 0 and kappa != 0)
check("selected branch polynomial is Chebyshev", zero(b2 + kappa * (s.chebyshevt(3, z / (2 * rho)) + 1)))

# This is the actual inverse, not a degree-pattern check.
check("control inverse recovers x", zero(c1 + P(c2 + kappa) - x))
check("control inverse recovers y squared", zero(c2 + kappa + R(c1 + P(c2 + kappa)) - y**2))

# Select c2; its embedding partner c1 is polynomial in c2 plus x.
U = s.expand(c1 + P(c2 + kappa))
V = s.expand(c2 + R(U) + kappa)
check("branch-preserving rectifier recovers x and y squared", zero(U - x) and zero(V - y**2))
check("marked cubic factorization", zero(c2 - (y**2 - 4 * (x - rho) ** 2 * (x + 2 * rho))))
px = t**2 - 2 * rho
py = 2 * t * (t**2 - 3 * rho)
check("selected marked curve normalization", zero(c2.subs({x: px, y: py})))
check("selected ambient coordinate has degree two", s.degree(px, t) == 2)

# Mutation: all almost-square, parity, coprimality, and degree-division
# properties survive, while an actual collision disproves embedding.
m1 = s.chebyshevt(9, z) + 1
m2 = s.chebyshevt(3, z) - 1
check("nonembedding mutation almost-square", almost_square(m1) and almost_square(m2))
check("nonembedding mutation coprime", s.degree(s.gcd(m1, m2), z) == 0)
check("nonembedding mutation common centre", zero(m1 + m1.subs(z, -z) - 2) and zero(m2 + m2.subs(z, -z) + 2))
check("nonembedding mutation explicit collision", all(s.simplify(poly.subs(z, 0) - poly.subs(z, s.sqrt(3) / 2)) == 0 for poly in (m1, m2)))
check("nonembedding mutation proper factorization", zero(m1 - (s.chebyshevt(3, m2 + 1) + 1)))

# Positive embedding partners in multiple degrees have an explicit inverse.
for degree, power in ((3, 1), (5, 3), (9, 5), (15, 3)):
    first = s.chebyshevt(degree, z)
    second = first**power + 2 * z + 7
    inverse = (b - a**power - 7) / 2
    check(
        f"explicit embedding inverse n={degree}, power={power}",
        zero(inverse.subs({a: first, b: second}) - z),
    )

print("PASS", checks, "exact controls")

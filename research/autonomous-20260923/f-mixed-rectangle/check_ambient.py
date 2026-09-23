"""Ambient Jacobian-minor controls for the mixed-rectangle polar proof.

Finite exact cases and the hostile submersion test behavior, not universality.
"""

import sympy as sp

x, w, z, u = sp.symbols("x w z u")
surface = z**2 - 1 - 4 * x**2 * w
variables = (x, w, z)
surface_gradient = [sp.diff(surface, variable) for variable in variables]


def has_critical_point(output, *, require_x_nonzero):
    output_gradient = [sp.diff(output, variable) for variable in variables]
    minors = [
        surface_gradient[i] * output_gradient[j]
        - surface_gradient[j] * output_gradient[i]
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    generators = [surface, *minors]
    coordinates = variables
    if require_x_nonzero:
        generators.append(x * u - 1)
        coordinates += (u,)
    basis = sp.groebner(generators, *coordinates, order="grevlex", domain=sp.QQ)
    return not (len(basis.polys) == 1 and basis.polys[0].as_expr() == 1)


hostile_h = sp.Rational(17, 48) * z**3 - z**5 / 40 + z**7 / 112
cases = [
    ("mixed m=2,n=2", w**2 + x**2 + x * w + x + z**5 + z, True, True),
    ("mixed m=4,n=3", w**3 + x**4 + x**3 * w**2 + x + z**7 + z, True, True),
    ("equality m=6,n=2,d=5", x**6 + x**5 * w + w**2 + x + z**5 + z, True, True),
    ("hostile non-bimonic submersion", x + x**5 * w**2 + hostile_h, False, False),
    ("mutation: x coordinate", x, False, False),
    ("mutation: w coordinate", w, False, False),
]

for label, output, require_x_nonzero, expected in cases:
    actual = has_critical_point(output, require_x_nonzero=require_x_nonzero)
    assert actual == expected, (label, actual, expected)
    print(f"{label}: critical={actual}")

print("PASS independent ambient-minor controls")

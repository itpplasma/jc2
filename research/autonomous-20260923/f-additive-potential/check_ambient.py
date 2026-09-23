"""Exact ambient-minor controls for the high-degree polar theorem.

These finite cases are behavioral checks, not a proof of the theorem.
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


cases = [
    ("n=2, high h, nonmonomial phi", w**2 + w + x + x**3 + z**5 + z, True),
    ("n=3, high h, nonmonomial phi", w**3 + w**2 + x + x**4 + z**7 + z, True),
    ("mutation: x coordinate", x, False),
    ("mutation: w coordinate", w, False),
]

for label, output, expected in cases:
    actual = has_critical_point(output, require_x_nonzero=True)
    assert actual == expected, (label, actual, expected)
    print(f"{label}: chart critical={actual}")

print("PASS independent ambient-minor controls")

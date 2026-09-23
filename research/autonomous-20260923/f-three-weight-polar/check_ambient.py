"""Independent exact critical-locus controls for proof.md (not its proof)."""

import sympy as sp

x, w, z = sp.symbols("x w z")
surface = z**2 - 1 - 4 * x**2 * w
variables = (x, w, z)


def has_critical_point(output):
    surface_gradient = [sp.diff(surface, v) for v in variables]
    output_gradient = [sp.diff(output, v) for v in variables]
    minors = [
        surface_gradient[i] * output_gradient[j]
        - surface_gradient[j] * output_gradient[i]
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]
    ideal = sp.groebner([surface, *minors], *variables, order="grevlex", domain=sp.QQ)
    return not (len(ideal.polys) == 1 and ideal.polys[0].as_expr() == 1)


cases = [
    ("n=2, constant h", w**2 + x + x**2 + 1, True),
    ("n=2, high-degree h", w**2 + x + x**2 + z**5 + z, True),
    ("n=3, mixed h", w**3 + x + x**2 + z**2 + z, True),
    ("mutation: x coordinate", x, False),
    ("mutation: w coordinate", w, False),
]

for label, output, expected in cases:
    actual = has_critical_point(output)
    assert actual == expected, (label, actual, expected)
    print(f"{label}: critical={actual}")

print("PASS ambient Jacobian-minor controls")

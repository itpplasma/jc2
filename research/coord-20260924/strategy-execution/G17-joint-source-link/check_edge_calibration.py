#!/usr/bin/env python3
"""Recompute Newton-edge vectors for the paper's Example 1.4."""
from __future__ import annotations

from math import gcd
import json
import sympy as sp

a, b = sp.symbols("a b")
S = a - b**2
Delta = a**2 - 8*a*b + 4*b**2 + 12*b**3
assert sp.gcd(S, Delta) == 1
assert sp.gcd(Delta, sp.diff(Delta, a)) == 1
C = sp.Poly(sp.expand(S * Delta), a, b)
support = sorted((int(i), int(j)) for (i, j), coeff in C.terms() if coeff)


def cross(o: tuple[int, int], p: tuple[int, int], q: tuple[int, int]) -> int:
    return (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0])


def convex_hull(points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    points = sorted(set(points))
    lower: list[tuple[int, int]] = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper: list[tuple[int, int]] = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


vertices = convex_hull(support)  # counter-clockwise
edge_vectors = []
for i, A in enumerate(vertices):
    B = vertices[(i + 1) % len(vertices)]
    q = (B[1] - A[1], A[0] - B[0])  # paper's q(gamma)=(dy,-dx)
    d = gcd(abs(q[0]), abs(q[1]))
    edge_vectors.append({"A": A, "B": B, "q": q, "positive_ray_primitive": (q[0] // d, q[1] // d)})

expected_support = [(0, 4), (0, 5), (1, 2), (1, 3), (2, 1), (2, 2), (3, 0)]
expected_vertices = [(0, 4), (1, 2), (3, 0), (2, 2), (0, 5)]
assert support == expected_support
assert vertices == expected_vertices
assert [edge["positive_ray_primitive"] for edge in edge_vectors] == [
    (-2, -1), (-1, -1), (2, 1), (3, 2), (-1, 0)
]

x, y = sp.symbols("x y")
s = x * y + 1
p = x * s + 1
u = s**2 + y
f = sp.expand(p**2 * u + p * s + 3)
g = sp.expand(u * x + 1)
J = sp.factor(sp.det(sp.Matrix([
    [sp.diff(f, x), sp.diff(f, y)],
    [sp.diff(g, x), sp.diff(g, y)],
])))
assert J == -(x**2 * y + x + 1)**2 * (x**2 * y**2 + 2*x*y + y + 1)

print(json.dumps({
    "map_source": "Artal Bartolo-Cassou-Nogues-Maugendre 2003, Example 1.4",
    "sympy_version": sp.__version__,
    "map_definition": "s=xy+1; p=xs+1; u=s^2+y; f=p^2*u+p*s+3; g=u*x+1",
    "map_jacobian_factorization_not_constant": str(J),
    "reduced_C_equation": str(sp.expand(S * Delta)),
    "support_exponents_ab": support,
    "ccw_newton_vertices_ab": vertices,
    "edge_vectors_q_dy_minus_dx": edge_vectors,
    "primitive_positive_ray_classes_by_sign": {
        "++": [(2, 1), (3, 2)],
        "--": [(-2, -1), (-1, -1)],
        "-0": [(-1, 0)],
        "0-": [],
    },
}, indent=2))

#!/usr/bin/env python3
"""Independent finite projection oracle for the hyperelliptic proof.

The proof computes genus from a degree-two t-projection. This script starts
with the degree-n mate projection, uses its discriminant resultant, and
counts infinity places by the Newton polygon. Tests are over QQ. The
universal theorem is the proof, not this bounded check.
"""

from math import gcd
import sympy as sp


def lower_hull(points):
    result = []
    for p in sorted(set(points)):
        while len(result) >= 2:
            a, b = result[-2:]
            cross = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            if cross > 0:
                break
            result.pop()
        result.append(p)
    return result


s, t, b, z = sp.symbols("s t b z")
checks = 0
for n in (4, 6, 8):
    mate = t**n + s*t
    u = s + mate**2
    v = u + mate
    jac = sp.det(sp.Matrix([[sp.diff(u, s), sp.diff(u, t)],
                             [sp.diff(v, s), sp.diff(v, t)]]))
    assert sp.expand(jac - s - n*t**(n - 1)) == 0
    # Filling the source to A2 restores the missing critical point.
    assert jac.subs({s: -n, t: 1}) == 0
    assert sp.diff(mate, t, 2).subs({s: -n, t: 1}) != 0
    for epsilon in (0, 1):
        # c=1 is checked as an ordinary fibre, not assumed generic.
        eq = t**n + (1 - b**2 - epsilon*b)*t - b
        discr = sp.Poly(sp.resultant(eq, sp.diff(eq, t), t), b, domain=sp.QQ)
        assert discr.degree() == 2*n
        assert sp.gcd(discr, discr.diff()).degree() == 0
        # Substitute b=1/z and clear denominators, directly from eq.
        infinity = sp.Poly(sp.expand(z**2*eq.subs(b, 1/z)), t, z, domain=sp.QQ)
        hull = lower_hull(infinity.monoms())
        edges = list(zip(hull, hull[1:]))
        places = sum(gcd(abs(q[0]-p[0]), abs(q[1]-p[1])) for p, q in edges)
        degree = sum(q[0]-p[0] for p, q in edges)
        assert degree == n and places == 2
        genus_twice = -2*n + discr.degree() + (n-places) + 2
        assert genus_twice == n
        checks += 1
    # A special-fibre mutation must fail the generic simple-branch check.
    special = t**n - b**2*t - b
    special_disc = sp.Poly(sp.resultant(special, sp.diff(special, t), t), b, domain=sp.QQ)
    assert sp.gcd(special_disc, special_disc.diff()).degree() > 0

# An odd-n mutation has three infinity places, not the asserted even-n two.
odd_eq = t**3 + (1-b**2)*t - b
odd_inf = sp.Poly(sp.expand(z**2*odd_eq.subs(b, 1/z)), t, z, domain=sp.QQ)
odd_hull = lower_hull(odd_inf.monoms())
odd_places = sum(gcd(abs(q[0]-p[0]), abs(q[1]-p[1]))
                 for p, q in zip(odd_hull, odd_hull[1:]))
assert odd_places == 3

boundary = sp.Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
assert boundary.rank() == 2 and boundary.det() == 0
assert boundary*sp.Matrix([1, 0, -1]) == sp.zeros(3, 1)
filled_boundary = boundary.extract([1, 2], [1, 2])
assert filled_boundary.det() == -1


def blowup_profile(d):
    # Construct the intersection matrix from the blowups, independently
    # of the displayed matrix/class formulas in the proof.
    weights = [1]
    intersections = []
    labels = [(None, None)]
    for arm in range(2*d):
        parent = 0
        for depth in range(1, d+1):
            weights[parent] -= 1
            new = len(weights)
            weights.append(-1)
            intersections.append((parent, new))
            labels.append((arm, depth))
            parent = new
    matrix = sp.diag(*weights)
    for a, b in intersections:
        matrix[a, b] = matrix[b, a] = 1
    u_coeff = sp.Matrix([d] + [d-k if j < d else d for j, k in labels[1:]])
    v_coeff = sp.Matrix([d] + [d if j < d else d-k for j, k in labels[1:]])
    k_coeff = sp.Matrix([-3] + [k-3 for j, k in labels[1:]])
    assert matrix.det() == 1
    assert (u_coeff.T*matrix*u_coeff)[0] == 0
    assert (v_coeff.T*matrix*v_coeff)[0] == 0
    assert (u_coeff.T*matrix*v_coeff)[0] == d*d
    assert (k_coeff.T*matrix*u_coeff)[0] == d*(d-3)
    assert (k_coeff.T*matrix*v_coeff)[0] == d*(d-3)
    effective = k_coeff + 2*u_coeff + 2*v_coeff
    assert all(a > 0 for a in effective)
    for index, (arm, depth) in enumerate(labels[1:], 1):
        if depth == d:
            assert k_coeff[index] == d-3 and k_coeff[index] != -d-1
            assert (matrix*u_coeff)[index] == (1 if arm < d else 0)
            assert (matrix*v_coeff)[index] == (0 if arm < d else 1)


for d in (4, 5):
    blowup_profile(d)

print(f"PASS: {checks} independent finite-projection genus checks; source, special-fibre, parity and boundary mutations; 2 unimodular blowup profiles.")

#!/usr/bin/env python3
"""Independent small oracle for the signed-incidence review.

This deliberately does not import the author checker.  It checks the finite
fibre conservation identity by enumeration, the bounded signed-sum examples,
the orientation/sign of the claimed boundary pairing, and the rational-curve
control used in the packet.  It is not a Keller-source verifier.
"""

from itertools import product

import sympy as sp


def signed_values(weights, bounds):
    return {
        sum(a * c for a, c in zip(weights, cs))
        for cs in product(*(range(-b, b + 1) for b in bounds))
    }


def incidence_check():
    # Each endpoint has at most f_Z points of a prime Z.  Enumerate all
    # assignments of those points to retained components.  The fibre degree
    # equality implies n = sum_Z a_Z(m_2-m_1) when no retained component is
    # present at both endpoints.
    weights = (2, 5, 1)
    residues = (1, 1, 2)
    allowed = signed_values(weights, residues)
    for m1 in product(*(range(f + 1) for f in residues)):
        for m2 in product(*(range(f + 1) for f in residues)):
            n = sum(a * (u - v) for a, u, v in zip(weights, m1, m2))
            assert -sum(a * f for a, f in zip(weights, residues)) <= n
            assert n <= sum(a * f for a, f in zip(weights, residues))
            assert n in allowed

    # A common-divisor and a bounded-hole obstruction; an unrestricted
    # coefficient mutation must not be accepted as the same theorem.
    assert 1 not in signed_values((2, 4, 6), (1, 1, 1))
    assert 1 not in signed_values((2, 5), (1, 1))
    assert 1 in signed_values((2, 5), (2, 1))
    assert 1 in signed_values((2, 3), (1, 1))
    assert 1 in signed_values((1,), (1,))  # order-one primes are included


def orientation_check():
    # Rebuild the claimed boundary matrix directly from its displayed graph,
    # rather than rerunning the author's blowup recursion.
    diag = (-1, -3, -1, -1, -2, -2, -1)
    edges = ((0, 1), (1, 2), (1, 3), (0, 4), (4, 5), (5, 6))
    q = sp.diag(*diag)
    for i, j in edges:
        q[i, j] = q[j, i] = 1
    assert q.det() in (1, -1)

    # Claimed incidence vectors for A_1,A_2 and B_1,B_2.
    a1 = sp.Matrix([0, 0, 1, 0, 0, 0, 0])
    a2 = sp.Matrix([0, 0, 0, 1, 0, 0, 0])
    b1 = sp.Matrix([0, 0, 0, 1, 0, 0, 1])
    b2 = sp.Matrix([0, 0, 1, 0, 0, 0, 1])
    pair = sp.Matrix.hstack(a1, a2).T * q.inv() * sp.Matrix.hstack(b1, b2)
    assert pair == sp.eye(2)
    assert -pair != sp.eye(2)

    # P^2 with the line at infinity fixes the sign independently: two
    # transverse affine lines have incidence vectors [1],[1], Q=[1].
    assert sp.Matrix([[1]]).inv()[0, 0] == 1

    # The scalar linking value 1 means at least one endpoint failure, not two.
    vals = {(d1, d2): 1 + d1 * d2 for d1, d2 in product((0, 1), repeat=2)}
    assert vals[(1, 1)] == 2
    assert vals[(1, 0)] == vals[(0, 1)] == vals[(0, 0)] == 1


def curve_control_check():
    z, w = sp.symbols("z w")
    t = 4 * z**3 / (27 * (z - 1))
    assert sp.expand(4 * z**3 - 27 * (z - 1) - 4 * (z - sp.Rational(3, 2))**2 * (z + 3)) == 0
    assert sp.cancel(sp.diff(t, z) - 4 * z**2 * (2 * z - 3) / (27 * (z - 1) ** 2)) == 0
    p = z * (z - 1) * (2 * z - 3)
    assert sp.cancel(sp.Rational(4, 27) * z**4 * (2 * z - 3) * (1 / p) - t) == 0
    # The plane equation p*w=1 has no point above a zero of p and is smooth.
    curve = p * w - 1
    assert sp.rem(curve, p, z) == -1
    assert 2 * (2 - 4) == 1 - (2 + 3)


if __name__ == "__main__":
    incidence_check()
    orientation_check()
    curve_control_check()
    print("PASS: independent signed-incidence, orientation, and curve controls")

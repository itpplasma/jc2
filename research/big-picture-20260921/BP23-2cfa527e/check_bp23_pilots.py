#!/usr/bin/env python3
"""Exact BP23 pilot controls. These do not verify Keller-source geometry."""
from __future__ import annotations
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys
import sympy as sp


def check_primal(B, a, lam):
    if len(B) != len(lam) or any(len(row) != len(a) for row in B):
        raise ValueError("Inconsistent point/component dimensions")
    if any(v < 0 for row in B for v in row) or any(v < 0 for v in a):
        raise ValueError("Negative incidence or demand")
    if any(v < 0 for v in lam):
        return False
    return sum(lam) <= 1 and all(
        sum(lam[y] * B[y][i] for y in range(len(B))) >= a[i]
        for i in range(len(a))
    )


def check_dual(B, a, z):
    if len(a) != len(z) or any(len(row) != len(a) for row in B):
        raise ValueError("Inconsistent point/component dimensions")
    if any(v < 0 for row in B for v in row) or any(v < 0 for v in a):
        raise ValueError("Negative incidence or demand")
    return all(v >= 0 for v in z) and all(
        sum(row[i] * z[i] for i in range(len(a))) <= 1 for row in B
    ) and sum(a[i] * z[i] for i in range(len(a))) > 1


def main():
    records = []
    def test(name, condition):
        if not condition:
            raise AssertionError(name)
        records.append(name)

    test("I2 triple-branch point has a certificate", check_primal([[3]], [3], [Q(1)]))
    test("I2 double-branch rows have a dual obstruction", check_dual([[2], [2]], [3], [Q(1, 2)]))
    test("stronger unproved row cannot be substituted", not check_primal([[2]], [3], [Q(1)]))
    test("I1 equality certificate is not strict exclusion", check_primal([[2]], [2], [Q(1)]))
    test("two component joint demand is covered", check_primal([[2, 1]], [2, 1], [Q(1)]))
    test("separate rows cannot secretly share cost", check_dual([[1, 0], [0, 1]], [2, 1], [Q(1), Q(1)]))
    test("negative certificate weights rejected", not check_primal([[3]], [3], [Q(-1)]))
    test("nonpositive dual margin rejected", not check_dual([[2]], [2], [Q(1, 2)]))
    test("dual constraint violation rejected", not check_dual([[3]], [3], [Q(1, 2)]))
    try:
        check_primal([[2]], [2, 1], [Q(1)])
    except ValueError:
        test("omitted component column rejected", True)
    else:
        raise AssertionError("omitted component column accepted")

    # This three-dimensional map is an external negative control, not JC2.
    # Source: Tao, 21 July 2026, equation (1), independently evaluated here.
    x, y, z = sp.symbols("x y z")
    t = 1 + x*y
    F = sp.Matrix([t**3*z+y**2*t*(4+3*x*y),
                   y+3*x*t**2*z+3*x*y**2*(4+3*x*y),
                   2*x-3*x**2*y-x**3*z])
    test("3D Keller determinant", sp.expand(F.jacobian([x,y,z]).det()) == -2)
    points = [(0,0,Q(-1,4)), (1,Q(-3,2),Q(13,2)), (-1,Q(3,2),Q(13,2))]
    target = sp.Matrix([sp.Rational(-1,4),0,0])
    for i, point in enumerate(points):
        test(f"3D exact collision {i}", F.subs(dict(zip((x,y,z),point))) == target)
    test("3D collision points distinct", len(set(points)) == 3)
    mutant = sp.Matrix([F[0],F[1],F[2]+z])
    test("3D coefficient mutation rejected", sp.expand(mutant.jacobian([x,y,z]).det()) != -2)

    return {"status":"PASS_SCOPED_PILOT_CONTROLS", "checks":len(records),
            "tests":records, "python":sys.version.split()[0], "sympy":sp.__version__,
            "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "scope":"Exact finite weak-duality controls and a 3D dimensional countercontrol only.",
            "source_geometry_verified":False, "independent_proof_review":"NOT RUN",
            "repository_gate":"NOT RUN", "lean":"NOT RUN"}

if __name__ == "__main__":
    print(json.dumps(main(), indent=2))

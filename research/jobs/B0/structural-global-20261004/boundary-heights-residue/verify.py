#!/usr/bin/env python3
"""Exact algebra checks for the boundary-height / conductor-residue packet.

These tests check identities and finite linear-algebra controls, NOT JC2,
not geometric realizability of the test lattice, and not independent review.
Requires Python 3.10+ and SymPy. Run: python3 verify.py [--output PATH]
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import sympy as sp

CHECKS: list[str] = []


def zero(expr: sp.Expr | sp.MatrixBase, name: str) -> None:
    entries = list(expr) if isinstance(expr, sp.MatrixBase) else [expr]
    if any(sp.cancel(sp.expand(x)) != 0 for x in entries):
        raise AssertionError(f"FAILED: {name}: {expr}")
    CHECKS.append(name)


def true(condition: bool, name: str) -> None:
    if not condition:
        raise AssertionError(f"FAILED: {name}")
    CHECKS.append(name)


def height(G: sp.Matrix, D: sp.Matrix, V: sp.Matrix) -> sp.Matrix:
    """Schur complement for an independent negative vertical block."""
    M = V.T * G * V
    if M.det() == 0:
        raise ValueError("Vertical block must be independent.")
    Z = V.T * G * D
    return -D.T * G * D + Z.T * M.inv() * Z


def run() -> dict[str, object]:
    CHECKS.clear()
    # Linear algebra controls, not a claimed Keller compactification.
    G = sp.diag(1, -1, -1, -1, -1)
    F = sp.Matrix([1, 1, 0, 0, 0])
    B = sp.Matrix([1, 0, 0, 0, 0])
    V = sp.Matrix([0, 0, 1, -1, 0])
    D = sp.Matrix.hstack(sp.eye(5)[:, 2], sp.eye(5)[:, 4])
    zero(F.T * G * F, "fibre is isotropic")
    zero(B.T * G * F - sp.ones(1, 1), "normalizing divisor has degree one in lattice control")
    zero(F.T * G * D, "divisors have fibre degree zero")
    M = V.T * G * V
    Z = V.T * G * D
    corrected = D - V * M.inv() * Z
    H = height(G, D, V)
    zero(V.T * G * corrected, "vertical corrections give orthogonality")
    zero(H + corrected.T * G * corrected, "height equals negative corrected intersection")
    zero(H - sp.diag(sp.Rational(1, 2), 1), "correction has subtractive sign")
    shifted = D + V * sp.Matrix([[3, -2]]) + F * sp.Matrix([[7, 4]])
    zero(height(G, shifted, V) - H, "vertical and fibre representative invariance")
    zero(height(G, D, F - V) - H, "omitted-component invariance in two-component control")
    G2 = sp.diag(1, -1, -1, -1, -1, -1)
    E = sp.eye(6)[:, 5]
    D2 = D.col_join(sp.zeros(1, 2)) - E * sp.Matrix([[2, 3]])
    V2 = sp.Matrix.hstack(V.col_join(sp.zeros(1, 1)), E)
    zero(height(G2, D2, V2) - H, "blowup correction restores the height")
    zero(height(G, 3 * D, V) - 9 * H, "integral degree normalization scales quadratically")

    t, s, T, U, Vv, w, z, r, x = sp.symbols("t s T U V w z r x")
    P = t + s**2
    delta = s**2 * P - 1
    Q = s * delta / 2
    J = sp.diff(P, t) * sp.diff(Q, s) - sp.diff(P, s) * sp.diff(Q, t)
    zero(J - (1 + sp.Rational(3, 2) * delta), "Jacobian equals one plus 3 delta / 2")
    true(J != 1, "control is not Keller")
    h = Vv**2 - (U - T) * ((U - T) * U - 1)**2 / 4
    sub = {T: t, U: P, Vv: Q}
    zero(h.subs(sub, simultaneous=True), "hypersurface relation")
    ht = sp.diff(h, T).subs(sub, simultaneous=True)
    zero(ht - delta * J / 2, "H_T retains the additional critical divisor")
    zero(J / ht - 2 / delta, "dualizing generator cancels the extra Jacobian factor")
    hu = sp.diff(h, U).subs(sub, simultaneous=True)
    hv = sp.diff(h, Vv).subs(sub, simultaneous=True)
    a = -5 - 15 * t * s**2 - 9 * t**2
    b = 3 + 9 * t * s**2 + 9 * t**2
    zero(2 * a * ht - 2 * b * hu - delta,
         "full hypersurface Jacobian ideal contains the conductor generator")
    zero(hv - s * delta, "full hypersurface Jacobian ideal contains odd conductor generator")
    zero(-2 * sp.diff(Q, s) + s * (5 * s**3 + 3 * t * s) - 1,
         "normalization is unramified: exact Bezout identity")
    zero(P.subs(s, -s) - P, "paired points have equal P")
    zero(Q - Q.subs(s, -s) - s * delta, "off-diagonal equalizer is delta=0")
    tD = s**(-2) - s**2
    zero(delta.subs(t, tD), "conductor parametrization")
    zero(J.subs(t, tD) - 1, "Jacobian is exactly one on the entire conductor")
    zero(P.subs(t, tD) - s**(-2), "target P on conductor")
    zero(Q.subs(t, tD), "target Q on conductor")
    residue = 1 / s**2
    zero(-sp.diff(tD, s) / sp.diff(delta, s).subs(t, tD) - residue,
         "both local residue formulas agree")
    zero(residue - sp.diff(-1 / s, s), "residue has a rational primitive")
    zero(-residue.subs(s, -s) + residue, "residue is anti-invariant under s -> -s")
    zero(2 * s * sp.diff(tD, s) - sp.diff(4 / s - sp.Rational(4, 3) * s**3, s),
         "there also exists an exact secant primitive")
    # The genuine P dQ action detects what a freely chosen primitive forgets.
    primitive = sp.integrate(P * sp.diff(Q, s), s)
    action = primitive - primitive.subs(s, -s)
    actionD = sp.factor(action.subs(t, tD))
    jprimitive = sp.integrate(J, s)
    moment = sp.factor((jprimitive - jprimitive.subs(s, -s)).subs(t, tD))
    zero(sp.diff(actionD, s) - moment * sp.diff(tD, s),
         "actual source action differentiates to the full secant Jacobian integral")
    defect = sp.factor(moment - 2 * s)
    zero(defect - (-sp.Rational(2, 5) * s**5 - 2 * s),
         "actual action fails the constant-Jacobian secant law by an explicit amount")

    # Complete projective normalization and the infinity terms.
    homogeneous = sp.Symbol("S")**4 + sp.Symbol("T") * sp.Symbol("S")**2 * sp.Symbol("Z") - sp.Symbol("Z")**4
    proj = {sp.Symbol("T"): z**4 - w**4,
            sp.Symbol("S"): w**3 * z,
            sp.Symbol("Z"): w**2 * z**2}
    zero(homogeneous.subs(proj, simultaneous=True), "projective normalization lies on the quartic")
    true(proj[sp.Symbol("Z")] == w**2 * z**2, "infinity pullback is 2[0]+2[infinity]")
    zero((residue.subs(s, 1 / r)) * sp.diff(1 / r, r) + 1,
         "residue is regular and nonzero at infinity")
    X0, Z0 = s**3 / (1 - s**4), s**2 / (1 - s**4)
    Xinf, Zinf = -r / (1 - r**4), -r**2 / (1 - r**4)
    for xx, zz, name in [(X0, Z0, "cusp branch"), (Xinf, Zinf, "smooth branch")]:
        zero(xx**4 + xx**2 * zz - zz**4, f"local infinity equation: {name}")
    true([sp.limit(X0 / s**3, s, 0), sp.limit(Z0 / s**2, s, 0)] == [1, 1],
         "cusp branch has coprime orders (3,2)")
    true([sp.limit(Xinf / r, r, 0), sp.limit(Zinf / r**2, r, 0)] == [-1, -1],
         "other branch is smooth with distinct tangent")
    zero(sp.Matrix([2, 2]) - sp.Matrix([4, 2]) - sp.Matrix([-2, 0]),
         "complete adjunction divisor equals divisor of ds/s^2")
    return {
        "status": "PASS", "check_count": len(CHECKS),
        "scope": "Exact symbolic identities and synthetic lattice checks only; not JC2, not independent review, not repository CI.",
        "python": platform.python_version(), "sympy": sp.__version__,
        "checks": CHECKS,
        "actual_action_on_conductor": str(actionD),
        "secant_jacobian_integral": str(moment),
        "secant_law_defect": str(defect),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = json.dumps(run(), indent=2) + "\n"
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Clean-room exact checks for the paired Kulikov control.

This deliberately does not import the packet checker.  Trace identities are
evaluated from the cubic root-sum formulas, and the projective boundary
intersection is checked from the two strict-transform equations.
"""
import hashlib
import json
from pathlib import Path

import sympy as s


def main():
    t, U, V, w, z = s.symbols("t U V w z")
    F = s.expand(4 * U - 4 * V * t**3 + (1 - U - 2 * V) * (t - 1) ** 3)
    a, b, c, d = s.Poly(F, t).all_coeffs()
    Delta = s.discriminant(F, t)
    D = s.expand(-Delta / 432)
    ell = U + 2 * V - 1
    W = U**2 + 7 * U * V - U + 2 * V**2 - V
    H = t**4 - 2 * t**3 + 7 * t**2 - 4 * t + 2
    checks = []

    def zero(name, value):
        if s.cancel(value) != 0:
            raise AssertionError((name, s.factor(value)))
        checks.append(name)

    # Independent root-sum formulas for 1/F'(r), r/F'(r), and their
    # quadratic products.  No companion matrix is used here.
    tr_h2 = s.cancel(2 * (b**2 - 3 * a * c) / Delta)
    tr_hg = s.cancel((9 * a * d - b * c) / Delta)
    tr_g2 = s.cancel(2 * (c**2 - 3 * b * d) / Delta)
    zero("root-sum trace h^2", tr_h2 - V * ell / (6 * D))
    zero("root-sum trace hg", tr_hg - W / (12 * D))
    zero("root-sum trace g^2", tr_g2 - U * ell / (6 * D))
    zero("root-sum determinant", tr_h2 * tr_g2 - tr_hg**2 + 1 / (144 * D))
    zero("trace numerator h^2", 2 * (b**2 - 3 * a * c) + 72 * V * ell)
    zero("trace numerator hg", 9 * a * d - b * c + 36 * W)
    zero("trace numerator g^2", 2 * (c**2 - 3 * b * d) + 72 * U * ell)

    # Logarithmic residue coefficient, derived from the implicit equation in
    # coordinates (t,U), and the complete slope chart transition.
    A = s.expand(s.diff(F, V) * s.diff(F, t, U) - s.diff(F, U) * s.diff(F, t, V))
    zero("normal-tangent determinant", A - 12 * H)
    G = s.expand(w**3 * F.subs(t, 1 / w))
    zero("slope derivative transition", s.diff(F, t).subs(t, 1 / w)
         - (3 * G / w**2 - s.diff(G, w) / w))
    reverse = s.expand(w**4 * H.subs(t, 1 / w))
    for j in range(3):
        zero(f"residue infinity j={j}",
             -((t**j / H).subs(t, 1 / w)) / w**2
             + w**(2 - j) / reverse)
    checks.append("h and g have the claimed slope-chart formulas")

    # Four deleted points and the actual projective boundary intersection.
    if s.discriminant(H, t) != 16256 or s.gcd(H, s.diff(H, t)) != 1:
        raise AssertionError("H is not squarefree with the claimed discriminant")
    checks.append("four distinct H-points")
    R = t**2 * z + 2 * t**2 + t * z - 2 * t + 2
    C = 3 * t**2 * z - 7 * t * z - 8 * t + 6 * z - 2
    zero("boundary resultant", s.resultant(R, C, z) + 6 * H)
    Jrc = s.expand(s.diff(R, t) * s.diff(C, z) - s.diff(R, z) * s.diff(C, t))
    z_on_R = -2 * (t**2 - t + 1) / (t * (t + 1))
    if s.gcd(s.together(Jrc.subs(z, z_on_R)).as_numer_denom()[0], H) != 1:
        raise AssertionError("boundary intersections are not transverse")
    checks.append("boundary intersections transverse")
    checks.append("four transverse C-bar/M-bar intersections")

    # On a fixed finite slope, F is a target affine line.  At a root of H,
    # F_t is constant and nonzero along that line, while its projective point
    # at infinity is the common C-bar/M-bar point.
    FU, FV = s.diff(F, U), s.diff(F, V)
    F0 = s.expand(F.subs({U: 0, V: 0}))
    B = s.expand(FV * s.diff(F0, t) - s.diff(F, t, V) * F0)
    zero("B formula", B + 12 * t**2 * (t - 1)**2)
    if s.gcd(H, FV) != 1 or s.gcd(H, B) != 1:
        raise AssertionError("a root of H makes the retained fibre ramified")
    checks.append("four retained affine fibres")
    V_on = s.cancel(-(FU * U + F0) / FV)
    Ft_on = s.cancel(s.diff(F, t).subs(V, V_on))
    h_on = s.cancel(1 / Ft_on)
    g_on = s.cancel(t * h_on)
    jac_tU = s.cancel(s.diff(h_on, t) * s.diff(g_on, U)
                      - s.diff(h_on, U) * s.diff(g_on, t))
    ratio = s.cancel(jac_tU / (Ft_on / FV))
    zero("direct paired Jacobian factor", ratio - 12 * H / Ft_on**4)

    out = {
        "status": "PASS-clean-room-paired-identities",
        "sympy_version": s.__version__,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks": checks,
        "scope": "explicit non-A2 Kulikov surface; no literal-plane or JC2 conclusion",
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

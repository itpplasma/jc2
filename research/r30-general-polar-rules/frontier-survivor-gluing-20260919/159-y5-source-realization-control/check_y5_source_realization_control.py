#!/usr/bin/env python3
"""Exact algebraic control for the Y5/Y1 source-realization adapter.

The control is deliberately non-Keller.  It verifies an actual finite
normalization/open-plane model with a nodal nonproper-value curve and a
nonzero target residue, then records why finite source lifts still do not give
the SC-4 nonbounding/full-source extension.
"""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parent
NOTE = ROOT / "159-y5-source-realization-control.md"
RECEIPT = ROOT / "y5-source-realization-control.json"


def _check_control() -> dict[str, object]:
    x, y, u, v, z, p, q, t, eps, s = sp.symbols(
        "x y u v z p q t eps s"
    )

    # First stage: a quasi-finite nonproper polynomial map.
    u_src = x
    v_src = x * y**2 + y
    z_src = 2 * x * y + 1
    jac_h = sp.expand(
        sp.det(
            sp.Matrix(
                [
                    [sp.diff(u_src, x), sp.diff(u_src, y)],
                    [sp.diff(v_src, x), sp.diff(v_src, y)],
                ]
            )
        )
    )
    assert jac_h == z_src
    assert sp.expand(z_src**2 - 1 - 4 * u_src * v_src) == 0

    # Second stage: finite target change with a nodal image of u=0.
    p_mid = v**2 - 1
    q_mid = v * p_mid + u
    jac_g = sp.expand(
        sp.det(
            sp.Matrix(
                [
                    [sp.diff(p_mid, u), sp.diff(p_mid, v)],
                    [sp.diff(q_mid, u), sp.diff(q_mid, v)],
                ]
            )
        )
    )
    assert jac_g == -2 * v

    p_src = sp.expand(p_mid.subs({u: u_src, v: v_src}))
    q_src = sp.expand(q_mid.subs({u: u_src, v: v_src}))
    jac_f = sp.factor(
        sp.det(
            sp.Matrix(
                [
                    [sp.diff(p_src, x), sp.diff(p_src, y)],
                    [sp.diff(q_src, x), sp.diff(q_src, y)],
                ]
            )
        )
    )
    assert jac_f == sp.factor(-2 * v_src * z_src)
    assert jac_f != 1

    # Actual finite normalization in final target coordinates (p,q).
    f1 = sp.expand(v**2 - p - 1)
    f2 = sp.expand(z**2 - 1 - 4 * q * v + 4 * p * (p + 1))
    assert sp.expand(f1.subs({p: p_src, q: q_src, v: v_src})) == 0
    assert sp.expand(f2.subs({p: p_src, q: q_src, v: v_src, z: z_src})) == 0

    # The coordinate u=q-vp and the open-chart inverse y=(z-1)/(2u).
    u_chart = q - v * p
    y_chart = (z - 1) / (2 * u_chart)
    inverse_numerator = sp.factor(
        sp.together(u_chart * y_chart**2 + y_chart - v).as_numer_denom()[0]
    )
    assert sp.expand(inverse_numerator - (f2 + 4 * p * f1)) == 0

    # Smoothness of z^2=1+4uv: a simultaneous zero of all partials would
    # have u=v=z=0, which violates the defining equation by -1=0.
    smooth_relation = sp.expand(z**2 - 1 - 4 * u * v)
    assert smooth_relation.subs({u: 0, v: 0, z: 0}) == -1

    # Boundary E={u=0,z=-1}; its image is the nodal cubic D.
    d = sp.expand(q**2 - p**2 * (p + 1))
    p_param = t**2 - 1
    q_param = t * (t**2 - 1)
    assert sp.expand(d.subs({p: p_param, q: q_param})) == 0
    assert sp.factor(d) == d
    d_p = sp.factor(sp.diff(d, p))
    d_q = sp.diff(d, q)
    assert d.subs({p: 0, q: 0}) == 0
    assert d.subs({p: -sp.Rational(2, 3), q: 0}) != 0
    assert d_p == -p * (3 * p + 2)
    assert d_q == 2 * q

    # The residue of dp ^ dq / d on the normalization is dt/(t^2-1),
    # with nonzero residue at t=1.
    rho = sp.factor(
        sp.diff(p_param, t) / d_q.subs({p: p_param, q: q_param})
    )
    assert sp.simplify(rho - 1 / (t**2 - 1)) == 0
    assert sp.limit((t - 1) * rho, t, 1) == sp.Rational(1, 2)

    # The non-Keller normalization has extra branch values away from the
    # selected small loop: v=0 gives p=-1, while z=0 gives
    # q=v*(v**2-1)-1/(4*v).  At the two node parameters these are +/-1/4,
    # so a sufficiently small tube near (p,q)=(0,0) avoids them.
    q_z_branch = v * (v**2 - 1) - sp.Rational(1, 4) / v
    assert p_mid.subs(v, 0) == -1
    assert sp.limit(q_z_branch, v, 1) == -sp.Rational(1, 4)
    assert sp.limit(q_z_branch, v, -1) == sp.Rational(1, 4)

    # Exact escaping family: x=eps, y=-1/eps-s gives v -> s and the final
    # target point (s^2-1, s(s^2-1)) on D.
    y_escape = -1 / eps - s
    v_escape = sp.factor(v_src.subs({x: eps, y: y_escape}))
    p_escape = sp.factor(p_src.subs({x: eps, y: y_escape}))
    q_escape = sp.factor(q_src.subs({x: eps, y: y_escape}))
    assert sp.simplify(v_escape - (s + eps * s**2)) == 0
    assert sp.limit(v_escape, eps, 0) == s
    assert sp.simplify(sp.limit(p_escape, eps, 0) - (s**2 - 1)) == 0
    assert sp.simplify(sp.limit(q_escape, eps, 0) - s * (s**2 - 1)) == 0

    # At x=0 the source has z=1, so the z=-1 normalization component is
    # genuinely omitted.  Over u!=0 the displayed inverse recovers the source.
    assert z_src.subs(x, 0) == 1
    return {
        "map": {
            "intermediate": "(u,v)=(x, x*y^2+y)",
            "final": "(p,q)=(v^2-1, v*(v^2-1)+u)",
            "jacobian": str(jac_f),
            "quasi_finite_fiber_equation": "u*y^2+y-v=0; linear when u=0",
        },
        "normalization": {
            "equations": [
                "v^2-p-1=0",
                "z^2-1-4*q*v+4*p*(p+1)=0",
            ],
            "coordinate_u": "q-v*p",
            "open_source": "u!=0 inverse plus u=0,z=1",
            "omitted_boundary": "u=0,z=-1, parameter v",
            "finite_over_target": True,
            "smooth": True,
        },
        "nonproper_curve": {
            "equation": "q^2-p^2*(p+1)=0",
            "normalization": "p=t^2-1, q=t*(t^2-1)",
            "node": {"target": [0, 0], "parameters": [1, -1]},
            "smooth_parameter_locus": "t != 1,-1",
            "escaping_family": "x=eps, y=-1/eps-s",
        },
        "target_tube_residue": {
            "two_form": "dp^wedge_dq/(q^2-p^2*(p+1))",
            "normalization_residue": "dt/(t^2-1)",
            "residue_at_t=1": "1/2",
            "period_nonzero": True,
        },
        "adapter_scope": {
            "compactified_finite_preimage": True,
            "boundary_of_tube_lies_in_source": True,
            "source_h2": 0,
            "nonbounding_certificate_forced": False,
            "pullback_extension_forced": False,
            "status": "SOURCE_LABELLED_LIFTS_ONLY_NO_NONBOUNDING_EXTENSION",
        },
    }


def main() -> None:
    control = _check_control()
    receipt = {
        "schema": "jc2.y5.source-realization-control.v1",
        "status": "PASS_EXACT_Y5_SOURCE_REALIZATION_CONTROL_WITH_SCOPE",
        "note": "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/159-y5-source-realization-control/159-y5-source-realization-control.md",
        "note_sha256": hashlib.sha256(NOTE.read_bytes()).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "control": control,
        "first_unsupported_bridge": (
            "target tube period plus finite-normalization closed lifts "
            "does not force an extended nonzero full-source class in H_2(A2)"
        ),
        "nonclaims": [
            "The control is non-Keller and is not a JC2 counterexample.",
            "Finite normalization/open immersion does not imply source properness over a tube meeting the boundary.",
            "No source-uniform SC-4 transfer or trace-survival theorem follows.",
        ],
        "environment": {"python": platform.python_version(), "sympy": sp.__version__},
    }
    RECEIPT.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

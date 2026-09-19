#!/usr/bin/env python3
"""Exact bounded BD-3 boundary restriction and degree screen.

This is deliberately not a mate solver.  It replays the existing
``check_surface_component.py`` controls, then checks only the finite ``Y_a``
boundary contract from packet 08:

    E = {q=w=0, r=a} ~= A1_s,       z|_E = s,
    N = 3 + C, C >= 1,              deg(A|_E), deg(B|_E) >= N-1.

The last line is a necessary condition for a finite Keller normalizer under
the packet's hypotheses.  Every assertion below is finite and exact.
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import platform
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BASE_PATH = (
    REPO
    / "research"
    / "r30-general-polar-rules"
    / "frontier-native-fiber-trace-20260919"
    / "check_surface_component.py"
)


def load_base_checker():
    spec = importlib.util.spec_from_file_location("surface_component_controls", BASE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {BASE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_base_controls(base):
    capture = io.StringIO()
    with contextlib.redirect_stdout(capture):
        base.main()
    raw = capture.getvalue().strip()
    result = json.loads(raw)
    assert result["status"] == "PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW"
    return result


def degree(poly, variable):
    expanded = sp.expand(poly)
    if expanded == 0:
        return -1
    return int(sp.Poly(expanded, variable, domain="EX").degree())


def monomial_basis(gens):
    basis = [sp.Integer(1)]
    for g in gens:
        basis.append(g)
    for i, left in enumerate(gens):
        for right in gens[i:]:
            basis.append(sp.expand(left * right))
    assert len(basis) == 15
    return basis


def main() -> None:
    started = time.monotonic()
    base = load_base_checker()
    base_receipt = run_base_controls(base)

    q, w, r, z = base.q, base.w, base.r, base.z
    x, y, a = base.x, base.y, base.a
    sigma = sp.symbols("s")
    eq = [
        q * r - w * (w - 1),
        q * z - (w - 1) * (r - a),
        w * z - r * (r - a),
    ]
    embedding = {
        q: x,
        w: 1 + x * y,
        r: y * (1 + x * y),
        z: y * (y * (1 + x * y) - a),
    }
    for relation in eq:
        assert sp.expand(relation.subs(embedding, simultaneous=True)) == 0

    # The boundary line is the exact E={q=w=0,r=a}; z is its free coordinate.
    E_substitution = {q: 0, w: 0, r: a, z: sigma}
    assert all(sp.expand(f.subs(E_substitution, simultaneous=True)) == 0 for f in eq)
    assert all(
        sp.expand(g.subs(E_substitution, simultaneous=True) - value) == 0
        for g, value in ((q, 0), (w, 0), (r, a), (z, sigma))
    )

    # The old checker supplies the exact surface and smoothness controls.
    base_hash = hashlib.sha256(BASE_PATH.read_bytes()).hexdigest()

    # Every coordinate-degree <= 2 polynomial in q,w,r,z restricts to degree
    # <= 2 on E.  Check the complete 15-element monomial basis and a generic
    # coefficient combination, for several nonzero boundary parameters.
    generators = [q, w, r, z]
    basis = monomial_basis(generators)
    coefficients = sp.symbols("c0:15")
    generic_P = sp.expand(sum(c * m for c, m in zip(coefficients, basis)))
    degree_two_controls = []
    for aval in (1, 2, -1):
        restriction = sp.expand(
            generic_P.subs({a: aval, q: 0, w: 0, r: aval, z: sigma}, simultaneous=True)
        )
        assert degree(restriction, sigma) <= 2
        basis_degrees = [degree(m.subs({q: 0, w: 0, r: aval, z: sigma}), sigma) for m in basis]
        assert max(basis_degrees) <= 2
        degree_two_controls.append(
            {"a": aval, "generic_restriction_degree_bound": 2, "basis_max_degree": max(basis_degrees)}
        )

    # The reviewed finite-normalizer contract has C >= 1, hence N >= 4 and
    # every nonconstant boundary coordinate must have degree at least 3.
    C_min = 1
    N_min = 3 + C_min
    required_boundary_degree_min = N_min - 1
    assert (N_min, required_boundary_degree_min) == (4, 3)
    assert 2 < required_boundary_degree_min

    # A target shear is a polynomial automorphism of the target and preserves
    # the source Jacobian.  These two exact controls exhibit drops to degree
    # <= 2, so the necessary finite-normalizer bound rejects the sheared pair.
    P1 = z**3 + 2 * z
    Q1 = sp.expand(P1**2 + z**2 + 1)
    # Keep the original-plane check visibly tied to the literal Y_a embedding.
    z_plane = sp.expand(embedding[z].subs(a, 1))
    P1_plane = sp.expand(P1.subs({z: z_plane}, simultaneous=True))
    Q1_plane = sp.expand(Q1.subs({z: z_plane}, simultaneous=True))
    J1 = sp.expand(base.jac(P1_plane, Q1_plane))
    Q1_sheared = sp.expand(Q1_plane - P1_plane**2)
    assert sp.expand(base.jac(P1_plane, Q1_sheared) - J1) == 0
    A1 = sp.expand(P1.subs(E_substitution, simultaneous=True).subs(a, 1))
    B1 = sp.expand(Q1.subs(E_substitution, simultaneous=True).subs(a, 1))
    B1_drop = sp.expand(B1 - A1**2)
    assert (degree(A1, sigma), degree(B1, sigma), degree(B1_drop, sigma)) == (3, 6, 2)
    assert degree(B1_drop, sigma) < required_boundary_degree_min

    B2 = z**3 + 1
    P2 = sp.expand(B2**2 + z)
    Q2 = B2
    P2_plane = sp.expand(P2.subs({z: z_plane}, simultaneous=True))
    Q2_plane = sp.expand(Q2.subs({z: z_plane}, simultaneous=True))
    J2 = sp.expand(base.jac(P2_plane, Q2_plane))
    P2_sheared = sp.expand(P2_plane - Q2_plane**2)
    assert sp.expand(base.jac(P2_sheared, Q2_plane) - J2) == 0
    A2 = sp.expand(P2.subs(E_substitution, simultaneous=True).subs(a, 1))
    B2_boundary = sp.expand(Q2.subs(E_substitution, simultaneous=True).subs(a, 1))
    A2_drop = sp.expand(A2 - B2_boundary**2)
    assert (degree(A2, sigma), degree(B2_boundary, sigma), degree(A2_drop, sigma)) == (6, 3, 1)
    assert degree(A2_drop, sigma) < required_boundary_degree_min

    # Monomial cusp controls from packet 08.  The packet's local finite-map
    # calculation gives C=m-1 and therefore N=m+2; the A-projection bound is
    # N <= deg(A)+1=m+1, an exact contradiction for every tested m.
    cusp_controls = []
    for m in range(2, 8):
        A_cusp = sigma**m
        B_cusp = sigma ** (m + 1)
        common_derivative_factor = sp.gcd(sp.diff(A_cusp, sigma), sp.diff(B_cusp, sigma))
        C = degree(common_derivative_factor, sigma)
        N = 3 + C
        projection_upper_bound = degree(A_cusp, sigma) + 1
        assert C == m - 1
        assert N == m + 2
        assert N > projection_upper_bound
        cusp_controls.append(
            {
                "m": m,
                "deg_A": degree(A_cusp, sigma),
                "deg_B": degree(B_cusp, sigma),
                "C_from_gcd_derivatives": C,
                "N_from_packet_contract": N,
                "A_projection_upper_bound": projection_upper_bound,
                "contradiction": f"{N} > {projection_upper_bound}",
            }
        )

    # Old cubic non-Keller calibration, with a=1: (P,Q)=(q,z)=(x,s).
    P_old = x
    Q_old = sp.expand(z_plane)
    J_old = sp.expand(base.jac(P_old, Q_old))
    assert J_old == 3 * x * y**2 + 2 * y - 1
    assert sp.diff(J_old, x) != 0 or sp.diff(J_old, y) != 0
    U, V = sp.symbols("U V")
    generic_fiber_polynomial = sp.Poly(Q_old.subs(x, U) - V, y)
    assert generic_fiber_polynomial.degree() == 3
    assert generic_fiber_polynomial.LC() == U
    old_A = sp.expand(P_old.subs({x: 0, y: sigma}))
    old_B = sigma
    assert (degree(old_A, sigma), degree(old_B, sigma)) == (-1, 1)

    result = {
        "status": "PASS_EXACT_BD3_BOUNDARY_SCREEN_WITH_SCOPE",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "base_checker": str(BASE_PATH.relative_to(REPO)),
        "base_checker_sha256": base_hash,
        "base_controls_replayed": base_receipt["status"],
        "surface": "Y_a",
        "boundary": "E={q=w=0,r=a} ~= A1_s with z|E=s",
        "finite_normalizer_contract_used": {
            "C_assumption": "C>=1",
            "N": "3+C",
            "minimum_N": N_min,
            "necessary_bound": "deg(boundary coordinate)>=N-1",
            "minimum_required_boundary_degree": required_boundary_degree_min,
        },
        "coordinate_degree_le_two": {
            "complete_basis_size": len(basis),
            "basis": [str(m) for m in basis],
            "controls": degree_two_controls,
            "conclusion": "every coordinate-degree<=2 restriction has degree<=2 and fails the finite bound",
        },
        "target_shear_degree_drops": [
            {
                "orientation": "B -> B-A^2",
                "A": str(A1),
                "B": str(B1),
                "sheared_B": str(B1_drop),
                "degrees": [degree(A1, sigma), degree(B1, sigma), degree(B1_drop, sigma)],
                "jacobian_preserved": True,
                "finite_bound_rejects_sheared_pair": True,
            },
            {
                "orientation": "A -> A-B^2",
                "A": str(A2),
                "B": str(B2_boundary),
                "sheared_A": str(A2_drop),
                "degrees": [degree(A2, sigma), degree(B2_boundary, sigma), degree(A2_drop, sigma)],
                "jacobian_preserved": True,
                "finite_bound_rejects_sheared_pair": True,
            },
        ],
        "monomial_cusp_controls": cusp_controls,
        "old_cubic_non_keller_control": {
            "P": "x=q",
            "Q": "z=y(y(1+xy)-1)",
            "generic_fiber_degree_in_y": generic_fiber_polynomial.degree(),
            "jacobian": str(J_old),
            "is_constant_nonzero_jacobian": False,
            "boundary_degrees": [degree(old_A, sigma), degree(old_B, sigma)],
            "role": "non-Keller calibration only; finite-normalizer bound is not applied as a Keller conclusion",
        },
        "scope": (
            "Exact finite Y_a boundary-restriction controls under the packet-08 "
            "finite-normalizer contract. This checks coordinate-degree<=2 inputs, "
            "two explicit target-shear degree drops, monomial cusp parametrizations "
            "m=2..7, and the old cubic non-Keller control."
        ),
        "nonclaims": [
            "does not classify all Y_a normalizers",
            "does not prove existence of a finite Keller normalizer",
            "does not cover boundary degree>=3 non-monomial cusps",
            "does not transfer the Y_a screen to arbitrary JC2 sources or surfaces",
            "does not claim unrestricted JC2 or a counterexample",
        ],
        "first_unsupported_bridge": (
            "Applying the finite-normalizer contract to an arbitrary proposed JC2 "
            "source, or covering all degree>=3 non-monomial Y_a boundary profiles; "
            "the checker only consumes the supplied Y_a contract."
        ),
        "seconds": round(time.monotonic() - started, 3),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "independent_review": "PENDING",
        "full_repository_gate": "NOT_RUN_BY_BD3_WORKER",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact finite BD-4 boundary-profile screen.

This is a deliberately bounded test of the packet-08 ``Y_a`` boundary
contract.  It does not classify boundary curves and it does not construct a
finite Keller normalizer.  The checker verifies, for a small exact list of
birational polynomial parametrizations, the consequences of

    N = 3 + C,       C = deg gcd(A', B'),
    min(deg A, deg B) >= N - 1,
    max(deg A, deg B) >= N + 1.

The equality ``C = deg gcd(A',B')`` is used only as the packet-08/SG06
boundary-profile adapter for this finite screen.  The first global gap is
the applicability of that finite-normalizer contract to an arbitrary JC2
source.
"""
from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
import time
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
PACKET = REPO / "research/r30-general-polar-rules/frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md"
BD3_NOTE = REPO / "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/151-bd3-boundary-degree-screen/151-bd3-boundary-degree-screen.md"
BD3_REVIEW = REPO / "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/152-bd3-boundary-degree-review/152-bd3-boundary-degree-review.md"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def degree(poly: sp.Expr, variable: sp.Symbol) -> int:
    expanded = sp.expand(poly)
    if expanded == 0:
        return -1
    return int(sp.Poly(expanded, variable, domain="QQ").degree())


def gcd_degree(left: sp.Expr, right: sp.Expr, variable: sp.Symbol) -> int:
    common = sp.Poly(sp.gcd(sp.Poly(left, variable), sp.Poly(right, variable)), variable)
    return int(common.degree()) if not common.is_zero else -1


def birational_resultant(A: sp.Expr, B: sp.Expr, s: sp.Symbol, U: sp.Symbol, V: sp.Symbol) -> dict:
    resultant = sp.factor(sp.resultant(A - U, B - V, s))
    coefficient, factors = sp.factor_list(resultant)
    nonconstant = [(factor, exponent) for factor, exponent in factors if sp.Poly(factor, U, V).total_degree() > 0]
    assert len(nonconstant) == 1, (resultant, nonconstant)
    factor, exponent = nonconstant[0]
    # Exponent one is the exact finite birationality control for this list.
    assert exponent == 1, (resultant, exponent)
    assert sp.Poly(factor, U, V).is_irreducible
    return {
        "resultant_unit": str(coefficient),
        "implicit_factor": str(factor),
        "implicit_factor_total_degree": int(sp.Poly(factor, U, V).total_degree()),
        "generic_parametrization_degree": exponent,
    }


def leading_coefficient(poly: sp.Expr, variable: sp.Symbol) -> sp.Expr:
    return sp.Poly(poly, variable, domain="QQ").LC()


def target_shears(A: sp.Expr, B: sp.Expr, s: sp.Symbol) -> list[dict]:
    """Apply the only monomial top-degree shears that can lower a degree.

    If deg(B) is not divisible by deg(A), no polynomial p(A) can cancel the
    top term of B.  If it is divisible, the leading monomial of p suffices to
    witness a possible degree drop.  The reversed test is identical.
    """
    da, db = degree(A, s), degree(B, s)
    la, lb = leading_coefficient(A, s), leading_coefficient(B, s)
    records: list[dict] = []
    if da > 0 and db % da == 0:
        k = db // da
        coefficient = sp.cancel(lb / la**k)
        sheared = sp.expand(B - coefficient * A**k)
        if degree(sheared, s) < db:
            records.append(
                {
                    "direction": "B_minus_p_of_A",
                    "p": f"({coefficient})*T**{k}",
                    "before_degree": db,
                    "after_degree": degree(sheared, s),
                    "sheared_polynomial": str(sheared),
                }
            )
    if db > 0 and da % db == 0:
        k = da // db
        coefficient = sp.cancel(la / lb**k)
        sheared = sp.expand(A - coefficient * B**k)
        if degree(sheared, s) < da:
            records.append(
                {
                    "direction": "A_minus_p_of_B",
                    "p": f"({coefficient})*T**{k}",
                    "before_degree": da,
                    "after_degree": degree(sheared, s),
                    "sheared_polynomial": str(sheared),
                }
            )
    return records


def profile(name: str, A: sp.Expr, B: sp.Expr, s: sp.Symbol, U: sp.Symbol, V: sp.Symbol) -> dict:
    da, db = degree(A, s), degree(B, s)
    C = gcd_degree(sp.diff(A, s), sp.diff(B, s), s)
    assert C >= 0
    N = 3 + C
    min_required = N - 1
    max_required = N + 1
    min_degree = min(da, db)
    max_degree = max(da, db)
    direct_min_pass = min_degree >= min_required
    direct_max_pass = max_degree >= max_required
    shears = target_shears(A, B, s)
    for shear in shears:
        assert shear["after_degree"] < shear["before_degree"]
        assert min(da, shear["after_degree"]) < min_required
    return {
        "name": name,
        "A": str(A),
        "B": str(B),
        "deg_A": da,
        "deg_B": db,
        "C_from_gcd_derivatives": C,
        "N": N,
        "minimum_required_degree": min_required,
        "maximum_required_degree": max_required,
        "direct_min_bound_passes": direct_min_pass,
        "direct_max_bound_passes": direct_max_pass,
        "screen_survives": direct_min_pass and direct_max_pass,
        "target_shears_with_degree_drop": shears,
        "birationality": birational_resultant(A, B, s, U, V),
    }


def main() -> None:
    started = time.monotonic()
    s, U, V = sp.symbols("s U V")

    # Non-monomial profiles.  The first two are deliberately excluded by the
    # max-degree bound or by a legal target shear; the latter three survive
    # this finite necessary-condition screen.
    A3 = s**3 - 3 * s
    A4 = s**4 - sp.Rational(4, 3) * s**3 + 2 * s**2 - 4 * s
    profiles = [
        profile(
            "nonmonomial_cubic_equal_degree_shear",
            A3,
            s**3 + sp.Rational(3, 2) * s**2 - 6 * s,
            s,
            U,
            V,
        ),
        profile("nonmonomial_cubic_degree_5_survivor", A3, s**5 - sp.Rational(5, 4) * s**4, s, U, V),
        profile(
            "nonmonomial_quartic_equal_degree_shear",
            A4,
            s**4 - sp.Rational(4, 3) * s**3 + 4 * s**2 - 8 * s,
            s,
            U,
            V,
        ),
        profile(
            "nonmonomial_quartic_degree_5_survivor",
            A4,
            s**5 - sp.Rational(5, 4) * s**4 + sp.Rational(5, 2) * s**2 - 5 * s,
            s,
            U,
            V,
        ),
        profile(
            "nonmonomial_quartic_degree_6_C2_survivor",
            s**4 + s**3,
            s**6 - sp.Rational(3, 2) * s**5,
            s,
            U,
            V,
        ),
    ]

    # Monomial cusp controls are retained as a small independent calibration
    # of the same N=3+C versus projection-degree contradiction.
    monomial_controls = []
    for m in (2, 3, 4):
        result = profile(f"monomial_cusp_m{m}", s**m, s ** (m + 1), s, U, V)
        assert not result["screen_survives"]
        assert result["N"] == m + 2
        assert result["maximum_required_degree"] > result["deg_B"]
        monomial_controls.append(result)

    by_name = {item["name"]: item for item in profiles}
    assert not by_name["nonmonomial_cubic_equal_degree_shear"]["screen_survives"]
    assert by_name["nonmonomial_cubic_equal_degree_shear"]["target_shears_with_degree_drop"]
    assert by_name["nonmonomial_quartic_equal_degree_shear"]["target_shears_with_degree_drop"]
    assert not by_name["nonmonomial_quartic_equal_degree_shear"]["screen_survives"]
    assert by_name["nonmonomial_cubic_degree_5_survivor"]["screen_survives"]
    assert by_name["nonmonomial_quartic_degree_5_survivor"]["screen_survives"]
    assert by_name["nonmonomial_quartic_degree_6_C2_survivor"]["screen_survives"]
    assert not by_name["nonmonomial_cubic_degree_5_survivor"]["target_shears_with_degree_drop"]
    assert not by_name["nonmonomial_quartic_degree_5_survivor"]["target_shears_with_degree_drop"]
    assert not by_name["nonmonomial_quartic_degree_6_C2_survivor"]["target_shears_with_degree_drop"]

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, check=True, capture_output=True, text=True
    ).stdout.strip()
    receipt = {
        "schema": "jc2.bd4.boundary-profiles.v1",
        "status": "PASS_EXACT_BD4_FINITE_BOUNDARY_PROFILE_SCREEN_WITH_SCOPE",
        "scope": "Exact finite Y_a boundary parametrizations only; no universal profile classification or finite Keller reconstruction.",
        "base_commit": commit,
        "packet_sha256": sha256(PACKET),
        "bd3_note_sha256": sha256(BD3_NOTE),
        "bd3_review_sha256": sha256(BD3_REVIEW),
        "contract": {
            "N": "3+C",
            "C_adapter": "deg gcd(A',B')",
            "minimum_degree": "N-1",
            "maximum_degree": "N+1",
        },
        "cubic_consequence": "deg_A=3 forces C=1, N=4, deg_B>=5 under both bounds.",
        "quartic_consequence": "deg_A=4 forces C in {1,2}; C=1 requires deg_B>=5 and C=2 requires deg_B>=6.",
        "profiles": profiles,
        "monomial_controls": monomial_controls,
        "first_unsupported_bridge": "Applying the finite Y_a normalizer contract and the C=deg gcd(A',B') adapter to arbitrary JC2 sources, or classifying all degree>=3 non-monomial profiles.",
        "nonclaims": [
            "A surviving profile only passes necessary degree/shear screens.",
            "No finite Keller normalizer is constructed.",
            "No arbitrary-source statement or unrestricted JC2 conclusion follows.",
        ],
        "python": sys.version,
        "platform": platform.platform(),
        "sympy": sp.__version__,
        "elapsed_seconds": round(time.monotonic() - started, 6),
    }
    output = HERE / "bd4-boundary-profiles.json"
    output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

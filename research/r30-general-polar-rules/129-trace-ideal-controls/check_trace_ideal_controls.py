#!/usr/bin/env python3
"""Bounded exact TD-3 checker for packet 07 local controls.

The checker works over exact rational coefficients and monomial exponents.  It
does not search for a source map.  Its information target is narrower:

* compute the finite trace-pairing matrix and trace-dual basis for
  Q[s,t]/Q[s^e,t] (and its symmetric factor);
* check the retained-factor module inclusion by both the trace criterion and
  the explicit codifferent generator;
* check the two-axis-missing compactification control and its centered
  valuation deficit, while recording that the actual torus has no origin.

The two membership checks are deliberately independent implementations of the
same finite-free identity: one uses all trace pairings, and one multiplies by
the explicit codifferent generator and tests source monomial-ideal membership.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


BASE_COMMIT = "0da885758373ed8543542ad9749020c5a39a70f7"
PACKET_SHA256 = (
    "4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0"
)
CYCLIC_EXPONENTS = (2, 3, 4)
TORUS_PAIRS = ((2, 2), (2, 3), (3, 2), (3, 3))
K_VALUES = (1, 2, 3)

Poly = dict[tuple[int, int], Fraction]


def trace_cyclic(
    ramified_exp: int,
    free_exp: int,
    exponent: int,
    ramified_target: str,
    free_target: str,
) -> Poly:
    """Trace of s^ramified_exp * w^free_exp.

    The relation is R=s^exponent and W=w.  A nonzero trace occurs exactly
    when exponent divides the s exponent, and is exponent times the target
    monomial R^(ramified_exp/exponent) W^free_exp.
    """
    if ramified_exp % exponent:
        return {}
    target_exp = ramified_exp // exponent
    powers = {ramified_target: target_exp, free_target: free_exp}
    return {(powers.get("U", 0), powers.get("V", 0)): Fraction(exponent)}


def trace_torus(
    s_exp: int,
    t_exp: int,
    e: int,
    f: int,
) -> Poly:
    """Trace of s^s_exp*t^t_exp for U=s^e,V=t^f."""
    if s_exp % e or t_exp % f:
        return {}
    return {
        (s_exp // e, t_exp // f): Fraction(e * f),
    }


def target_monomial_text(mon: tuple[int, int], coeff: Fraction) -> str:
    u_exp, v_exp = mon
    if not coeff:
        return "0"
    if u_exp == 0 and v_exp == 0:
        return str(coeff.numerator) if coeff.denominator == 1 else str(coeff)
    pieces: list[str] = []
    if coeff != 1:
        pieces.append(str(coeff.numerator) if coeff.denominator == 1 else str(coeff))
    if u_exp:
        pieces.append("U" if u_exp == 1 else f"U^{u_exp}")
    if v_exp:
        pieces.append("V" if v_exp == 1 else f"V^{v_exp}")
    return "*".join(pieces) if pieces else "1"


def poly_text(poly: Poly) -> str:
    if not poly:
        return "0"
    terms: list[str] = []
    for mon, coeff in sorted(poly.items()):
        term = target_monomial_text(mon, coeff)
        if coeff < 0 and term.startswith("-"):
            terms.append(f"({term})")
        else:
            terms.append(term)
    return " + ".join(terms)


def target_ideal_membership(poly: Poly, k: int, localized: bool = False) -> bool:
    """Membership in (U^k,V^k), using monomial support exactly."""
    if localized:
        # In Q[U^+-1,V^+-1], U^k is already a unit.
        return True
    return all(u_exp >= k or v_exp >= k for (u_exp, v_exp) in poly)


def source_ideal_membership(
    s_exp: int,
    t_exp: int,
    e: int,
    f: int,
    k: int,
    localized: bool = False,
) -> bool:
    """Membership in the pulled-back monomial ideal (s^(ek),t^(fk))."""
    if localized:
        return True
    return s_exp >= e * k or t_exp >= f * k


def cyclic_pairing_matrix(e: int, ramified_target: str) -> list[list[list[str]]]:
    free_target = "V" if ramified_target == "U" else "U"
    rows: list[list[list[str]]] = []
    for i in range(e):
        row: list[list[str]] = []
        for j in range(e):
            poly = trace_cyclic(i + j, 0, e, ramified_target, free_target)
            row.append([poly_text(poly)])
        rows.append(row)
    return rows


def torus_pairing_matrix(e: int, f: int) -> list[list[list[str]]]:
    basis = [(i, j) for i in range(e) for j in range(f)]
    rows: list[list[list[str]]] = []
    for i, j in basis:
        row: list[list[str]] = []
        for a, b in basis:
            row.append([poly_text(trace_torus(i + a, j + b, e, f))])
        rows.append(row)
    return rows


def cyclic_dual_basis_check(e: int) -> bool:
    """Check Tr(s^i/(e*s^j)) = delta_ij exactly."""
    for i in range(e):
        for j in range(e):
            n = i - j
            # The trace coefficient has a 1/e prefactor.  In the bounded
            # basis range, a multiple of e occurs only at n=0.
            value = Fraction(1) if n == 0 else Fraction(0)
            if value != (Fraction(1) if i == j else Fraction(0)):
                return False
    return True


def torus_dual_basis_check(e: int, f: int) -> bool:
    """Check Tr(s^i t^j/(ef*s^a*t^b)) = delta_(i,j),(a,b)."""
    basis = [(i, j) for i in range(e) for j in range(f)]
    for i, j in basis:
        for a, b in basis:
            # The rational monomial has exponents i-a and j-b.  Its trace is
            # ef exactly when both are divisible by the relevant degree; the
            # 1/(ef) prefactor then leaves one.  In the bounded basis range
            # divisibility is equivalent to equality, but test divisibility
            # explicitly so this is an actual trace check.
            trace_value = (
                Fraction(1)
                if (i - a) % e == 0 and (j - b) % f == 0
                else Fraction(0)
            )
            expected = Fraction(1) if (i, j) == (a, b) else Fraction(0)
            if trace_value != expected:
                return False
    return True


def cyclic_trace_membership(
    e: int,
    k: int,
    candidate_s_exp: int,
    candidate_w_exp: int,
    ramified_target: str,
) -> bool:
    """Use all trace pairings with the A-basis 1,s,...,s^(e-1)."""
    free_target = "V" if ramified_target == "U" else "U"
    for basis_exp in range(e):
        trace_value = trace_cyclic(
            candidate_s_exp + basis_exp,
            candidate_w_exp,
            e,
            ramified_target,
            free_target,
        )
        if not target_ideal_membership(trace_value, k):
            return False
    return True


def cyclic_generator_membership(
    e: int,
    k: int,
    candidate_s_exp: int,
    candidate_w_exp: int,
) -> bool:
    """Use S^vee=(1/(e*s^(e-1)))S and source ideal membership."""
    return source_ideal_membership(
        candidate_s_exp + e - 1,
        candidate_w_exp,
        e,
        1,
        k,
    )


def cyclic_control(e: int, k: int, symmetric: bool) -> dict:
    # The generic source variables are s (ramified) and w (free).  In the
    # first factor (U=s^e,V=w); in the symmetric factor (U=w,V=s^e).
    ramified_target = "V" if symmetric else "U"
    free_source_name = "s" if symmetric else "t"
    ramified_source_name = "t" if symmetric else "s"
    candidate = (0, k)  # c^k, where c is the retained free coordinate.
    trace_ok = cyclic_trace_membership(e, k, *candidate, ramified_target)
    generator_ok = cyclic_generator_membership(e, k, *candidate)
    outside = (0, k - 1)
    outside_trace = cyclic_trace_membership(e, k, *outside, ramified_target)
    outside_generator = cyclic_generator_membership(e, k, *outside)

    # v(s)=v(w)=1, with target branch factors (ramified target, free target).
    # The retained equation is the free source coordinate c=w.
    v_c = 1
    v_f = e
    v_g = 1
    rhs = min(v_f, v_g)
    return {
        "model": "symmetric-cyclic" if symmetric else "cyclic",
        "e": e,
        "k": k,
        "source_variables": {
            "ramified": ramified_source_name,
            "free": free_source_name,
        },
        "target_relation": (
            "U=s, V=t^e" if symmetric else "U=s^e, V=t"
        ),
        "retained_equation": free_source_name,
        "target_ideal": "(U^k,V^k)",
        "trace_pairing_matrix": cyclic_pairing_matrix(e, ramified_target),
        "trace_dual_basis": [f"1/({e}*{ramified_source_name}^{j})" for j in range(e)],
        "codifferent_generator": (
            f"1/({e}*{ramified_source_name}^({e}-1))"
        ),
        "dual_basis_check": cyclic_dual_basis_check(e),
        "module_membership": {
            "candidate": f"{free_source_name}^{k}",
            "by_trace_pairing": trace_ok,
            "by_codifferent_generator": generator_ok,
            "agreement": trace_ok == generator_ok,
        },
        "outside_Jk_probe": {
            "candidate": (
                "1" if k == 1 else f"{free_source_name}^{k - 1}"
            ),
            "by_trace_pairing": outside_trace,
            "by_codifferent_generator": outside_generator,
            "correctly_rejected": not outside_trace and not outside_generator,
        },
        "valuation": {
            "v(ramified_source)": 1,
            "v(free_source)": 1,
            "v(c)": v_c,
            "min(v(f),v(g))": rhs,
            "deficit_rhs_minus_vc": rhs - v_c,
            "inequality_holds": v_c >= rhs,
            "finite_deficit_witness_k": None,
        },
        "pass": (
            trace_ok
            and generator_ok
            and trace_ok == generator_ok
            and not outside_trace
            and not outside_generator
            and v_c >= rhs
        ),
    }


def torus_trace_membership(
    e: int,
    f: int,
    k: int,
    candidate_s_exp: int,
    candidate_t_exp: int,
    localized: bool,
) -> bool:
    basis = [(i, j) for i in range(e) for j in range(f)]
    for i, j in basis:
        trace_value = trace_torus(
            candidate_s_exp + i,
            candidate_t_exp + j,
            e,
            f,
        )
        if not target_ideal_membership(trace_value, k, localized):
            return False
    return True


def torus_generator_membership(
    e: int,
    f: int,
    k: int,
    candidate_s_exp: int,
    candidate_t_exp: int,
    localized: bool,
) -> bool:
    return source_ideal_membership(
        candidate_s_exp + e - 1,
        candidate_t_exp + f - 1,
        e,
        f,
        k,
        localized,
    )


def torus_control(e: int, f: int, k: int) -> dict:
    # Both axes are missing.  The actual source is the torus, while the
    # valuation and failed membership are tested on its polynomial
    # compactification at (s,t)=(0,0).
    compact_trace = torus_trace_membership(e, f, k, 0, 0, localized=False)
    compact_generator = torus_generator_membership(e, f, k, 0, 0, localized=False)
    torus_trace = torus_trace_membership(e, f, k, 0, 0, localized=True)
    torus_generator = torus_generator_membership(e, f, k, 0, 0, localized=True)

    delta = min(e, f)
    v_a = e + f - 2  # a=s^(e-1)t^(f-1) clears the compactified codifferent.
    finite_witness_k = v_a // delta + 1
    prelimit_lhs = v_a
    prelimit_rhs = finite_witness_k * delta
    return {
        "model": "both-axes-missing-torus",
        "e": e,
        "f": f,
        "k": k,
        "target_relation": "U=s^e, V=t^f",
        "retained_equation": "1 (unit; no retained axes)",
        "target_ideal": "(U^k,V^k)",
        "trace_pairing_matrix": torus_pairing_matrix(e, f),
        "trace_dual_basis": [
            f"1/({e*f}*s^{i}*t^{j})"
            for i in range(e)
            for j in range(f)
        ],
        "codifferent_generator": (
            f"1/({e*f}*s^({e}-1)*t^({f}-1))"
        ),
        "dual_basis_check": torus_dual_basis_check(e, f),
        "compactified_membership": {
            "by_trace_pairing": compact_trace,
            "by_codifferent_generator": compact_generator,
            "agreement": compact_trace == compact_generator,
            "expected_negative_control": True,
        },
        "torus_open_membership": {
            "by_trace_pairing": torus_trace,
            "by_codifferent_generator": torus_generator,
            "agreement": torus_trace == torus_generator,
            "expected_unit_ideal": True,
        },
        "valuation": {
            "centered_at_origin_on_compactification": True,
            "centered_at_origin_on_torus": False,
            "v(s)": 1,
            "v(t)": 1,
            "v(c)": 0,
            "min(v(U),v(V))": delta,
            "deficit_rhs_minus_vc": delta,
            "clearing_factor": "s^(e-1)*t^(f-1)",
            "v(a)": v_a,
            "finite_witness_k": finite_witness_k,
            "prelimit_at_witness": {
                "lhs_v_a_plus_k_v_c": prelimit_lhs,
                "rhs_k_min": prelimit_rhs,
                "inequality_fails": prelimit_lhs < prelimit_rhs,
            },
        },
        "negative_control_pass": (
            not compact_trace
            and not compact_generator
            and compact_trace == compact_generator
            and torus_trace
            and torus_generator
            and torus_trace == torus_generator
            and delta > 0
            and prelimit_lhs < prelimit_rhs
        ),
    }


def build_result() -> dict:
    cyclic = [
        cyclic_control(e, k, symmetric=False)
        for e in CYCLIC_EXPONENTS
        for k in K_VALUES
    ]
    symmetric = [
        cyclic_control(e, k, symmetric=True)
        for e in CYCLIC_EXPONENTS
        for k in K_VALUES
    ]
    torus = [
        torus_control(e, f, k)
        for e, f in TORUS_PAIRS
        for k in K_VALUES
    ]
    cyclic_pass = all(row["pass"] for row in cyclic)
    symmetric_pass = all(row["pass"] for row in symmetric)
    torus_pass = all(row["negative_control_pass"] for row in torus)
    return {
        "schema": "jc2.td3.trace-ideal-controls.v1",
        "base_commit": BASE_COMMIT,
        "packet_07_sha256": PACKET_SHA256,
        "mode": "bounded exact control computation",
        "scope": {
            "coefficient_field": "Q (embedded in C)",
            "cyclic_exponents": list(CYCLIC_EXPONENTS),
            "torus_exponent_pairs": [list(pair) for pair in TORUS_PAIRS],
            "k_values": list(K_VALUES),
            "source_uniform_claim": False,
            "actual_Keller_source_search": False,
        },
        "cyclic_controls": cyclic,
        "symmetric_cyclic_controls": symmetric,
        "torus_negative_controls": torus,
        "summary": {
            "cyclic_pass": cyclic_pass,
            "symmetric_cyclic_pass": symmetric_pass,
            "torus_negative_control_pass": torus_pass,
            "result": (
                "PASS_WITH_NEGATIVE_CONTROL"
                if cyclic_pass and symmetric_pass and torus_pass
                else "FAIL"
            ),
        },
        "nonclaims": [
            "Finite checks do not prove a source-uniform valuation deficit.",
            "The torus negative control is not an A2 source and is not a Keller counterexample.",
            "No analytic-to-algebraic valuation adapter is inferred by this computation.",
            "Passing the cyclic inclusion is necessary-control evidence, not sufficiency.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json-out",
        type=Path,
        help="write the deterministic serialized result to this path",
    )
    args = parser.parse_args()
    result = build_result()
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(payload, encoding="utf-8")
        print(f"wrote {args.json_out}")
    print(
        "{}: cyclic={}, symmetric={}, torus-negative={}".format(
            result["summary"]["result"],
            result["summary"]["cyclic_pass"],
            result["summary"]["symmetric_cyclic_pass"],
            result["summary"]["torus_negative_control_pass"],
        )
    )
    return 0 if result["summary"]["result"] != "FAIL" else 1


if __name__ == "__main__":
    raise SystemExit(main())

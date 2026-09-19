#!/usr/bin/env python3
"""Exact field-trace replay for the three supplied SC-3 source sections.

The calculation is deliberately done on the dense centered chart a != 0.  It
uses the cubic quotient in the slope t=(y-1)/(x-1), then computes the trace of
the three rational functions b_i by multiplication in that cubic quotient.
It is an instance calculation for packet 07, not a source-uniform theorem.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp


PACKET_REL = (
    "research/r30-general-polar-rules/frontier-survivor-gluing-20260919/"
    "07-strong-global-control-and-second-cohomology.md"
)
PACKET_SHA256 = "7ac16acacb2a98831010cf538235114917b8ce691ceb99368d1e7ce7d8946415"


def _factor_text(expr: sp.Expr) -> str:
    return str(sp.factor(expr))


def _zero(expr: sp.Expr, label: str) -> None:
    if sp.expand(expr) != 0:
        raise AssertionError(f"{label}: expected zero, got {sp.factor(expr)}")


def _poly_reduce(expr: sp.Expr, modulus: sp.Poly, domain) -> sp.Poly:
    return sp.Poly(expr, modulus.gens[0], domain=domain).rem(modulus)


def _rational_reduce(
    numerator: sp.Expr, denominator: sp.Expr, modulus: sp.Poly, domain
) -> sp.Poly:
    num = _poly_reduce(numerator, modulus, domain)
    den = _poly_reduce(denominator, modulus, domain)
    inverse = sp.invert(den, modulus)
    return num.mul(inverse).rem(modulus)


def _trace_from_reduced(element: sp.Poly, modulus: sp.Poly, domain) -> sp.Expr:
    t = modulus.gens[0]
    degree = modulus.degree()
    diagonal = []
    for power in range(degree):
        product = element.mul(sp.Poly(t**power, t, domain=domain)).rem(modulus)
        diagonal.append(product.nth(power))
    return sp.cancel(sum(diagonal))


def _specialized_trace(u_value: int, v_value: int) -> list[sp.Rational]:
    """Independent QQ replay after specialization of the target point."""

    t = sp.symbols("t")
    s = 1 - 2 * t + 2 * t**2
    r0 = 2 - 2 * t + 2 * t**2
    a1 = sp.expand((3 - t) - 3 * u_value * s)
    b1 = sp.expand(4 - 2 * t + 6 * u_value)
    a2 = sp.expand((3 * t**2 - t) - 3 * v_value * s)
    b2 = sp.expand(-2 + 4 * t + 6 * v_value)
    c = sp.expand(b1 * a2 - b2 * a1)
    modulus = sp.Poly(c, t, domain=sp.QQ).monic()
    native = sp.expand(-b1)
    denominator = a1
    n0 = sp.expand(native * s - 2 * denominator)
    d0 = sp.expand(denominator * r0 + native * (t + t**2))
    values = []
    for factor in (1, t, t**2):
        element = _rational_reduce(
            9 * factor * n0**2, d0**2, modulus, sp.QQ
        )
        values.append(_trace_from_reduced(element, modulus, sp.QQ))
    return values


def _main() -> dict[str, object]:
    repo = Path(__file__).resolve().parents[4]
    packet = repo / PACKET_REL
    packet_hash = hashlib.sha256(packet.read_bytes()).hexdigest()
    if packet_hash != PACKET_SHA256:
        raise RuntimeError(
            f"frozen packet hash mismatch: expected {PACKET_SHA256}, got {packet_hash}"
        )

    U, V, t = sp.symbols("U V t")
    domain = sp.QQ.frac_field(U, V)

    slope_s = 1 - 2 * t + 2 * t**2
    radial_r = 2 - 2 * t + 2 * t**2
    a1 = sp.expand((3 - t) - 3 * U * slope_s)
    b1 = sp.expand(4 - 2 * t + 6 * U)
    a2 = sp.expand((3 * t**2 - t) - 3 * V * slope_s)
    b2 = sp.expand(-2 + 4 * t + 6 * V)
    eliminant = sp.expand(b1 * a2 - b2 * a1)
    leading = sp.Poly(eliminant, t, domain=domain).LC()
    modulus = sp.Poly(sp.cancel(eliminant / leading), t, domain=domain)
    if modulus.degree() != 3 or modulus.LC() != 1:
        raise AssertionError("the centered target quotient is not a monic cubic")

    # On a != 0, put x=1+a and y=1+a*t.  The two target equations are
    # a*(a_i*a+b_i)=0; the removed base-point factor is a, and the remaining
    # equation gives a=-b1/a1.  The second equation is precisely eliminant=0.
    native = sp.expand(-b1)
    denominator = a1
    a_expr = sp.cancel(native / denominator)
    if sp.cancel(a_expr * a1 + b1) != 0:
        raise AssertionError("slope reconstruction of a failed")
    second_numerator = sp.expand(b2 * denominator + native * a2)
    if _poly_reduce(second_numerator, modulus, domain).as_expr() != 0:
        raise AssertionError("second target equation does not reduce modulo the cubic")

    # In centered coordinates, q=3*a*(a*slope_s-2) and
    # r=a^2*(a* (t+t^2)+radial_r).  Hence the three supplied b_i reduce to
    # the following expressions in the cubic quotient.
    n0 = sp.expand(native * slope_s - 2 * denominator)
    d0 = sp.expand(denominator * radial_r + native * (t + t**2))
    traces = []
    reduced_elements = []
    for factor in (1, t, t**2):
        element = _rational_reduce(
            9 * factor * n0**2, d0**2, modulus, domain
        )
        reduced_elements.append(element)
        traces.append(sp.factor(_trace_from_reduced(element, modulus, domain)))

    delta = sp.expand(
        U**4
        + 8 * U**3 * V
        - 2 * U**3
        + 24 * U**2 * V**2
        - 6 * U**2 * V
        + U**2
        + 8 * U * V**3
        - 2 * U * V
        + 4 * V**4
        - 4 * V**3
        + V**2
    )
    expected = [
        18 * U * (U + 2 * V - 1) / delta,
        9 * (U**2 + 6 * U * V - U + 2 * V**2 - V) / delta,
        18 * V * (U + 2 * V - 1) / delta,
    ]
    for index, (actual, target) in enumerate(zip(traces, expected), start=1):
        _zero(sp.together(actual - target), f"trace b_{index}")

    linear = 4 * U + 2 * V - 1
    discriminant = sp.factor(sp.discriminant(modulus.as_expr(), t))
    _zero(
        sp.together(discriminant + 243 * delta / linear**4),
        "cubic discriminant",
    )
    factor_list = sp.factor_list(delta)
    if len(factor_list[1]) != 1 or factor_list[1][0][1] != 1:
        raise AssertionError("the trace pole divisor is not irreducible and squarefree")
    if factor_list[1][0][0] != delta:
        raise AssertionError("factor-list normalization changed Delta")

    numerators = [sp.together(item).as_numer_denom()[0] for item in expected]
    gcds = [
        sp.gcd(sp.Poly(delta, U, V), sp.Poly(numerator, U, V)).as_expr()
        for numerator in numerators
    ]
    if any(gcd != 1 for gcd in gcds):
        raise AssertionError(f"trace numerator cancellation was missed: {gcds}")
    if sp.gcd(
        sp.Poly(delta, U, V), sp.Poly(sp.diff(delta, U), U, V)
    ).as_expr() != 1 or sp.gcd(
        sp.Poly(delta, U, V), sp.Poly(sp.diff(delta, V), U, V)
    ).as_expr() != 1:
        raise AssertionError("Delta is not squarefree in the target plane")

    sample_points = [(2, 3), (3, 2), (2, 4), (4, 3)]
    specialized = []
    for u_value, v_value in sample_points:
        expected_at_point = [
            sp.cancel(item.subs({U: u_value, V: v_value})) for item in expected
        ]
        actual_at_point = _specialized_trace(u_value, v_value)
        if actual_at_point != expected_at_point:
            raise AssertionError(
                f"specialized trace mismatch at {(u_value, v_value)}: "
                f"{actual_at_point} != {expected_at_point}"
            )
        specialized.append(
            {
                "point": [u_value, v_value],
                "traces": [str(value) for value in actual_at_point],
            }
        )

    code_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    return {
        "schema": "jc2.sc3.field-trace-replay.v1",
        "status": "PASS_EXACT_FIELD_TRACES_WITH_TARGET_POLE",
        "packet": PACKET_REL,
        "packet_sha256": packet_hash,
        "code_sha256": code_hash,
        "quotient": {
            "chart": "a=x-1 != 0, t=(y-1)/(x-1)",
            "degree": 3,
            "leading_factor": str(sp.factor(leading)),
            "monic_cubic": _factor_text(modulus.as_expr()),
            "discriminant": _factor_text(discriminant),
        },
        "traces": [str(value) for value in traces],
        "trace_pole_divisor": _factor_text(delta),
        "trace_numerator_gcds": [str(value) for value in gcds],
        "specialized_replays": specialized,
        "interpretation": {
            "field_trace": "All three supplied b_i have nonzero generic field traces.",
            "target_pole": "Each trace has a genuine simple pole along the irreducible squarefree Delta=0 divisor.",
            "cohomology": "A nonzero field trace and a target pole do not by themselves prove nonzero target de Rham trace class.",
        },
        "nonclaims": [
            "No trace-class nonvanishing theorem on the target complement.",
            "No source-uniform statement beyond the displayed Kulikov quadratic-net instance.",
            "No claim that the source is A2 or polynomially parametrized.",
            "No unrestricted JC2 conclusion.",
        ],
        "environment": {
            "python": platform.python_version(),
            "sympy": sp.__version__,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--json-out",
        type=Path,
        default=Path(__file__).with_name("sc3-trace-replay.json"),
    )
    args = parser.parse_args()
    receipt = _main()
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(receipt, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

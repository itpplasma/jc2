#!/usr/bin/env python3
"""Independent direct oracle for the collar-integral bracket identity."""

from __future__ import annotations

import argparse
import json
import sympy as sp

x, y, t, z = sp.symbols("x y t z")


def bracket(f, h):
    return sp.expand(sp.diff(f, x) * sp.diff(h, y) - sp.diff(f, y) * sp.diff(h, x))


def lowest_t_power(expr):
    values = []
    for term in sp.Add.make_args(sp.expand(expr)):
        values.append(int(term.as_powers_dict().get(t, 0)))
    return min(values) if values else 10**9


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-a", type=int, default=12)
    ap.add_argument("--mutate", choices=["none", "wrong_coefficient", "drop_cancellation"], default="none")
    args = ap.parse_args()
    rows = []
    for a in range(2, args.max_a + 1):
        for m in range(2, a + 1):
            c = sp.Integer(m + 1)
            tail = sum(sp.Integer(j + 2) * t**j for j in range(m + 1, a + 1))
            g = c * t**m + tail
            h = x ** (m + 1) * y - c * x
            if args.mutate == "drop_cancellation":
                h = x ** (m + 1) * y
            k = x**m * y
            coeff = -sp.Rational(m + 1, m - 1)
            if args.mutate == "wrong_coefficient":
                coeff += 1
            identity = sp.expand((bracket(y, h) + coeff * bracket(x * y, k)) / c)
            substitution = {x: 1 / t, y: g + t ** (a + 1) * z}
            vals = {
                "y": lowest_t_power(y.subs(substitution)),
                "h": lowest_t_power(h.subs(substitution)),
                "xy": lowest_t_power((x * y).subs(substitution)),
                "k": lowest_t_power(k.subs(substitution)),
            }
            rows.append({
                "a": a,
                "m": m,
                "integral_orders": vals,
                "identity": str(identity),
                "pass": identity == 1 and min(vals.values()) >= 0,
            })
    payload = {"mutation": args.mutate, "rows": rows, "all_pass": all(r["pass"] for r in rows)}
    print(json.dumps(payload, indent=2, sort_keys=True))
    if args.mutate == "none" and not payload["all_pass"]:
        raise SystemExit(1)
    if args.mutate != "none" and payload["all_pass"]:
        raise SystemExit("mutation was not detected")


if __name__ == "__main__":
    main()

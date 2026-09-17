#!/usr/bin/env python3
"""Complete RNS coefficient ideals; no elimination or genericity assumptions."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from math import gcd
from pathlib import Path


def compile_system(u, v, r, s):
    if min(u, v) < 1 or u == v or not 1 < r < s or gcd(r, s) != 1:
        raise ValueError("require u,v>0 unequal and 1<r<s coprime")
    # Constants are removed by independent legal target translations.
    def support(a, b, prefix):
        return {(i, j): f"{prefix}_{i}_{j}"
                for i in range(a + 1) for j in range(b + 1)
                if (i, j) not in {(0, 0), (a, b)}}
    U, V = support(r*u, r*v, "p"), support(s*u, s*v, "q")
    rows = defaultdict(lambda: defaultdict(int))

    def add(exponent, coefficient, variables):
        if coefficient:
            assert min(exponent) >= 0
            rows[exponent][tuple(sorted(variables))] += coefficient

    for (i, j), name in V.items():
        add((r*u+i-1, r*v+j-1), r*(u*j-v*i), (name,))
    for (i, j), name in U.items():
        add((s*u+i-1, s*v+j-1), -s*(u*j-v*i), ("beta", name))
    for (i, j), left in U.items():
        for (k, ell), right in V.items():
            add((i+k-1, j+ell-1), i*ell-j*k, (left, right))
    add((0, 0), -1, ("kappa",))
    equations = []
    for exponent, terms in sorted(rows.items()):
        terms = {names: c for names, c in terms.items() if c}
        if terms:
            equations.append({"exponent": list(exponent), "terms": [
                {"coefficient": c, "variables": list(names)}
                for names, c in sorted(terms.items())]})
    for unit in ("beta", "kappa"):
        equations.append({"unit": unit, "terms": [
            {"coefficient": 1, "variables": [unit, unit+"_inv"]},
            {"coefficient": -1, "variables": []}]})
    return {
        "schema": "jc2-rns-sparse-v1", "parameters": dict(u=u, v=v, r=r, s=s),
        "field": "Q; complex solutions by base extension",
        "normalizations": ["coefficient of H^r in P is 1", "P(0,0)=Q(0,0)=0 by target translations"],
        "U": [{"exponent": list(e), "variable": n} for e, n in U.items()],
        "V": [{"exponent": list(e), "variable": n} for e, n in V.items()],
        "variables": list(U.values()) + list(V.values()) + ["beta", "kappa", "beta_inv", "kappa_inv"],
        "equations": equations,
    }


def census(system):
    p = system["parameters"]
    u, v, r, s = (p[k] for k in ("u", "v", "r", "s"))
    degrees = Counter(max(len(t["variables"]) for t in e["terms"]) for e in system["equations"])
    native = [e for e in system["equations"] if "exponent" in e]
    linear = [e["exponent"] for e in native if max(len(t["variables"]) for t in e["terms"]) == 1]
    raw = json.dumps(system, sort_keys=True, separators=(",", ":")).encode()
    return {"parameters": p, "variables": len(system["variables"]),
            "jacobian_rows": len(native), "unit_rows": 2,
            "equation_degree_distribution": dict(sorted(degrees.items())),
            "linear_row_exponents": linear,
            "constant_translation_variables_removed": 2,
            "fixed_P": "all native rows linear in Q coefficients, beta and kappa; inverse-unit rows excluded from this linear relaxation",
            "resonant_nonzero_rows": [e["exponent"] for e in native if u*(e["exponent"][1]+1)==v*(e["exponent"][0]+1)],
            "kernel_primitive_exponent": [u//gcd(u,v), v//gcd(u,v)],
            "saturation_variables": ["beta_inv", "kappa_inv"],
            "expected_Krull_dimension": "unknown",
            "linear_elimination_status": "baseline only; no coefficient pivot or heavy elimination performed",
            "system_sha256": hashlib.sha256(raw).hexdigest()}


def polynomial_text(equation):
    return "+".join(f"({t['coefficient']})" + ("*"+"*".join(t["variables"]) if t["variables"] else "") for t in equation["terms"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parameters", type=int, nargs=4, metavar=("u", "v", "r", "s"))
    parser.add_argument("--format", choices=("census", "json", "singular"), default="census")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    system = compile_system(*args.parameters)
    if args.format == "singular":
        # An exact input declaration, deliberately not an automatic std call.
        result = "ring R=0,("+",".join(system["variables"])+"),dp;\nideal I=\n"
        result += ",\n".join(polynomial_text(e) for e in system["equations"])+";\n"
    else:
        result = json.dumps(census(system) if args.format == "census" else system, indent=2)+"\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result)
    else:
        print(result, end="")


if __name__ == "__main__":
    main()

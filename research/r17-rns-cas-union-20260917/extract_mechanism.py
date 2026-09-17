"""Mechanism extraction across all 1005 verified duals.

Question: do the verified polynomial duals share a fixed structural part,
independent of the two (resp. three) parameter monomials?  A universal
pattern would be a candidate all-support identity; its absence localizes
which rows are support-dependent.

For every case we record, keyed by row exponent (a,b):
  - weight polynomial in low-level form (dict coeff monomial -> coeff)
  - whether it is constant, and its value
Aggregate: which rows are constant across ALL cases of a tier, the set of
constant values encountered, and the support-dependent row count.
"""
import json
import sys
import tarfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mate_sweep
import five_term_campaign

from sympy import Poly, symbols, QQ, Rational

c, d, e = symbols("c d e")
BASE = Path(__file__).resolve().parent


def parse_dual(text, ring_vars, rows):
    block = text.split("DUAL_BEGIN\n", 1)[1].split("DUAL_END", 1)[0]
    weights = {}
    for line in block.strip().splitlines():
        number, polynomial = line.split(":", 1)
        weights[int(number)] = Poly(polynomial.replace("^", "**"),
                                    *ring_vars, domain=QQ).as_expr()
    assert set(weights) == set(range(len(rows)))
    return weights


def summarize(weights, rows):
    constants = {}
    variable = []
    for row_index, exponent in enumerate(rows):
        weight = weights[row_index]
        if weight == 0:
            continue
        as_poly = Poly(weight, c, d, e)
        if as_poly.total_degree() == 0:
            constants[exponent] = Rational(as_poly.coeff_monomial(1))
        else:
            variable.append(exponent)
    return constants, variable


def main():
    artifact = {"tiers": {}}
    for tier in ("a", "b", "c"):
        tier_dir = BASE / f"tier-{tier}"
        manifest = json.loads((tier_dir / "manifest.json").read_text())
        const_support = None
        values = Counter()
        var_rows_all = []
        n = 0
        if any(tier_dir.glob("case-*-p0")):
            def entries():
                for item in manifest["cases"]:
                    text = (tier_dir / f"case-{tier}{item['case']}-p0"
                            / "singular.out").read_text()
                    yield item["case"], text
        else:
            def entries():
                with tarfile.open(tier_dir / "cases.tar.gz") as archive:
                    for item in manifest["cases"]:
                        text = archive.extractfile(
                            f"./case-{tier}{item['case']}-p0/singular.out").read().decode()
                        yield item["case"], text
        for case, text in entries():
            _, _, rows, _ = mate_sweep.model(tier, case)
            weights = parse_dual(text, (c, d), rows)
            constants, variable = summarize(weights, rows)
            support = frozenset(constants)
            if const_support is None:
                const_support = support
            else:
                const_support &= support
            for exponent, value in constants.items():
                values[(exponent, str(value))] += 1
            var_rows_all.append(len(variable))
            n += 1
        artifact["tiers"][tier] = {
            "cases": n,
            "constant_in_every_case": sorted(const_support),
            "constant_values_seen": {f"{k[0]}={k[1]}": v for k, v in values.items()},
            "variable_rows_per_case": {"min": min(var_rows_all),
                                       "max": max(var_rows_all)},
        }
        print(tier, json.dumps(artifact["tiers"][tier], indent=1), flush=True)
    manifest = json.loads((BASE / "five-term" / "manifest.json").read_text())
    const_support = None
    values = Counter()
    var_rows_all = []
    with tarfile.open(BASE / "five-term" / "cases.tar.gz") as archive:
        for item in manifest["cases"]:
            index = item["case"]
            text = archive.extractfile(f"./case5-{index}/singular.out").read().decode()
            _, _, rows, _ = five_term_campaign.model(index)
            weights = parse_dual(text, (c, d, e), rows)
            constants, variable = summarize(weights, rows)
            support = frozenset(constants)
            if const_support is None:
                const_support = support
            else:
                const_support &= support
            for exponent, value in constants.items():
                values[(exponent, str(value))] += 1
            var_rows_all.append(len(variable))
    artifact["tiers"]["five"] = {
        "cases": len(manifest["cases"]),
        "constant_in_every_case": sorted(const_support),
        "constant_values_seen": {f"{k[0]}={k[1]}": v for k, v in values.items()},
        "variable_rows_per_case": {"min": min(var_rows_all),
                                   "max": max(var_rows_all)},
    }
    print("five", json.dumps(artifact["tiers"]["five"], indent=1), flush=True)
    (BASE / "mechanism-extraction.json").write_text(
        json.dumps(artifact, indent=2, default=str) + "\n")
    print("written mechanism-extraction.json")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact, finite controls and coarse signatures; no Keller realization oracle."""
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
checks = []


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    checks.append(label)


def partitions(total, minimum=1):
    if total == 0:
        yield ()
    for first in range(minimum, total + 1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def signatures(n):
    # Every row has at least one retained sheet; a missing 1-cycle is allowed.
    return [
        {"missing_cycles": p, "retained_fixed": n - sum(p)}
        for total in range(2, n)
        for p in partitions(total)
        if max(p) >= 2
    ]


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def closure(generators, n):
    identity = tuple(range(n))
    found, todo = {identity}, [identity]
    while todo:
        current = todo.pop()
        for generator in generators:
            product = compose(current, generator)
            if product not in found:
                found.add(product)
                todo.append(product)
    return frozenset(found)


def cycle_type(p):
    unused, lengths = set(range(len(p))), []
    while unused:
        start = min(unused)
        point, length = start, 0
        while point in unused:
            unused.remove(point)
            length += 1
            point = p[point]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def conjugate_subgroup(group, permutation):
    inverse = tuple(permutation.index(i) for i in range(len(permutation)))
    return frozenset(compose(compose(permutation, g), inverse) for g in group)


def subgroup_census(n):
    # Enumerate the full subgroup lattice, then quotient transitive groups by
    # conjugacy. Thus classification is checked without a GAP table import.
    symmetric = tuple(itertools.permutations(range(n)))
    trivial = frozenset([tuple(range(n))])
    groups, todo = {trivial}, [trivial]
    while todo:
        group = todo.pop()
        # One representative per right coset suffices for <group, element>.
        unprocessed = set(symmetric) - set(group)
        while unprocessed:
            element = min(unprocessed)
            unprocessed.difference_update(compose(g, element) for g in group)
            generated = closure(tuple(group) + (element,), n)
            if generated not in groups:
                groups.add(generated)
                todo.append(generated)
    transitive = {
        g for g in groups if len({p[0] for p in g}) == n
    }
    classes, unseen = [], set(transitive)
    while unseen:
        group = min(unseen, key=lambda g: (len(g), sorted(g)))
        conjugates = {conjugate_subgroup(group, p) for p in symmetric}
        unseen.difference_update(conjugates)
        fixed = [p for p in group if any(i == p[i] for i in range(n))]
        generated = closure(fixed, n)
        classes.append({
            "order": len(group),
            "conjugates": len(conjugates),
            "fixed_generated_order": len(generated),
            "survives_fixed_normal_generation": generated == group,
            "fixed_cycle_types": sorted({cycle_type(p) for p in fixed}),
        })
    return {"subgroups": len(groups), "transitive_subgroups": len(transitive),
            "transitive_classes": classes}


def main():
    x, y, r, s, t = sp.symbols("x y r s t")
    controls = []
    for m, k in [(2, 3), (3, 2), (5, 4)]:
        p, q = x + y**m, y + (x + y**m)**k
        g1, g2 = r - (s - r**k)**m, s - r**k
        jacobian = sp.expand(sp.det(sp.Matrix([[sp.diff(p, x), sp.diff(p, y)],
                                                [sp.diff(q, x), sp.diff(q, y)]])))
        check(f"shears m={m},k={k}: J=1", jacobian == 1)
        for label, expr in [
            ("left-x", g1.subs({r: p, s: q}, simultaneous=True) - x),
            ("left-y", g2.subs({r: p, s: q}, simultaneous=True) - y),
            ("right-r", p.subs({x: g1, y: g2}, simultaneous=True) - r),
            ("right-s", q.subs({x: g1, y: g2}, simultaneous=True) - s),
        ]:
            check(f"shears m={m},k={k}: {label}", sp.expand(expr) == 0)
        mutated_q = q + x
        mutated_jacobian = sp.expand(sp.diff(p, x)*sp.diff(mutated_q, y)
                                    - sp.diff(p, y)*sp.diff(mutated_q, x))
        check(f"mutation m={m},k={k}: non-Keller detected",
              mutated_jacobian == 1 - m*y**(m-1)
              and sp.Poly(mutated_jacobian, x, y).total_degree() > 0)
        controls.append({"m": m, "k": k, "mu": 1,
                         "polynomial_degree": m*k,
                         "mutated_J": str(mutated_jacobian)})
    for n in [4, 5]:
        # T^n-r is Eisenstein at r over C(s)[r]; generic degree is n.
        polynomial = sp.Poly(t**n-r, t)
        coefficients = polynomial.all_coeffs()
        check(f"power map n={n}: exact Eisenstein coefficient conditions",
              coefficients[0] == 1 and coefficients[-1] == -r
              and all(c == 0 for c in coefficients[1:-1]))
        check(f"power map n={n}: nonconstant Jacobian",
              sp.diff(x**n, x) == n*x**(n-1))
        check(f"power map n={n}: distinct nontrivial collision",
              sp.rem(t**n-1, sp.cyclotomic_poly(n, t), t) == 0)
    four, five = signatures(4), signatures(5)
    check("mu4 has three coarse marked meridian signatures", len(four) == 3)
    check("mu5 has seven coarse marked meridian signatures", len(five) == 7)
    check("missing unramified sheets retained in census",
          {"missing_cycles": (1, 2), "retained_fixed": 2} in five)
    check("no retained sheet mutation is rejected",
          all(row["retained_fixed"] >= 1 for row in five))
    check("all-unramified mutation cannot be the ramified witness",
          all(max(row["missing_cycles"]) >= 2 for row in five))
    five_types = sorted({tuple(sorted(row["missing_cycles"]
                                     + (1,)*row["retained_fixed"], reverse=True))
                         for row in five})
    check("mu5 has four nonidentity fixed-sheet cycle types", len(five_types) == 4)
    groups = {str(n): subgroup_census(n) for n in [4, 5]}
    check("S4 subgroup lattice independently exhausted", groups["4"]["subgroups"] == 30)
    check("S5 subgroup lattice independently exhausted", groups["5"]["subgroups"] == 156)
    for n in [4, 5]:
        check(f"S{n}: five transitive conjugacy classes",
              len(groups[str(n)]["transitive_classes"]) == 5)
    check("S5: exactly four classes pass fixed normal generation",
          sum(g["survives_fixed_normal_generation"]
              for g in groups["5"]["transitive_classes"]) == 4)
    # Mutation: the two double transpositions generate a regular V4;
    # nonidentity elements move every sheet, so the fixed subgroup is trivial.
    regular_v4 = closure([(1, 0, 3, 2), (2, 3, 0, 1)], 4)
    check("regular V4 mutation has no nonidentity fixed-sheet element",
          len(regular_v4) == 4
          and len([p for p in regular_v4 if any(i == p[i] for i in range(4))]) == 1)
    data = {"status": "VERIFIED finite combinatorics and exact controls only",
            "checks": checks, "control_maps": controls,
            "marked_meridian_signatures": {"4": four, "5": five},
            "mu5_nonidentity_cycle_types": five_types, "groups": groups,
            "nonclaims": ["No boundary realization", "No new Keller exclusion",
                          "No finite bound on pole data or target singularities"]}
    (HERE / "checks.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps({"passed": len(checks), "mu4_signatures": len(four),
                      "mu5_signatures": len(five), "mu5_cycle_types": five_types,
                      "mu5_transitive_group_orders":
                          [g["order"] for g in groups["5"]["transitive_classes"]],
                      "mu5_fixed_generated_orders":
                          [g["fixed_generated_order"]
                           for g in groups["5"]["transitive_classes"]]}, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact coarse mu=6 projection and controls, not a Keller exclusion."""
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp
import sympy.combinatorics.galois as catalogue

HERE = Path(__file__).resolve().parent
CHECKS = []


def check(label, value):
    if not value:
        raise AssertionError(label)
    CHECKS.append(label)


def partitions(n, lo=1):
    if n == 0:
        yield ()
    for first in range(lo, n + 1):
        for tail in partitions(n - first, first):
            yield (first,) + tail


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def closure(gens, n=6):
    identity = tuple(range(n))
    seen, todo = {identity}, [identity]
    while todo:
        a = todo.pop()
        for b in gens:
            ab = compose(a, b)
            if ab not in seen:
                seen.add(ab)
                todo.append(ab)
    return seen


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = p[j]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def main():
    rows = []
    for total in range(2, 6):
        for parts in partitions(total):
            if max(parts) >= 2:
                rows.append({"missing": parts, "retained": 6 - total,
                             "cycle_type": tuple(sorted(parts + (1,)*(6-total), reverse=True))})
    # Independent oracle: assign every one of the 720 permutations' fixed
    # points to retained/missing sets, retaining at least one fixed point.
    oracle = set()
    for p in itertools.permutations(range(6)):
        ct = cycle_type(p)
        moving = tuple(sorted(c for c in ct if c > 1))
        fixed = ct.count(1)
        if moving:
            for retained in range(1, fixed + 1):
                oracle.add((tuple(sorted((1,)*(fixed-retained) + moving)), retained))
    check("partition list equals exhaustive marked-permutation oracle",
          {(r["missing"], r["retained"]) for r in rows} == oracle)
    check("thirteen nontrivial marked signatures", len(rows) == 13)
    check("six nontrivial unmarked cycle types", len({r["cycle_type"] for r in rows}) == 6)
    check("missing unramified sheets allowed", ((1, 1, 1, 2), 1) in oracle)
    check("mutation: six-cycle has no retained fixed point", ((6,), 0) not in oracle)
    check("mutation: identity is not ramification witness", ((1, 1), 4) not in oracle)

    group_rows = []
    for item in catalogue.S6TransitiveSubgroups:
        group = item.get_perm_group()
        generators = [tuple(p(i) for i in range(6)) for p in group.generators]
        elements = closure(generators)
        sympy_elements = {tuple(p(i) for i in range(6)) for p in group.generate_schreier_sims()}
        check(item.value + ": independent closure agrees with SymPy", elements == sympy_elements)
        check(item.value + ": transitive", len({p[0] for p in elements}) == 6)
        fixed = [p for p in elements if any(p[i] == i for i in range(6))]
        fixed_group = closure(fixed)
        group_rows.append({"name": item.value, "order": len(elements),
                           "generators_zero_based": generators,
                           "fixed_generated_order": len(fixed_group),
                           "passes_fixed_generation": fixed_group == elements,
                           "fixed_cycle_types": sorted({cycle_type(p) for p in fixed})})
    check("imported catalogue has sixteen entries", len(group_rows) == 16)
    check("regular C6 negative control fails", not group_rows[0]["passes_fixed_generation"])
    adjacent = [tuple((i+1 if j == i else i if j == i+1 else j) for j in range(6)) for i in range(5)]
    check("positive control: fixed-sheet transpositions generate S6", len(closure(adjacent)) == 720)

    x, y, r, s, t = sp.symbols("x y r s t")
    maps = []
    for m, k in [(2, 3), (3, 2), (5, 4)]:
        p, q = x+y**m, y+(x+y**m)**k
        g, h = r-(s-r**k)**m, s-r**k
        jac = lambda a, b: sp.expand(sp.diff(a, x)*sp.diff(b, y)-sp.diff(a, y)*sp.diff(b, x))
        check(f"positive shear {m},{k}: same-source J=1", jac(p, q) == 1)
        for name, expr in [
            ("g(P,Q)", g.subs({r:p, s:q}, simultaneous=True)-x),
            ("h(P,Q)", h.subs({r:p, s:q}, simultaneous=True)-y),
            ("P(g,h)", p.subs({x:g, y:h}, simultaneous=True)-r),
            ("Q(g,h)", q.subs({x:g, y:h}, simultaneous=True)-s),
        ]:
            check(f"positive shear {m},{k}: {name}", sp.expand(expr) == 0)
        check(f"mutated shear {m},{k}: nonconstant Jacobian detected", jac(p,q+x) == 1-m*y**(m-1))
        maps.append({"m":m, "k":k, "mu":1, "max_polynomial_degree":m*k,
                     "mutated_J":str(jac(p,q+x))})
    check("negative six-sheet power map: J=6*x^5", sp.diff(x**6,x) == 6*x**5)
    coeffs = sp.Poly(t**6-r,t).all_coeffs()
    check("negative six-sheet power map: Eisenstein coefficient conditions",
          coeffs[0] == 1 and coeffs[-1] == -r and all(c == 0 for c in coeffs[1:-1]))
    data = {"status":"VERIFIED exact finite projection and controls only",
            "checks":CHECKS, "marked_signatures":rows,
            "generic_local_degree_multisets_containing_a_ramified_one":
                [r["missing"] for r in rows],
            "dictionary_warning":"Orevkov local degrees are not identified with e*f here.",
            "groups":group_rows, "catalogue":str(Path(catalogue.__file__).resolve()),
            "catalogue_sha256":hashlib.sha256(Path(catalogue.__file__).read_bytes()).hexdigest(),
            "catalogue_scope":"Completeness is imported from SymPy's S6 catalogue; not independently classified here.",
            "automorphism_controls":maps}
    (HERE / "checks.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps({"checks_passed":len(CHECKS), "marked_signatures":len(rows),
                      "groups":[(g["name"],g["order"],g["fixed_generated_order"]) for g in group_rows]},indent=2))


if __name__ == "__main__":
    main()

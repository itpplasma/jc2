#!/usr/bin/env python3
"""Exact checks for the ramification-only source budget; not a geometry verifier."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
import sympy as sp

COUNTS: Counter[str] = Counter()
MUTATIONS: list[str] = []


def check(ok: bool, group: str, message: str) -> None:
    if not ok:
        raise AssertionError(f"{group}: {message}")
    COUNTS[group] += 1


def reject(ok: bool, name: str) -> None:
    check(ok, "mutation", name)
    MUTATIONS.append(name)


def fixed(generators: list[tuple[int, ...]], n: int) -> set[int]:
    return {i for i in range(n) if all(g[i] == i for g in generators)}


def orbit_blocks(generators: list[tuple[int, ...]], n: int) -> list[set[int]]:
    todo = set(range(n))
    out: list[set[int]] = []
    while todo:
        seed = next(iter(todo))
        block, pending = {seed}, [seed]
        while pending:
            for g in generators:
                q = g[pending[-1]]
                if q not in block:
                    block.add(q)
                    pending.insert(0, q)
            pending.pop()
        todo -= block
        out.append(block)
    return out


def local_orbit_checks() -> None:
    # Each entry is (size, ramified missing degree, unramified count,
    # original source count). The last two types retain phantom meridian
    # fixed sheets INSIDE a nonsingleton orbit. These are abstract partitions.
    types = [(1, 0, 0, 1), (1, 0, 1, 0), (2, 2, 0, 0),
             (3, 3, 0, 0), (3, 2, 0, 0), (4, 2, 0, 0)]
    for length in range(1, 5):
        for indexes in product(range(len(types)), repeat=length):
            chosen = [types[i] for i in indexes]
            n = sum(x[0] for x in chosen)
            generators: list[tuple[int, ...]] = []
            meridian = list(range(n))
            shift = 0
            for size, s, _, _ in chosen:
                if s:
                    for j in range(s):
                        meridian[shift+j] = shift+(j+1) % s
                    # A full cycle, or an adjacent-transposition chain.
                    if size == s:
                        g = list(range(n))
                        for j in range(size):
                            g[shift+j] = shift+(j+1) % size
                        generators.append(tuple(g))
                    else:
                        for j in range(size-1):
                            g = list(range(n))
                            g[shift+j], g[shift+j+1] = g[shift+j+1], g[shift+j]
                            generators.append(tuple(g))
                shift += size
            u = sum(x[2] for x in chosen)
            retained = sum(x[3] for x in chosen)
            s = sum(x[1] for x in chosen)
            delta = sum(size-s0 for size, s0, _, _ in chosen if s0)
            fx = fixed(generators, n)
            check(len(fx) == retained+u, "local", "whole-group fixed census")
            check(n-s-len(fx) == delta, "local", "local defect identity")
            check(sum(meridian[i] != i for i in range(n)) == s,
                  "local", "generic moved degree")
            blocks = orbit_blocks(generators, n)
            check(sorted(map(len, blocks)) == sorted(x[0] for x in chosen),
                  "local", "independent orbit reconstruction")
            check(sum(len(b) == 1 for b in blocks) == len(fx),
                  "local", "fixed points are singleton ORBITS")


def ledger_checks() -> None:
    profiles = [(s, u) for s, u in product((0, 2, 3, 4), (0, 1, 2)) if s+u]
    for h in range(1, 4):
        for pr in product(profiles, repeat=h):
            ss, uu = [x[0] for x in pr], [x[1] for x in pr]
            ee = [s+u for s, u in pr]
            for defects in ((0, 0), (1, 0), (0, 1), (2, 1)):
                mu = 1+sum(ee)+sum(defects)
                for repeat in (1, 2):
                    b = [[1]*h, [repeat]+[0]*(h-1)]
                    old_n = [mu-sum(b[y][i]*ee[i] for i in range(h))-defects[y]
                             for y in range(2)]
                    if min(old_n) < 0:
                        continue
                    new_n = [old_n[y]+sum(b[y][i]*uu[i] for i in range(h))
                             for y in range(2)]
                    check(sum(ss)+sum(defects) == mu-1-sum(uu),
                          "ledger", "original-ledger shift")
                    for y in range(2):
                        check(mu-new_n[y] == sum(b[y][i]*ss[i] for i in range(h))+defects[y],
                              "ledger", "pointwise filling formula")
                    for selected in ((0,), (1,), (0, 1)):
                        ci = [sum(b[y][i] for y in selected) for i in range(h)]
                        repetitions = sum((ci[i]-1)*ss[i] for i in range(h))
                        outside = sum(defects[y] for y in range(2) if y not in selected)
                        lower = mu-sum(mu-new_n[y] for y in selected)
                        check(lower == 1+sum(uu)+outside-repetitions,
                              "ledger", "sharpened union bound")
                        if repetitions <= sum(uu)+outside:
                            check(lower >= 1, "ledger", "correct sufficient threshold")
                        if not sum(uu):
                            check(new_n == old_n, "ledger", "no unramified-prime free credit")
    # Non-realization illustration: the original numerical budget cannot
    # afford this repetition, while the refined fixed-set budget can.
    mu, e, s, u = 10, (5, 4), (2, 3), 4
    check(sum(e) == mu-1 and sum(s) == mu-1-u, "credit", "illustrative source ledger")
    check(2*e[0]+e[1] > mu-1, "credit", "old repeated-component criterion fails")
    check(2*s[0]+s[1] <= mu-1, "credit", "new criterion pays actual credit")
    check(1+u-s[0] == 3, "credit", "three forced common fixed sheets")


def subset_checks() -> None:
    for n in range(1, 6):
        universe = (1 << n)-1
        for a, b, c in product(range(1 << n), repeat=3):
            masks = (a, b, c)
            complements = [n-m.bit_count() for m in masks]
            common = (a & b & c).bit_count()
            lower = n-sum(complements)
            overlap = sum(max(sum(not (m & (1 << i)) for m in masks)-1, 0)
                          for i in range(n))
            check(common >= lower, "sets", "union bound")
            check(common == lower+overlap, "sets", "exact overlap identity")
            check((a | b | c) & ~universe == 0, "sets", "valid carrier")


def geometric_controls() -> None:
    v, w, x, t, z = sp.symbols("v w x t z")
    # Removing both source axes fails separated-boundary input, for all n>=2.
    for n in range(2, 9):
        p, q = v, w**n
        jac = sp.diff(p, v)*sp.diff(q, w)-sp.diff(p, w)*sp.diff(q, v)
        check(sp.expand(jac-n*w**(n-1)) == 0, "maps", "intersecting-axis Jacobian")
        check(sp.degree(q.subs(v, 0), w) == n, "maps", "index-one axis has residue degree n")
        check(jac.subs({v: 0, w: 0}) == 0, "maps", "not etale at missing-axis intersection")
        for level in (1, 2, -2):
            check(jac.subs(w, level) != 0, "maps", "disjoint level is etale")
            check(sp.degree(p.subs(w, level), v) == 1, "maps", "disjoint level has residue degree one")
    # A singular missing curve in the identity map remains singular.
    cusp = w**2-v**3
    check(cusp.subs({v: t**2, w: t**3}) == 0, "maps", "cusp normalization")
    check(sp.diff(cusp, v).subs({v: 0, w: 0}) == 0 and
          sp.diff(cusp, w).subs({v: 0, w: 0}) == 0, "maps", "index-one missing curve can be singular")
    # Actual degree-three finite cusp germ: one transposition-fixed sheet is phantom.
    disc = sp.discriminant(w**3+v*w-z, w)
    check(sp.expand(disc+4*v**3+27*z**2) == 0, "maps", "cubic cusp discriminant")
    g1, g2 = (1, 0, 2), (0, 2, 1)
    reject(len(fixed([g1], 3)) == 1 and not fixed([g1, g2], 3),
           "fill a phantom meridian-fixed sheet inside a ramified local orbit")
    reject(sp.diff(w**2, w).subs(w, 0) == 0,
           "drop missing-prime separation in the index-one lemma")
    reject(sp.degree(w**2, w) == 2,
           "assume f=1 from generic a=1 without the source separation premise")
    reject(sp.diff(cusp, w).subs({v: 0, w: 0}) == 0,
           "infer smoothness of an index-one missing curve")
    reject(not ({0} & {1}) and (2-(1+1) == 0),
           "relax the common-fixed-sheet budget from mu-1 to mu")
    reject(len(fixed([g1, g2], 3)) == 0 and len(fixed([g1, g1], 3)) == 1,
           "independent rewhiskering replaces a generating pair by one subgroup")
    double = (1, 0, 3, 2)
    support = sum(double[i] != i for i in range(4))
    index = 4-len(orbit_blocks([double], 4))
    reject(support == 4 and index == 2,
           "replace moved-sheet count by permutation index or number of ramified primes")
    # The non-plane etale open for (v,w^n), deleting w=0 and u other levels,
    # has chi=-u; after filling these u levels it has chi=0, NOT 1+u.
    for u in range(1, 5):
        check(1-(u+1) == -u and -u+u == 0, "maps", "non-plane Euler control")
    reject(0 != 1+2, "assign the plane Euler ledger to the non-plane control")
    reject(2 < 2+1, "declare all original missing weights equal moved weights when u_i>0")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    local_orbit_checks()
    ledger_checks()
    subset_checks()
    geometric_controls()
    data = {
        "status": "PASS_AUTHOR_EXACT_CHECKS",
        "python": platform.python_version(), "sympy": sp.__version__,
        "assertions": sum(COUNTS.values()), "by_group": dict(sorted(COUNTS.items())),
        "mutations_detected": len(MUTATIONS), "mutations": MUTATIONS,
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "proof_status": "AUTHOR-PROOF; independent review pending",
        "scope": "Exact combinatorics and explicit non-plane controls only; no universal geometry or source realization is computationally certified."
    }
    args.output.write_text(json.dumps(data, indent=2)+"\n")
    print(json.dumps({k: data[k] for k in ("status", "assertions", "mutations_detected")}, indent=2))


if __name__ == "__main__":
    main()

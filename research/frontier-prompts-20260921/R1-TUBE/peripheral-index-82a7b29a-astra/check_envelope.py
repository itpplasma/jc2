#!/usr/bin/env python3
"""Exact consistency checks for proof.md and controls.md.

No numerical roots, web access, or external packages. The general theorems
are paper proofs, not inferred from the finite ranges tested here.

Run: python check_envelope.py --output checks.json
Mutation runs are subprocesses of this same source with changed producers.
"""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
from math import factorial, gcd
from pathlib import Path
import platform
import subprocess
import sys
from typing import Iterable

Perm = tuple[int, ...]                  # internal labels 0,...,n-1
Lift = tuple[Perm, int]
MUTATIONS = (
    "drop-peripheral-generators",
    "replace-local-by-global",
    "wrong-node-handle",
    "wrong-local-meridian",
    "wrong-infinity-meridian",
    "wrong-euler-cusp-count",
    "wrong-index-sign",
)
CHECKS = 0


def require(condition: bool, message: str) -> None:
    """Do not use Python assert: checks must also work under python -O."""
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(message)


def ident(n: int) -> Perm:
    return tuple(range(n))


def compose(p: Perm, q: Perm) -> Perm:
    return tuple(p[q_i] for q_i in q)


def inverse(p: Perm) -> Perm:
    q = [0] * len(p)
    for i, x in enumerate(p):
        q[x] = i
    return tuple(q)


def cycle(n: int, labels: Iterable[int]) -> Perm:
    """Input labels are one-based, matching the paper."""
    labels = tuple(x - 1 for x in labels)
    if len(set(labels)) != len(labels) or any(x < 0 or x >= n for x in labels):
        raise ValueError("cycle labels must be distinct and in 1,...,n")
    p = list(range(n))
    if labels:
        for a, b in zip(labels, labels[1:] + labels[:1]):
            p[a] = b
    return tuple(p)


def parity(p: Perm) -> int:
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2


def valid_lift(x: Lift) -> bool:
    return parity(x[0]) == x[1] % 2


def mul(x: Lift, y: Lift) -> Lift:
    return compose(x[0], y[0]), x[1] + y[1]


def inv(x: Lift) -> Lift:
    return inverse(x[0]), -x[1]


def power(x: Lift, k: int) -> Lift:
    if k < 0:
        return power(inv(x), -k)
    result = ident(len(x[0])), 0
    while k:
        if k & 1:
            result = mul(result, x)
        x = mul(x, x)
        k //= 2
    return result


def conjugate(g: Lift, x: Lift) -> Lift:
    return mul(mul(g, x), inv(g))


def subgroup(n: int, generators: Iterable[Perm]) -> set[Perm]:
    gens = tuple(set(generators))
    todo: deque[Perm] = deque([ident(n)])
    seen = {ident(n)}
    while todo:
        p = todo.popleft()
        for g in gens:
            q = compose(p, g)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def image(p: Perm, points: set[int]) -> set[int]:
    return {p[x] for x in points}


def fixed(generators: Iterable[Perm], n: int) -> set[int]:
    gens = tuple(generators)
    return {i for i in range(n) if all(g[i] == i for g in gens)}


def case(n: int, mutation: str | None = None) -> dict[str, object]:
    require(n >= 5, "n>=5")
    omega = set(range(n))
    R = set(range(2, n))
    d, h = n - 2, n - 1
    m: Lift = cycle(n, [1, 2]), 1
    ell = [(cycle(n, [j, j + 1]), 1) for j in range(3, n)]
    all_gens = [cycle(n, [j, j + 1]) for j in range(1, n)]
    h_gens = all_gens[:-1]
    gamma_gens = [m[0]] + [x[0] for x in ell]
    if mutation == "drop-peripheral-generators":
        gamma_gens = [m[0]]

    G = subgroup(n, all_gens)
    H = subgroup(n, h_gens)
    Gamma = subgroup(n, gamma_gens)
    explicit_G = set(permutations(range(n)))
    explicit_H = {p for p in explicit_G if p[n - 1] == n - 1}
    explicit_Gamma = {p for p in explicit_G if image(p, {0, 1}) == {0, 1}}
    require(G == explicit_G, "adjacent lifts project to all S_n")
    if mutation == "replace-local-by-global":
        H = G
    require(H == explicit_H, "local group must be the literal point stabilizer")
    require(Gamma == explicit_Gamma, "tube subgroup is exactly S_2 x S_(n-2)")
    require(len(G) == factorial(n), "global order")
    require(len(H) == factorial(n - 1), "proper local order")
    require(subgroup(n, gamma_gens + h_gens) == G, "envelope equals global image")
    require(power(m, 2) == (ident(n), 2), "whole integer kernel is supplied")
    require(valid_lift(m) and all(valid_lift(x) for x in ell), "lift parities")
    require(fixed(h_gens, n) == {n - 1}, "unique local fixed sheet")
    require(len(R & fixed(h_gens, n)) == 1, "retained local count")
    require({p[n - 1] for p in Gamma} == R, "one retained tube orbit")

    for gamma in Gamma:
        require(image(gamma, R) == R, "peripheral preservation of R")
        require(compose(gamma, m[0]) == compose(m[0], gamma), "centralizes meridian")
        gi = inverse(gamma)
        conjugated_gens = [compose(compose(gamma, x), gi) for x in h_gens]
        require(fixed(conjugated_gens, n) == {gamma[n - 1]}, "conjugated fixed sheet")
        require(gamma[n - 1] in R, "conjugated fixed sheet stays retained")

    G_alt = subgroup(n, [cycle(n, [j, j + 1, j + 2]) for j in range(1, n - 1)])
    H_alt = subgroup(n, [cycle(n, [j, j + 1, j + 2]) for j in range(1, n - 2)])
    require(G_alt == {p for p in G if parity(p) == 0}, "global commutator projection")
    require(H_alt == {p for p in H if parity(p) == 0}, "stabilizer commutator projection")
    x = m
    y: Lift = cycle(n, [2, 3]), 1
    comm = mul(mul(mul(x, y), inv(x)), inv(y))
    require(comm[1] == 0 and comm[0] != ident(n), "nontrivial zero-integer commutator")
    require(power(comm, 3) == (ident(n), 0), "commutator is a three-cycle")

    for j in range(1, n - 1):
        target = (j - 1, j)
        remaining = [a for a in range(n - 1) if a not in target]
        pp = tuple(target) + tuple(remaining) + (n - 1,)
        z = parity(pp)
        g: Lift = pp, z
        require(g[0] in H and valid_lift(g), "retained-meridian conjugator in H")
        require(conjugate(g, m) == (cycle(n, [j, j + 1]), 1), "normal generation in H")

    r, s, N = h, h * h - 1, h * (h - 1) // 2
    a, b = h - 1, h * h
    delta_bad = (a - 1) * (b - 1) // 2
    require(gcd(r, s) == gcd(a, b) == 1, "both torus pairs coprime")
    require(2 * (N + delta_bad) == (r - 1) * (s - 1), "numeric genus budget")
    require(delta_bad >= s - 1 - (s - 1) // r, "canonical numerical floor only")
    D = r * s - 2 * N
    if mutation == "wrong-index-sign":
        D = r * s + 2 * N
    require(D == r + s - 1 + 2 * delta_bad, "Cartier square identity")
    require(Fraction(r * s, D) == Fraction(n, n - 1), "strict index-one bound")
    require(4 * N < r * s, "strict envelope equality range")

    for node_no in range(N):
        j = 3 + node_no % (n - 3)
        gp = compose(cycle(n, [1, j]), cycle(n, [2, j + 1]))
        g: Lift = gp, 0
        if mutation == "wrong-node-handle":
            g = cycle(n, [1, j]), 1
        lj: Lift = cycle(n, [j, j + 1]), 1
        require(valid_lift(g), "node handle in parity extension")
        require(conjugate(g, m) == lj, "node branch meridians in same handle frame")
        require(conjugate(g, lj) == m, "reverse node comparison")
        require(mul(m, lj) == mul(lj, m), "ordinary node commutation")
        R2 = image(g[0], R)
        require((omega - R).isdisjoint(omega - R2), "disjoint missing branch sets")
        require(R | R2 == omega, "node retained union")
        require(R & R2 == fixed([m[0], lj[0]], n), "node actual-form singleton count")
        require(len(R & R2) == 2 * d - n == n - 4, "node count 2d-mu")

    n_cusp = 2 if mutation == "wrong-euler-cusp-count" else 1
    source_euler = n * N + d * (1 - 2 * N - 1) + N * (2 * d - n) + n_cusp
    require(source_euler == 1, "full source-form Euler identity")

    beta = cycle(n, range(1, h + 1))
    alpha = compose(m[0], beta)
    A: Lift = alpha, b
    B: Lift = beta, a
    require(valid_lift(A) and valid_lift(B), "local knot lift parities")
    require(power(A, a) == power(B, b) == (ident(n), a * b), "local torus relation")
    local_exponent = -h if mutation == "wrong-local-meridian" else -(h + 1)
    M_c = mul(A, power(B, local_exponent))
    require(M_c == m, "local positive meridian")
    Lambda_c = mul(power(A, a), power(M_c, -a * b))
    require(Lambda_c == (ident(n), 0), "local preferred longitude")
    require(subgroup(n, [alpha, beta]) == H, "local knot map onto H")

    v = cycle(n, range(1, n + 1))
    u = compose(inverse(v), m[0])
    U: Lift = u, s
    V: Lift = v, r
    require(valid_lift(U) and valid_lift(V), "infinity knot lift parities")
    require(power(U, r) == power(V, s) == (ident(n), r * s), "infinity torus relation")
    initial = U if mutation == "wrong-infinity-meridian" else inv(U)
    M_inf = mul(initial, power(V, h))
    require(M_inf == m, "infinity positive meridian")
    require(mul(power(U, r), power(M_inf, -r * s)) == (ident(n), 0), "infinity longitude")
    require(subgroup(n, [u, v]) == G, "infinity knot map onto G")
    return {
        "n_action_degree": n, "r_coordinate_degree": r, "s_coordinate_degree": s,
        "nodes": N, "unibranch_points": 1, "delta_bad": delta_bad,
        "retained_degree": d, "retained_orbits": 1, "local_source_count": 1,
        "each_node_source_count": n - 4, "source_form_euler": source_euler,
        "global_image_order": len(G), "local_image_order": len(H),
        "peripheral_image_order": len(Gamma), "envelope_equals_global": True,
        "all_peripheral_choices_tested": len(Gamma),
        "one_local_group_generates": False,
        "index_bound": f"{n}/{n - 1}",
        "local_knot_type": [a, b], "infinity_knot_type": [r, s],
        "warning": "Abstract marked-group data, NOT a polynomial curve or Keller source",
    }


def infinity_arithmetic() -> dict[str, int]:
    euclid_cases = 0
    for r in range(2, 41):
        for s in range(r + 1, 81):
            if gcd(r, s) != 1:
                continue
            a, b = s - r, s
            total, squares = 0, 0
            while True:
                m = min(a, b)
                total += m
                squares += m * m
                if a == b:
                    require(a == 1, "coprime terminal blowup")
                    break
                if a < b:
                    b -= a
                else:
                    a -= b
            require(squares == s * (s - r), "infinity squared multiplicity sum")
            require(total == 2 * s - r - 1, "infinity multiplicity sum")
            euclid_cases += 1
    low_r_cases = 0
    for r in range(2, 6):
        for s in range(r + 1, 1001):
            if gcd(r, s) != 1:
                continue
            D0 = r + 3 * s - 3 - 2 * ((s - 1) // r)
            require(2 * D0 > r * s, "uniform low-r inequality")
            low_r_cases += 1
    require((6 * 101) // (6 + 3 * 101 - 3 - 2 * (100 // 6)) == 2,
            "estimate does not force all-r index one")
    require(Fraction(4 * 7, 4 * 7 - 2 * 7) == 2, "strictness of 4N<rs")
    return {"euclidean_resolution_cases": euclid_cases, "low_r_arithmetic_cases": low_r_cases}


def mutation_runs(script: Path) -> list[dict[str, object]]:
    receipts = []
    for name in MUTATIONS:
        command = [sys.executable, str(script), "--mutate", name, "--no-mutations"]
        run = subprocess.run(command, capture_output=True, text=True, timeout=30, check=False)
        require(run.returncode != 0, f"mutation survived: {name}")
        require("AssertionError:" in run.stderr, f"mutation did not reach a mathematical check: {name}")
        receipts.append({
            "name": name,
            "command": f"python check_envelope.py --mutate {name} --no-mutations",
            "returncode": run.returncode,
            "failure": run.stderr.strip().splitlines()[-1],
        })
    return receipts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--mutate", choices=MUTATIONS)
    parser.add_argument("--no-mutations", action="store_true")
    args = parser.parse_args()
    script = Path(__file__).resolve()
    cases = [case(n, args.mutate) for n in ((5,) if args.mutate else (5, 6, 7, 8))]
    arithmetic = infinity_arithmetic()
    mutations = [] if args.no_mutations else mutation_runs(script)
    receipt = {
        "status": "PASS", "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "external_packages": [],
        "checker_sha256": sha256(script.read_bytes()).hexdigest(),
        "checks_in_main_process": CHECKS,
        "cases": cases, "arithmetic": arithmetic, "detected_mutations": mutations,
        "scope": "Exact finite consistency checks; universal claims use paper proofs; no topology is certified by this program",
    }
    text = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()

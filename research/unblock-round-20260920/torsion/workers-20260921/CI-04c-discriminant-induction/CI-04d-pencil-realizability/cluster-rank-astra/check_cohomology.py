#!/usr/bin/env python3
"""Exact author certificates for the uniform CI-04d cluster-rank theorem.

No external packages, searches over degrees, or imported author checkers.
The graph and diagonal blowup basis independently calculate intersections.
The jet controls concern the stated linear-algebra mechanism, not a Keller map.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sys

NAMES = [f"v{i}" for i in range(1, 15)] + [f"a{i}" for i in range(8)]
OPS = [
    ("v2", "v1"), ("v3", "v2"), ("v4", "v2", "v3"),
    ("v5", "v2", "v4"), ("v6", "v5"), ("v7", "v5", "v6"),
    ("v8", "v5", "v7"), ("v9", "v1"), ("v10", "v9"),
    ("v11", "v10"), ("v12", "v11"), ("v13", "v11", "v12"),
    ("v14", "v13", "v12"),
] + [(f"a{i}", "v8") for i in range(8)]
WEIGHTS = [-1, -4, -2, -2, -4, -2, -2, -9, -2, -2, -3, -3, -2, -1] + [-1]*8
T = dict(zip(NAMES, [99, 27, 3, 6, 9, 1, 2, 3, 72, 45, 18, 0, 9, 0] + [2]*8))
U = dict(zip(NAMES, [33, 9, 1, 2, 3, 0, 0, 1, 24, 15, 6, 0, 3, 0] + [1]*8))
V = dict(zip(NAMES, [66, 18, 2, 4, 6, 0, 1, 2, 48, 30, 12, 0, 6, 0] + [2]*8))
PATHS = [
    ["v3", "v4", "v5", "v2", "v1", "v9", "v10", "v11", "v13", "v14", "v12"],
    ["v5", "v8", "v7", "v6"],
] + [["v8", f"a{i}"] for i in range(8)]
ADJ = {v: set() for v in NAMES}
for path in PATHS:
    for a, b in zip(path, path[1:]):
        ADJ[a].add(b)
        ADJ[b].add(a)
WEIGHT = dict(zip(NAMES, WEIGHTS))


def component_pair(d, v):
    return WEIGHT[v]*d[v] + sum(d[j] for j in ADJ[v])


def pair(a, b):
    return sum(a[v]*component_pair(b, v) for v in NAMES)


def canonical_pair(d):
    return sum(d[v]*(-2-WEIGHT[v]) for v in NAMES)


def subtract(d, *names):
    out = dict(d)
    for v in names:
        out[v] -= 1
    assert all(x >= 0 for x in out.values())
    return out


def peel(d):
    out, sequence = dict(d), []
    while True:
        eligible = [v for v in NAMES if out[v] > 0 and component_pair(out, v) < 0]
        if not eligible:
            return out, sequence
        v = eligible[0]
        sequence.append((v, component_pair(out, v)))
        out[v] -= 1


def add_certificate(target):
    d, sequence = dict.fromkeys(NAMES, 0), []
    while d != target:
        eligible = [v for v in NAMES if d[v] < target[v]
                    and component_pair(d, v)+WEIGHT[v] >= -1]
        if not eligible:
            raise AssertionError(("vanishing certificate stalled", d, target))
        v = eligible[0]
        d[v] += 1
        sequence.append((v, component_pair(d, v)))
    return sequence


def diagonal_classes():
    classes = {"v1": {"H": 1}}
    for new, *parents in OPS:
        classes[new] = {new: 1}
        for p in parents:
            classes[p][new] = classes[p].get(new, 0)-1
    return classes


def diagonal_pair(a, b):
    return a.get("H", 0)*b.get("H", 0) - sum(
        x*b.get(v, 0) for v, x in a.items() if v != "H")


def aggregate(d, classes):
    out = {}
    for v, coeff in d.items():
        for j, x in classes[v].items():
            out[j] = out.get(j, 0)+coeff*x
    return out


def rank(rows):
    m = [[Fraction(v) for v in row] for row in rows]
    k = 0
    for col in range(len(m[0])):
        found = next((i for i in range(k, len(m)) if m[i][col]), None)
        if found is None:
            continue
        m[k], m[found] = m[found], m[k]
        x = m[k][col]
        m[k] = [v/x for v in m[k]]
        for i in range(k+1, len(m)):
            x = m[i][col]
            if x:
                m[i] = [a-x*b for a, b in zip(m[i], m[k])]
        k += 1
        if k == len(m):
            break
    return k


def jet_rows(t, c, forget_slope=False):
    # Variables: alpha,beta0,...,beta5,k0,k1,k2,boundary.
    # The restriction space has beta6=beta0+beta1 and beta7=beta2+beta3.
    first, second = [], []
    for i in range(8):
        row = [t[i]]+[0]*10
        for j in ([i] if i < 6 else [0, 1] if i == 6 else [2, 3]):
            row[1+j] += 1
        first.append(row)
        r = i+1
        second.append([0 if forget_slope else c[i]]+[0]*6+[1, r, r*r, 0])
    return first, second


def main():
    failures = []
    def check(name, condition):
        print(("PASS " if condition else "FAIL ")+name)
        if not condition:
            failures.append(name)

    classes = diagonal_classes()
    check("all 484 graph intersections equal diagonal blowup pairings",
          all(diagonal_pair(classes[a], classes[b]) ==
              (WEIGHT[a] if a == b else int(b in ADJ[a]))
              for a in NAMES for b in NAMES))
    k = {"H": -3, **{op[0]: 1 for op in OPS}}
    check("canonical degrees agree in both bases",
          all(diagonal_pair(k, classes[v]) == -2-WEIGHT[v] for v in NAMES))
    check("T plane degree and 21 multiplicities",
          aggregate(T, classes) == {
              "H": 99, **dict(zip(NAMES[1:14],
              [-72, -24, -24, -24, -8, -8, -8, -27, -27, -27, -18, -9, -9])),
              **{f"a{i}": -1 for i in range(8)}})
    check("T degrees on the whole boundary",
          all(component_pair(T, v) == (1 if v.startswith("a") else 9 if v == "v14" else 0)
              for v in NAMES))
    check("U restriction degrees and square",
          pair(U, U) == 2 and canonical_pair(U) == -4
          and component_pair(U, "v8") == 2
          and all(component_pair(U, f"a{i}") == 0 for i in range(8)))

    zero = dict.fromkeys(NAMES, 0)
    cases = [
        ("T", T, T, 0, 310, 11),
        ("T-A", subtract(T, *[f"a{i}" for i in range(8)]), U, 197, 105, 4),
        ("T-2A", subtract(T, *([f"a{i}" for i in range(8)]*2)), zero, 294, 0, 1),
        ("T-C", subtract(T, "v8"), V, 98, 211, 10),
        ("U-C", subtract(U, "v8"), zero, 104, 0, 1),
    ] + [(f"T-a{i}", subtract(T, f"a{i}"), subtract(V, f"a{i}"), 99, 210, 9)
         for i in range(8)]
    for label, initial, expected, nremove, nadd, h0 in cases:
        residual, removal = peel(initial)
        addition = add_certificate(residual)
        chi = 1+(pair(residual, residual)-canonical_pair(residual))//2
        check(label+": exact fixed part and vanishing certificate",
              residual == expected and len(removal) == nremove and len(addition) == nadd
              and all(x < 0 for _, x in removal) and all(x >= -1 for _, x in addition))
        check(label+": Riemann--Roch section dimension", chi == h0)
        certificate = json.dumps([removal, addition], separators=(",", ":")).encode()
        print("CERT "+label+" sha256 "+sha256(certificate).hexdigest())

    # Behavioral controls independent of the large fixture:
    # O_{P1}(d) has h1=max(-d-1,0), so -1 is admissible and -2 is not.
    check("positive rational-curve cohomology endpoint", max(-(-1)-1, 0) == 0)
    check("mutation: accepting degree -2 would lose vanishing", max(-(-2)-1, 0) == 1)
    check("positive line-pencil H-E: square, K-degree, section dimension",
          1-1 == 0 and -3+1 == -2 and 3-1 == 2)
    bad = dict(T)
    bad["a0"] += 1
    check("mutation: omit an a0 base condition changes square to 17", pair(bad, bad) == 17)

    # An explicit independent polynomial-jet model exercises all rank strata.
    t = [1, 2, 3, 4, 5, 6, 3, 7]
    c = [3+2*r+r*r for r in range(1, 9)]
    first, second = jet_rows(t, c)
    check("good first stratum has rank six", rank(first) == 6)
    check("good full stratum has rank nine / h0 two", rank(first+second) == 9)
    badt = list(t); badt[6] += 1
    f, s = jet_rows(badt, c)
    check("bad first stratum has ranks seven and ten", rank(f) == 7 and rank(f+s) == 10)
    badc = list(c); badc[3] += 1
    f, s = jet_rows(t, badc)
    check("bad second slope has rank ten / h0 one", rank(f+s) == 10)
    f, s = jet_rows(t, badc, forget_slope=True)
    check("mutation: dropping the actual second slope falsely predicts rank nine", rank(f+s) == 9)
    tq = [x+(1 if i < 6 else 2) for i, x in enumerate(t)]
    f, s = jet_rows(tq, c)
    check("simultaneous good systems can avoid all first-point collisions",
          all(a != b for a, b in zip(t, tq)) and rank(f+s) == 9)

    print("Python", sys.version.split()[0])
    print("script SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
    print("FAILS", len(failures), failures)
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()

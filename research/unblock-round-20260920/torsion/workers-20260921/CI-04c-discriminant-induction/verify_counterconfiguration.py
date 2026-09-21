#!/usr/bin/env python3
"""Exact arithmetic oracle for the displayed CI-04c counterconfiguration.

The fixture below is a closed integer table, not imported from the blow-up
generator or obtained by solving the tested identities.  Only Python's
standard library and rational arithmetic are used.  This is an author
arithmetic cross-check, not independent mathematical review.
"""

import copy
from fractions import Fraction as Q
import json
import sys


def fixture():
    vertices, edges = [], []

    def add(name, w, lam, m, n=None, role="C"):
        vertices.append(dict(name=name, w=w, lam=lam, m=m,
                             n=m if n is None else n, role=role))

    def path(*names):
        edges.extend([a, b] for a, b in zip(names, names[1:]))

    for name, w, lam, pole in (
        ("v2", -3, -1, 27), ("v3", -2, 0, 3), ("v4", -2, -1, 6),
        ("v5", -26, -2, 9), ("v6", -2, -1, 1), ("v7", -2, -3, 2),
        ("v8", -32, -5, 3), ("v10", -1, 0, 45), ("v11", -3, 1, 18),
        ("v13", -2, 3, 9), ("f1", -2, -3, 36), ("f2", -1, -5, 45),
    ):
        add(name, w, lam, pole)
    add("v12", -3, 2, 0, role="VF")
    add("v14", -1, 5, 0, role="Dd")
    hweights = (-5, -3, -3, -3, -2, -2, -2, -2, -2, -1, -1, -2, -1, -2, -2, -1)
    hlambdas = (-7, -12, -17, -22, -27, -32, -37, -42, -47, -52, -39, -19, -26, -9, -11, -13)
    hpoles = (12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 39, 27, 39, 21, 30, 39)
    for i, row in enumerate(zip(hweights, hlambdas, hpoles), 1):
        add(f"h{i}", *row)
    path("v6", "v7", "v8", "h10", "h9", "h8", "h7", "h6", "h5", "h4",
         "h11", "h3", "h2", "h12", "h13", "h1", "h14", "h15", "h16", "v5")
    path("v5", "v4", "v3")
    path("v5", "f2", "f1", "v2", "v10", "v11", "v13", "v14", "v12")
    for i in range(8):
        add(f"a{i}", -3, -4, 2)
        add(f"p{i}_1", -2, -3, 1, 2)
        add(f"p{i}_2", -1, -2, 0, 2, "Ps")
        add(f"q{i}_1", -2, -3, 2, 1)
        add(f"q{i}_2", -1, -2, 2, 0, "Qs")
        path("v8", f"a{i}")
        path(f"a{i}", f"p{i}_1", f"p{i}_2")
        path(f"a{i}", f"q{i}_1", f"q{i}_2")
    for i in range(5):
        for j, row in enumerate(((-3, -4, 3), (-1, -9, 6), (-1, -3, 3)), 1):
            add(f"b{i}_{j}", *row)
        path("v8", f"b{i}_2", f"b{i}_1", f"b{i}_3")
    for i in range(3):
        cw = (-2, -2, -2, -4, -2, -2, -2, -2, -1)
        cl = (-4, -3, -2, -1, 0, -1, -2, -1, 0)
        ct = (3, 3, 3, 3, 3, 6, 9, 9, 9)
        for j, row in enumerate(zip(cw, cl, ct), 1):
            add(f"c{i}_{j}", *row)
        path("v8", f"c{i}_1", f"c{i}_2", f"c{i}_3", f"c{i}_4",
             f"c{i}_7", f"c{i}_6", f"c{i}_5")
        path(f"c{i}_7", f"c{i}_8", f"c{i}_9")
    for i in range(8):
        add(f"d{i}_1", -2, -1, 9)
        add(f"d{i}_2", -1, 0, 9)
        path("v5", f"d{i}_1", f"d{i}_2")
    for i in range(4):
        for j, row in enumerate(((-3, -1, 9), (-1, -3, 18), (-1, 0, 9)), 1):
            add(f"e{i}_{j}", *row)
        path("v5", f"e{i}_2", f"e{i}_1", f"e{i}_3")
    return dict(mu=16, vertices=vertices, edges=edges)


def inertia_det(matrix):
    """Exact symmetric Schur elimination, including zero-diagonal 2x2 pivots."""
    a = {i: {j: Q(x) for j, x in enumerate(row) if x}
         for i, row in enumerate(matrix)}
    pos = neg = zero = 0
    determinant = Q(1)
    while a:
        choices = [i for i in a if a[i].get(i, 0)]
        if choices:
            i = min(choices, key=lambda x: len(a[x]))
            pivot = a[i][i]
            determinant *= pivot
            pos += pivot > 0
            neg += pivot < 0
            nbrs = [j for j in a[i] if j != i]
            for j in nbrs:
                for k in nbrs:
                    value = a[j].get(k, Q(0)) - a[j][i] * a[i][k] / pivot
                    if value:
                        a[j][k] = value
                    else:
                        a[j].pop(k, None)
            for j in nbrs:
                a[j].pop(i)
            del a[i]
            continue
        # Every remaining diagonal is zero.  An edge gives a block with
        # determinant -b^2 and inertia (1,1); an isolated point is a nullity.
        i = next(iter(a))
        if not a[i]:
            zero += 1
            determinant = Q(0)
            del a[i]
            continue
        j, b = next(iter(a[i].items()))
        assert j != i
        nbrs = (set(a[i]) | set(a[j])) - {i, j}
        for u in nbrs:
            for v in nbrs:
                correction = (a[u].get(i, 0) * a[j].get(v, 0)
                              + a[u].get(j, 0) * a[i].get(v, 0)) / b
                value = a[u].get(v, Q(0)) - correction
                if value:
                    a[u][v] = value
                else:
                    a[u].pop(v, None)
        for u in nbrs:
            a[u].pop(i, None)
            a[u].pop(j, None)
        del a[i], a[j]
        pos += 1
        neg += 1
        determinant *= -b * b
    return (pos, neg, zero), determinant


def certify(data, complement=True):
    vs, mu = data["vertices"], data["mu"]
    names = [v["name"] for v in vs]
    ix = {name: i for i, name in enumerate(names)}
    nn = len(vs)
    mat = [[0] * nn for _ in vs]
    nbr = [set() for _ in vs]
    for i, v in enumerate(vs):
        mat[i][i] = v["w"]
    for a, b in data["edges"]:
        i, j = ix[a], ix[b]
        assert i != j and mat[i][j] == 0
        mat[i][j] = mat[j][i] = 1
        nbr[i].add(j)
        nbr[j].add(i)
    role = lambda r: [i for i, v in enumerate(vs) if v["role"] == r]
    corners, ps, qs, ds, vf = (role(r) for r in ("C", "Ps", "Qs", "Dd", "VF"))
    cset = set(corners)
    visited, todo = set(), [0]
    while todo:
        i = todo.pop()
        if i not in visited:
            visited.add(i)
            todo.extend(nbr[i] - visited)
    checks = {"tree": len(visited) == nn and len(data["edges"]) == nn - 1}
    checks["integral labels"] = len(ix) == nn and all(
        isinstance(v[key], int) for v in vs for key in ("w", "lam", "m", "n"))
    checks["pole roles"] = all(vs[i]["m"] > 0 and vs[i]["n"] > 0 for i in corners)
    checks["pole roles"] &= all(vs[i]["m"] == 0 < vs[i]["n"] for i in ps)
    checks["pole roles"] &= all(vs[i]["n"] == 0 < vs[i]["m"] for i in qs)
    checks["pole roles"] &= all(vs[i]["m"] == vs[i]["n"] == 0 for i in ds + vf)
    checks["section attachments"] = all(len(nbr[i]) == 1 and nbr[i] <= cset for i in ps + qs)
    patt = {i: next(iter(nbr[i])) for i in ps}
    qatt = {i: next(iter(nbr[i])) for i in qs}
    datt = {i: next(iter(nbr[i] & cset)) for i in ds}
    checks["D and VF attachments"] = all(len(nbr[i] & cset) == 1
        and all(j in cset or j in vf for j in nbr[i]) for i in ds)
    checks["D and VF attachments"] &= all(all(j in vf or j in ds for j in nbr[i]) for i in vf)
    # This fixture has one VF vertex; the condition below explicitly enforces
    # its one-root noncontractible-cluster interpretation.
    checks["reduced VF contract"] = (not vf) or (len(vf) == 1 and len(nbr[vf[0]]) == 1
        and next(iter(nbr[vf[0]])) in ds and vs[vf[0]]["w"] <= -2)
    checks["section reduction"] = all(vs[c]["m"] == 1 and vs[c]["n"] % vs[i]["n"] == 0
        and vs[i]["w"] == -vs[c]["n"] // vs[i]["n"] for i, c in patt.items())
    checks["section reduction"] &= all(vs[c]["n"] == 1 and vs[c]["m"] % vs[i]["m"] == 0
        and vs[i]["w"] == -vs[c]["m"] // vs[i]["m"] for i, c in qatt.items())
    mv = lambda x: [sum(mat[i][j] * x[j] for j in range(nn)) for i in range(nn)]
    dot = lambda x, y: sum(a * b for a, b in zip(x, y))
    m, n, lam = ([v[key] for v in vs] for key in ("m", "n", "lam"))
    k = [x - 1 for x in lam]
    am, bn, km = mv(m), mv(n), mv(k)
    expected_a = [int(i in ps) + (m[datt[i]] if i in ds else 0) for i in range(nn)]
    expected_b = [int(i in qs) + (n[datt[i]] if i in ds else 0) for i in range(nn)]
    checks["all fibre and degree rows"] = am == expected_a and bn == expected_b
    checks["two isotropic fibres"] = dot(m, am) == dot(n, bn) == 0 and dot(m, bn) == mu
    checks["adjunction"] = km == [-2 - v["w"] for v in vs]
    ram = [lam[i] - 1 + 2 * m[i] + 2 * n[i] for i in range(nn)]
    rho = {i: lam[i] + m[i] + n[i] for i in corners}
    checks["effective ramification"] = all(x >= 0 for x in ram)
    checks["ramification roles"] = all(ram[i] == n[i] - 1 for i in ps)
    checks["ramification roles"] &= all(ram[i] == m[i] - 1 for i in qs)
    checks["ramification roles"] &= all(ram[i] == lam[i] - 1 and lam[i] >= 1 for i in ds)
    checks["ramification roles"] &= all(ram[i] >= 1 and lam[i] >= 2 for i in vf)
    checks["corner resonance"] = all(x >= 0 for x in rho.values())
    checks["section forced defect"] = all(rho[c] == 0 for c in list(patt.values()) + list(qatt.values()))
    checks["strict missing-sheet budget"] = all(1 <= lam[i] <= mu - 1 for i in ds)
    checks["pole budgets"] = sum(n[i] for i in ps) == sum(m[i] for i in qs) == mu
    checks["counterexample branch counts"] = mu == 1 or (len(ps) >= 2 and len(qs) >= 2 and bool(ds))
    checks["common D slope"] = len({Q(m[c], n[c]) for c in datt.values()}) <= 1
    checks["star identity"] = all(
        rho[i] * vs[i]["w"] + sum(rho[j] for j in nbr[i] & cset)
        + sum(lam[j] for j in ds if datt[j] == i) == len(nbr[i]) - 2 for i in corners)
    checks["summed star identity"] = sum(lam[j] - 1 for j in ds) + sum(
        rho[i] * (vs[i]["w"] + len(nbr[i] & cset)) for i in corners) == len(ps) + len(qs) - 2
    checks["genus"] = all(x >= -2 and x % 2 == 0 for x in (dot(k, am), dot(k, bn)))
    checks["canonical square"] = dot(k, km) == 10 - nn
    sig, det = inertia_det(mat)
    csig, cdet = inertia_det([[mat[i][j] for j in corners] for i in corners])
    checks["signature"] = sig == (1, nn - 1, 0)
    checks["unimodularity"] = abs(det) == 1
    checks["negative corner form"] = csig == (0, len(corners), 0)
    checks["negative VF form"] = not vf or inertia_det(
        [[mat[i][j] for j in vf] for i in vf])[0] == (0, len(vf), 0)
    metrics = dict(r=nn, det=str(det), signature=sig, mu=mu,
                   K2=dot(k, km), KA=dot(k, am), KB=dot(k, bn),
                   corner_determinant=str(cdet))
    if complement:
        basis = [{i: 1} for i in corners + vf]
        basis += [{i: 1, ps[0]: -1} for i in ps[1:]]
        basis += [{i: 1, qs[0]: -1} for i in qs[1:]]
        basis += [{i: 1, ps[0]: -m[datt[i]], qs[0]: -n[datt[i]]} for i in ds]
        gram = [[sum(x * y * mat[i][j] for i, x in a.items() for j, y in b.items())
                 for b in basis] for a in basis]
        lsig, ldet = inertia_det(gram)
        checks["complement orthogonality"] = len(basis) == nn - 2 and all(
            sum(x * am[i] for i, x in a.items()) == sum(x * bn[i] for i, x in a.items()) == 0
            for a in basis)
        checks["complement discriminant"] = ldet == -det * mu * mu
        checks["negative complement"] = lsig == (0, nn - 2, 0)
        metrics.update(L0_discriminant=str(ldet), L0_signature=lsig)
    return checks, metrics


def small_model(mu3=False):
    if mu3:
        rows = zip(range(8), [-1, -3, -3, -2, -1, -2, -1, 2],
                   [-5, -3, -3, -1, -2, -1, -2, 2],
                   [3, 2, 1, 0, 0, 1, 2, 0], [3, 1, 2, 1, 2, 0, 0, 0],
                   ["C", "C", "C", "Ps", "Ps", "Qs", "Qs", "Dd"])
        edges = [(0, 1), (0, 2), (0, 7), (2, 3), (2, 4), (1, 5), (1, 6)]
    else:
        rows = zip(range(5), [-1, -2, -2, -2, -1], [-2, -1, -3, -2, -1],
                   [2, 1, 2, 1, 0], [1, 0, 1, 1, 1], ["C", "Qs", "C", "C", "Ps"])
        edges = [(0, 2), (1, 2), (2, 3), (3, 4)]
    return dict(mu=3 if mu3 else 1, edges=edges,
                vertices=[dict(name=name, w=w, lam=lam, m=m, n=n, role=role)
                          for name, w, lam, m, n, role in rows])


def main():
    data = fixture()
    if "--json" in sys.argv:
        print(json.dumps(data, indent=2, sort_keys=True))
        return
    checks, metrics = certify(data)
    for name, ok in checks.items():
        print(("PASS " if ok else "FAIL ") + name)
    print("COUNTERCONFIGURATION", json.dumps(metrics, sort_keys=True))
    fails = [name for name, ok in checks.items() if not ok]
    m1, _ = certify(small_model())
    print("M1_POSITIVE_CONTROL", all(m1.values()))
    if not all(m1.values()):
        fails.append("M1")
    mu3, mu3_metrics = certify(small_model(True))
    bad = {name for name, ok in mu3.items() if not ok}
    print("MU3_NEGATIVE_CONTROL", sorted(bad), json.dumps(mu3_metrics, sort_keys=True))
    if bad != {"unimodularity", "canonical square"}:
        fails.append("mu3 expected failures")
    for label, vertex, field, value, required in (
        ("D lambda", "v14", "lam", 4, "adjunction"),
        ("section pole", "p0_2", "n", 1, "all fibre and degree rows"),
        ("VF weight", "v12", "w", -2, "adjunction"),
        ("D weight", "v14", "w", 0, "unimodularity"),
    ):
        mutant = copy.deepcopy(data)
        next(v for v in mutant["vertices"] if v["name"] == vertex)[field] = value
        mc, _ = certify(mutant, complement=False)
        rejected = not mc[required]
        print("MUTATION", label, "REJECTED", rejected, "by", required)
        if not rejected:
            fails.append(label)
    print("FAILS", len(fails), fails)
    raise SystemExit(bool(fails))


if __name__ == "__main__":
    main()

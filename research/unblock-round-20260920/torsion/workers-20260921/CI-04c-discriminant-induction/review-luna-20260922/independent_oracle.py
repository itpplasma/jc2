#!/usr/bin/env python3
"""Fresh exact audit of the CI-04c 140-vertex numerical certificate.

This file is intentionally self-contained.  It does not import either CI-04c
author script or CI-04b's search.  The fixture is entered from the displayed
family tables, and a separate operation ledger reconstructs the claimed
boundary blowups/blowdowns.  All arithmetic is integer/rational.
"""

from copy import deepcopy
from fractions import Fraction


Q = Fraction


class Report:
    def __init__(self, prefix=""):
        self.prefix = prefix
        self.failed = []

    def test(self, name, condition):
        ok = bool(condition)
        print(("PASS " if ok else "FAIL ") + self.prefix + name)
        if not ok:
            self.failed.append(name)
        return ok


def edge(a, b):
    if a == b:
        raise AssertionError("loop")
    return tuple(sorted((a, b)))


def add_edge(edges, a, b):
    e = edge(a, b)
    if e in edges:
        raise AssertionError("duplicate edge: %r" % (e,))
    edges.add(e)


def put_vertex(vertices, name, w, lam, m, n, role="C"):
    if name in vertices:
        raise AssertionError("duplicate vertex: %s" % name)
    vertices[name] = dict(name=name, w=w, lam=lam, m=m, n=n, role=role)


def add_path(edges, *names):
    for a, b in zip(names, names[1:]):
        add_edge(edges, a, b)


def certificate():
    """Enter the finite table from 02-result.md, independently of its code."""
    v, e = {}, set()

    for row in (
        ("v2", -3, -1, 27), ("v3", -2, 0, 3),
        ("v4", -2, -1, 6), ("v5", -26, -2, 9),
        ("v6", -2, -1, 1), ("v7", -2, -3, 2),
        ("v8", -32, -5, 3), ("v10", -1, 0, 45),
        ("v11", -3, 1, 18), ("v13", -2, 3, 9),
        ("f1", -2, -3, 36), ("f2", -1, -5, 45),
    ):
        put_vertex(v, row[0], row[1], row[2], row[3], row[3])
    put_vertex(v, "v12", -3, 2, 0, 0, "VF")
    put_vertex(v, "v14", -1, 5, 0, 0, "Dd")

    hw = (-5, -3, -3, -3, -2, -2, -2, -2, -2, -1, -1, -2, -1, -2, -2, -1)
    hl = (-7, -12, -17, -22, -27, -32, -37, -42, -47, -52, -39, -19, -26, -9, -11, -13)
    ht = (12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 39, 27, 39, 21, 30, 39)
    for i, (w, lam, t) in enumerate(zip(hw, hl, ht), 1):
        put_vertex(v, "h%d" % i, w, lam, t, t)

    add_path(e, "v6", "v7", "v8", "h10", "h9", "h8", "h7", "h6", "h5",
             "h4", "h11", "h3", "h2", "h12", "h13", "h1", "h14", "h15",
             "h16", "v5")
    add_path(e, "v5", "v4", "v3")
    add_path(e, "v5", "f2", "f1", "v2", "v10", "v11", "v13", "v14", "v12")

    for i in range(8):
        a = "a%d" % i
        p1, p2, q1, q2 = ("p%d_1" % i, "p%d_2" % i, "q%d_1" % i, "q%d_2" % i)
        put_vertex(v, a, -3, -4, 2, 2)
        put_vertex(v, p1, -2, -3, 1, 2)
        put_vertex(v, p2, -1, -2, 0, 2, "Ps")
        put_vertex(v, q1, -2, -3, 2, 1)
        put_vertex(v, q2, -1, -2, 2, 0, "Qs")
        add_path(e, "v8", a)
        add_path(e, a, p1, p2)
        add_path(e, a, q1, q2)

    for i in range(5):
        rows = ((-3, -4, 3), (-1, -9, 6), (-1, -3, 3))
        for j, (w, lam, t) in enumerate(rows, 1):
            put_vertex(v, "b%d_%d" % (i, j), w, lam, t, t)
        add_path(e, "v8", "b%d_2" % i, "b%d_1" % i, "b%d_3" % i)

    for i in range(3):
        ws = (-2, -2, -2, -4, -2, -2, -2, -2, -1)
        ls = (-4, -3, -2, -1, 0, -1, -2, -1, 0)
        ts = (3, 3, 3, 3, 3, 6, 9, 9, 9)
        for j, (w, lam, t) in enumerate(zip(ws, ls, ts), 1):
            put_vertex(v, "c%d_%d" % (i, j), w, lam, t, t)
        add_path(e, "v8", "c%d_1" % i, "c%d_2" % i, "c%d_3" % i,
                 "c%d_4" % i, "c%d_7" % i, "c%d_6" % i, "c%d_5" % i)
        add_path(e, "c%d_7" % i, "c%d_8" % i, "c%d_9" % i)

    for i in range(8):
        put_vertex(v, "d%d_1" % i, -2, -1, 9, 9)
        put_vertex(v, "d%d_2" % i, -1, 0, 9, 9)
        add_path(e, "v5", "d%d_1" % i, "d%d_2" % i)

    for i in range(4):
        rows = ((-3, -1, 9), (-1, -3, 18), (-1, 0, 9))
        for j, (w, lam, t) in enumerate(rows, 1):
            put_vertex(v, "e%d_%d" % (i, j), w, lam, t, t)
        add_path(e, "v5", "e%d_2" % i, "e%d_1" % i, "e%d_3" % i)

    return dict(mu=16, vertices=v, edges=e)


class Boundary:
    """Minimal independent boundary operation ledger."""
    def __init__(self):
        self.v = {"v1": [1, -2]}
        self.e = set()
        self.log = []

    def blowup(self, name, a, b=None):
        if name in self.v or a not in self.v:
            raise AssertionError("bad blowup vertex")
        self.v[name] = [-1, None]
        self.v[a][0] -= 1
        self.e.add(edge(name, a))
        if b is None:
            self.v[name][1] = self.v[a][1] + 1
        else:
            old = edge(a, b)
            if old not in self.e:
                raise AssertionError("node is not an edge")
            self.e.remove(old)
            self.v[b][0] -= 1
            self.e.add(edge(name, b))
            self.v[name][1] = self.v[a][1] + self.v[b][1]
        self.log.append(("blowup", name, a) if b is None else
                        ("blowup", name, a, b))

    def neighbours(self, name):
        return [b if a == name else a for a, b in self.e if name in (a, b)]

    def blowdown(self, name):
        if name not in self.v or self.v[name][0] != -1:
            raise AssertionError("not a (-1)-curve")
        ns = self.neighbours(name)
        if len(ns) > 2:
            raise AssertionError("blowdown would destroy SNC")
        for q in ns:
            self.e.remove(edge(name, q))
            self.v[q][0] += 1
        if len(ns) == 2:
            if edge(ns[0], ns[1]) in self.e:
                raise AssertionError("neighbours already meet")
            self.e.add(edge(ns[0], ns[1]))
        del self.v[name]
        self.log.append(("blowdown", name, tuple(sorted(ns))))


def operation_ledger():
    s = Boundary()

    for name, a, b in (
        ("v2", "v1", None), ("v3", "v2", None),
        ("v4", "v2", "v3"), ("v5", "v2", "v4"),
        ("v6", "v5", None), ("v7", "v5", "v6"),
        ("v8", "v5", "v7"), ("v9", "v1", None),
        ("v10", "v9", None), ("v11", "v10", None),
        ("v12", "v11", None), ("v13", "v11", "v12"),
        ("v14", "v13", "v12"),
    ):
        s.blowup(name, a, b)
    roots = []
    for i in range(8):
        name = "a%d" % i
        s.blowup(name, "v8")
        roots.append(name)
    for i in range(5):
        a = "b%d_1" % i
        s.blowup(a, "v8")
        s.blowup("b%d_2" % i, "v8", a)
        s.blowup("b%d_3" % i, a)
    for i in range(3):
        prev = "v8"
        branch = []
        for j in range(1, 6):
            prev = "c%d_%d" % (i, j)
            s.blowup(prev, "v8" if j == 1 else branch[-1])
            branch.append(prev)
        s.blowup("c%d_6" % i, branch[3], branch[4])
        s.blowup("c%d_7" % i, branch[3], "c%d_6" % i)
        s.blowup("c%d_8" % i, "c%d_7" % i)
        s.blowup("c%d_9" % i, "c%d_8" % i)
    for i in range(8):
        a = "d%d_1" % i
        s.blowup(a, "v5")
        s.blowup("d%d_2" % i, a)
    for i in range(4):
        a = "e%d_1" % i
        s.blowup(a, "v5")
        s.blowup("e%d_2" % i, "v5", a)
        s.blowup("e%d_3" % i, a)
    s.blowup("f1", "v2", "v5")
    s.blowup("f2", "f1", "v5")
    s.blowdown("v1")
    s.blowdown("v9")
    prev = "v5"
    for i in range(1, 11):
        name = "h%d" % i
        s.blowup(name, "v8", prev)
        prev = name
    s.blowup("h11", "h4", "h3")
    s.blowup("h12", "h2", "h1")
    s.blowup("h13", "h12", "h1")
    s.blowup("h14", "h1", "v5")
    s.blowup("h15", "h14", "v5")
    s.blowup("h16", "h15", "v5")
    for i, root in enumerate(roots):
        p1, p2 = "p%d_1" % i, "p%d_2" % i
        q1, q2 = "q%d_1" % i, "q%d_2" % i
        s.blowup(p1, root)
        s.blowup(p2, p1)
        s.blowup(q1, root)
        s.blowup(q2, q1)
    return s


def intersection(data):
    names = list(data["vertices"])
    at = {x: i for i, x in enumerate(names)}
    n = len(names)
    m = [[0] * n for _ in range(n)]
    for i, x in enumerate(names):
        m[i][i] = data["vertices"][x]["w"]
    for a, b in data["edges"]:
        i, j = at[a], at[b]
        if m[i][j] != 0:
            raise AssertionError("duplicate edge in matrix")
        m[i][j] = m[j][i] = 1
    return names, at, m


def multiply(m, x):
    return [sum(a * b for a, b in zip(row, x)) for row in m]


def pairing(m, x, y):
    return sum(x[i] * m[i][j] * y[j]
               for i in range(len(m)) for j in range(len(m)))


def exact_inertia(matrix):
    """Congruence elimination over Q, with a zero-diagonal 2x2 pivot."""
    a = [[Q(x) for x in row] for row in matrix]
    pos = neg = zero = 0
    determinant = Q(1)
    while a:
        n = len(a)
        i = next((k for k in range(n) if a[k][k]), None)
        if i is not None:
            order = [i] + [k for k in range(n) if k != i]
            a = [[a[p][q] for q in order] for p in order]
            p = a[0][0]
            determinant *= p
            if p > 0:
                pos += 1
            else:
                neg += 1
            for r in range(1, n):
                for c in range(1, n):
                    a[r][c] -= a[r][0] * a[0][c] / p
            a = [row[1:] for row in a[1:]]
            continue
        pair = next(((i, j) for i in range(n) for j in range(i + 1, n)
                     if a[i][j]), None)
        if pair is None:
            zero += n
            determinant = Q(0)
            break
        i, j = pair
        order = [i, j] + [k for k in range(n) if k not in (i, j)]
        a = [[a[p][q] for q in order] for p in order]
        b = a[0][1]
        # The remaining Schur complement for [[0,b],[b,0]].
        for r in range(2, n):
            for c in range(2, n):
                a[r][c] -= (a[r][0] * a[1][c] + a[r][1] * a[0][c]) / b
        determinant *= -b * b
        pos += 1
        neg += 1
        a = [row[2:] for row in a[2:]]
    return (pos, neg, zero), determinant


def vectors_for_complement(names, at, data):
    by_role = lambda role: [x for x in names if data["vertices"][x]["role"] == role]
    corners = by_role("C")
    ps, qs, ds, vf = by_role("Ps"), by_role("Qs"), by_role("Dd"), by_role("VF")
    m = {x: data["vertices"][x]["m"] for x in names}
    n = {x: data["vertices"][x]["n"] for x in names}
    nbr = {x: set() for x in names}
    for a, b in data["edges"]:
        nbr[a].add(b)
        nbr[b].add(a)
    p0, q0 = ps[0], qs[0]
    out = []
    for x in corners + vf:
        out.append({x: 1})
    for x in ps[1:]:
        out.append({x: 1, p0: -1})
    for x in qs[1:]:
        out.append({x: 1, q0: -1})
    for x in ds:
        cands = nbr[x] & set(corners)
        if len(cands) != 1:
            raise AssertionError("D attachment")
        c = next(iter(cands))
        out.append({x: 1, p0: -m[c], q0: -n[c]})
    return out


def gram(m, vectors):
    n = len(m)
    dense = []
    for v in vectors:
        if isinstance(v, dict):
            dense.append([v.get(i, 0) for i in range(n)])
        else:
            dense.append(v)
    return [[pairing(m, a, b) for b in dense] for a in dense]


def audit(data, report, complement=True):
    names, at, mat = intersection(data)
    vs = data["vertices"]
    nvert = len(names)
    nbr = {x: set() for x in names}
    for a, b in data["edges"]:
        nbr[a].add(b)
        nbr[b].add(a)
    role = lambda r: [x for x in names if vs[x]["role"] == r]
    corners, ps, qs, ds, vf = (role(r) for r in ("C", "Ps", "Qs", "Dd", "VF"))
    cset = set(corners)

    seen, stack = set(), [names[0]] if names else []
    while stack:
        x = stack.pop()
        if x not in seen:
            seen.add(x)
            stack.extend(nbr[x] - seen)
    full_shape = (nvert == 140 and tuple(map(len, (corners, ps, qs, ds, vf))) ==
                  (122, 8, 8, 1, 1))
    if nvert == 140:
        report.test("fixture shape 140/122/8/8/1/1", full_shape)
    report.test("tree", len(data["edges"]) == nvert - 1 and len(seen) == nvert)
    report.test("unique integral labels", len(set(names)) == nvert and
                all(type(vs[x][key]) is int for x in names for key in ("w", "lam", "m", "n")))
    report.test("role pole signs", all(vs[x]["m"] > 0 and vs[x]["n"] > 0 for x in corners) and
                all(vs[x]["m"] == 0 < vs[x]["n"] for x in ps) and
                all(vs[x]["n"] == 0 < vs[x]["m"] for x in qs) and
                all(vs[x]["m"] == vs[x]["n"] == 0 for x in ds + vf))
    report.test("sections are disjoint leaves on corners",
                all(len(nbr[x]) == 1 and next(iter(nbr[x])) in cset for x in ps + qs) and
                not any(a in ps + qs and b in ps + qs for a, b in data["edges"]))

    pattach = {x: next(iter(nbr[x])) for x in ps}
    qattach = {x: next(iter(nbr[x])) for x in qs}
    dattach = {x: next(iter(nbr[x] & cset)) for x in ds}
    report.test("D/VF roles and attachments",
                all(len(nbr[x] & cset) == 1 and
                    all(y in cset or y in vf for y in nbr[x]) for x in ds) and
                all(all(y in vf or y in ds for y in nbr[x]) for x in vf))
    report.test("reduced VF contract: one noncontractible [-3] cluster",
                not vf or (len(vf) == 1 and len(nbr[vf[0]]) == 1 and
                next(iter(nbr[vf[0]])) in ds and vs[vf[0]]["w"] <= -2 and
                exact_inertia([[mat[at[vf[0]]][at[vf[0]]]]])[0] == (0, 1, 0) and
                exact_inertia([[mat[at[vf[0]]][at[vf[0]]]]])[1] == -3))
    report.test("section reduction/divisibility", all(
        vs[c]["m"] == 1 and vs[c]["n"] % vs[x]["n"] == 0 and
        vs[x]["w"] == -vs[c]["n"] // vs[x]["n"] for x, c in pattach.items()) and
        all(vs[c]["n"] == 1 and vs[c]["m"] % vs[x]["m"] == 0 and
            vs[x]["w"] == -vs[c]["m"] // vs[x]["m"] for x, c in qattach.items()))

    m = [vs[x]["m"] for x in names]
    b = [vs[x]["n"] for x in names]
    lam = [vs[x]["lam"] for x in names]
    k = [x - 1 for x in lam]
    am, bn, km = multiply(mat, m), multiply(mat, b), multiply(mat, k)
    exp_a = [1 if x in ps else (vs[dattach[x]]["m"] if x in ds else 0) for x in names]
    exp_b = [1 if x in qs else (vs[dattach[x]]["n"] if x in ds else 0) for x in names]
    report.test("all fibre and section degree rows", am == exp_a and bn == exp_b)
    report.test("two isotropic fibres and A.B=mu",
                pairing(mat, m, m) == 0 and pairing(mat, b, b) == 0 and
                pairing(mat, m, b) == data["mu"])
    report.test("adjunction rows K.E=-2-E^2", km == [-2 - vs[x]["w"] for x in names])

    ram = [lam[i] - 1 + 2 * m[i] + 2 * b[i] for i in range(nvert)]
    rho = {x: vs[x]["lam"] + vs[x]["m"] + vs[x]["n"] for x in corners}
    report.test("effective ramification coefficients", all(x >= 0 for x in ram))
    report.test("ramification labels by role",
                all(ram[at[x]] == vs[x]["n"] - 1 for x in ps) and
                all(ram[at[x]] == vs[x]["m"] - 1 for x in qs) and
                all(ram[at[x]] == vs[x]["lam"] - 1 and vs[x]["lam"] >= 1 for x in ds) and
                all(ram[at[x]] >= 1 and vs[x]["lam"] >= 2 for x in vf))
    report.test("corner resonance", all(x >= 0 for x in rho.values()))
    report.test("forced rho=0 at every section corner",
                all(rho[c] == 0 for c in list(pattach.values()) + list(qattach.values())))
    report.test("strict missing-sheet budget", all(1 <= vs[x]["lam"] <= data["mu"] - 1 for x in ds))

    bp, bq = len(ps), len(qs)
    report.test("pole budgets", sum(vs[x]["n"] for x in ps) == data["mu"] and
                sum(vs[x]["m"] for x in qs) == data["mu"])
    report.test("corrected max pole count", data["mu"] == 1 or max(bp, bq) >= 2)
    report.test("both-large subcase", data["mu"] == 1 or (bp >= 2 and bq >= 2))
    report.test("D-type exists for mu>1", data["mu"] == 1 or bool(ds))
    report.test("common D slope", len({Q(vs[c]["m"], vs[c]["n"]) for c in dattach.values()}) <= 1)

    for c in corners:
        cn = [x for x in nbr[c] if x in cset]
        dsum = sum(vs[x]["lam"] for x, a in dattach.items() if a == c)
        left = rho[c] * vs[c]["w"] + sum(rho[x] for x in cn) + dsum
        report.test("star at %s" % c, left == len(nbr[c]) - 2)
    summed = sum(vs[x]["lam"] - 1 for x in ds) + sum(
        rho[c] * (vs[c]["w"] + len(nbr[c] & cset)) for c in corners)
    report.test("summed star", summed == bp + bq - 2)

    KA, KB = sum(k[i] * am[i] for i in range(nvert)), sum(k[i] * bn[i] for i in range(nvert))
    report.test("genus parity/nonnegative", all(x >= -2 and x % 2 == 0 for x in (KA, KB)))
    report.test("canonical square K^2=10-r", pairing(mat, k, k) == 10 - nvert)
    inertia, det_l = exact_inertia(mat)
    report.test("signature (1,r-1)", inertia == (1, nvert - 1, 0))
    report.test("unimodularity", abs(det_l) == 1)
    if nvert == 140:
        report.test("fixture determinant -1", det_l == -1)
    corner_mat = [[mat[at[x]][at[y]] for y in corners] for x in corners]
    report.test("negative corner form", exact_inertia(corner_mat)[0] == (0, len(corners), 0))
    vf_mat = [[mat[at[x]][at[y]] for y in vf] for x in vf]
    report.test("negative VF form", exact_inertia(vf_mat)[0] == (0, len(vf), 0))

    if complement:
        basis = vectors_for_complement(names, at, data)
        zero_a = all(sum(z.get(x, 0) * am[at[x]] for x in z) == 0 for z in basis)
        zero_b = all(sum(z.get(x, 0) * bn[at[x]] for x in z) == 0 for z in basis)
        report.test("orthogonal complement basis rank r-2", len(basis) == nvert - 2)
        report.test("orthogonal complement basis", zero_a and zero_b)
        dense_basis = [[z.get(x, 0) for x in names] for z in basis]
        g = gram(mat, dense_basis)
        isig, idisc = exact_inertia(g)
        det_l = exact_inertia(mat)[1]
        report.test("orthogonal discriminant formula", idisc == -det_l * data["mu"] ** 2)
        if nvert == 140:
            report.test("fixture orthogonal discriminant mu^2", idisc == data["mu"] ** 2)
        report.test("orthogonal complement negative", isig == (0, nvert - 2, 0))

    return dict(failed=report.failed, KA=KA, KB=KB,
                K2=pairing(mat, k, k), determinant=exact_inertia(mat)[1],
                signature=exact_inertia(mat)[0])


def m1_control():
    v = {}
    for row in (
        ("L", -1, -2, 2, 1, "C"), ("E1", -2, -1, 1, 0, "Qs"),
        ("E2", -2, -3, 2, 1, "C"), ("E3", -2, -2, 1, 1, "C"),
        ("E4", -1, -1, 0, 1, "Ps"),
    ):
        put_vertex(v, row[0], row[1], row[2], row[3], row[4], row[5])
    return dict(mu=1, vertices=v,
                edges={edge("L", "E2"), edge("E1", "E2"), edge("E2", "E3"), edge("E3", "E4")})


def mu3_control():
    v = {}
    rows = (
        ("C0", -1, -5, 3, 3, "C"), ("C1", -3, -3, 2, 1, "C"),
        ("C2", -3, -3, 1, 2, "C"), ("P1", -2, -1, 0, 1, "Ps"),
        ("P2", -1, -2, 0, 2, "Ps"), ("Q1", -2, -1, 1, 0, "Qs"),
        ("Q2", -1, -2, 2, 0, "Qs"), ("D", 2, 2, 0, 0, "Dd"),
    )
    for row in rows:
        put_vertex(v, row[0], row[1], row[2], row[3], row[4], row[5])
    return dict(mu=3, vertices=v,
                edges={edge("C0", "C1"), edge("C0", "C2"), edge("C0", "D"),
                       edge("C2", "P1"), edge("C2", "P2"), edge("C1", "Q1"),
                       edge("C1", "Q2")})


def run_mutations(base):
    cases = (
        ("D lambda", "v14", "lam", 4, "adjunction rows K.E=-2-E^2"),
        ("section pole", "p0_2", "n", 1, "all fibre and section degree rows"),
        ("VF weight", "v12", "w", -2, "adjunction rows K.E=-2-E^2"),
        ("D weight", "v14", "w", 0, "unimodularity"),
    )
    failed = []
    for title, name, field, value, expected in cases:
        mutant = deepcopy(base)
        mutant["vertices"][name][field] = value
        rr = Report("mutation %s: " % title)
        result = audit(mutant, rr, complement=False)
        rejected = expected in result["failed"]
        print(("PASS " if rejected else "FAIL ") + "mutation %s rejected by %s" % (title, expected))
        if not rejected:
            failed.append(title)
    return failed


def main():
    data = certificate()
    rr = Report("main: ")
    main_result = audit(data, rr)
    # Independently reconstruct the boundary operations and compare only the
    # graph/canonical labels to the closed table above.
    s = operation_ledger()
    blowups = [x for x in s.log if x[0] == "blowup"]
    downs = [x for x in s.log if x[0] == "blowdown"]
    rr.test("operation ledger has 141 blowups", len(blowups) == 141)
    rr.test("operation ledger has 2 legal blowdowns", len(downs) == 2)
    rr.test("operation ledger final names", set(s.v) == set(data["vertices"]))
    rr.test("operation ledger final edges", s.e == data["edges"])
    rr.test("operation ledger final weights/lambda",
            all(s.v[x] == [data["vertices"][x]["w"], data["vertices"][x]["lam"]]
                for x in s.v))

    positive = Report("M1: ")
    m1_result = audit(m1_control(), positive)
    negative = Report("mu3: ")
    mu3_result = audit(mu3_control(), negative)
    expected_mu3 = {"canonical square K^2=10-r", "unimodularity"}
    print("PASS mu3 negative-control exact failure set" if
          set(mu3_result["failed"]) == expected_mu3 else
          "FAIL mu3 negative-control exact failure set")
    if set(mu3_result["failed"]) != expected_mu3:
        rr.failed.append("mu3 control")
    mutation_failures = run_mutations(data)
    if mutation_failures:
        rr.failed.extend("mutation " + x for x in mutation_failures)

    print("MAIN_METRICS", main_result)
    print("M1_ALL_PASS", not positive.failed)
    print("MU3_FAILED", sorted(mu3_result["failed"]))
    print("MUTATION_FAILURES", mutation_failures)
    print("FAILS", len(rr.failed), rr.failed)
    raise SystemExit(1 if rr.failed or positive.failed or set(mu3_result["failed"]) != expected_mu3 else 0)


if __name__ == "__main__":
    main()

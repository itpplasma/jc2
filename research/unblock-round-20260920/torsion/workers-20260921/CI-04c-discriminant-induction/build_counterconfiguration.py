#!/usr/bin/env python3
"""Exact reconstruction of Borisov's first framework and a joint skeleton.

Construction source: Borisov, Frameworks for two-dimensional Keller maps,
EJC 27(3) (2020), P3.54, printed pages 5--11, Figures 4--9 and 13--14.
This constructs a numerical configuration, never a Keller map.  All matrix
arithmetic is over QQ/ZZ.  No numerical eigenvalues or search caps are used.
"""

import json
import sys

import sympy as sp


class Tree:
    def __init__(self):
        self.w = {"v1": 1}
        self.lam = {"v1": -2}
        self.edges = set()
        self.ops = []

    def neighbors(self, v):
        return [b if a == v else a for a, b in self.edges if v in (a, b)]

    def edge(self, a, b):
        return tuple(sorted((a, b)))

    def blowup(self, name, a, b=None):
        assert name not in self.w
        assert a in self.w
        self.w[name] = -1
        self.w[a] -= 1
        self.edges.add(self.edge(name, a))
        if b is None:
            self.lam[name] = self.lam[a] + 1
        else:
            assert self.edge(a, b) in self.edges
            self.edges.remove(self.edge(a, b))
            self.w[b] -= 1
            self.edges.add(self.edge(name, b))
            self.lam[name] = self.lam[a] + self.lam[b]
        self.ops.append(["blowup", name, a] + ([] if b is None else [b]))
        return name

    def blowdown(self, v):
        assert self.w[v] == -1
        nbrs = self.neighbors(v)
        assert len(nbrs) <= 2
        for a in nbrs:
            self.w[a] += 1
            self.edges.remove(self.edge(v, a))
        if len(nbrs) == 2:
            assert self.edge(*nbrs) not in self.edges
            self.edges.add(self.edge(*nbrs))
        del self.w[v]
        del self.lam[v]
        self.ops.append(["blowdown", v])

    def matrix(self, names=None):
        if names is None:
            names = list(self.w)
        index = {v: i for i, v in enumerate(names)}
        mat = sp.diag(*(self.w[v] for v in names))
        for a, b in self.edges:
            if a in index and b in index:
                mat[index[a], index[b]] = mat[index[b], index[a]] = 1
        return mat


def source_framework():
    t = Tree()
    # Printed page 5, Figure 4; printed page 6, Figures 5--7.
    t.blowup("v2", "v1")
    t.blowup("v3", "v2")
    t.blowup("v4", "v2", "v3")
    t.blowup("v5", "v2", "v4")
    t.blowup("v6", "v5")
    t.blowup("v7", "v5", "v6")
    t.blowup("v8", "v5", "v7")
    t.blowup("v9", "v1")
    t.blowup("v10", "v9")
    t.blowup("v11", "v10")
    t.blowup("v12", "v11")
    t.blowup("v13", "v11", "v12")
    t.blowup("v14", "v13", "v12")
    # Printed page 7, five families of branches preceding Figure 8.
    roots = [t.blowup(f"a{i}", "v8") for i in range(8)]
    for i in range(5):
        a = t.blowup(f"b{i}_1", "v8")
        t.blowup(f"b{i}_2", "v8", a)
        t.blowup(f"b{i}_3", a)
    for i in range(3):
        prev = "v8"
        branch = []
        for j in range(1, 6):
            prev = t.blowup(f"c{i}_{j}", prev)
            branch.append(prev)
        c6 = t.blowup(f"c{i}_6", branch[3], branch[4])
        c7 = t.blowup(f"c{i}_7", branch[3], c6)
        c8 = t.blowup(f"c{i}_8", c7)
        t.blowup(f"c{i}_9", c8)
    for i in range(8):
        a = t.blowup(f"d{i}_1", "v5")
        t.blowup(f"d{i}_2", a)
    for i in range(4):
        a = t.blowup(f"e{i}_1", "v5")
        t.blowup(f"e{i}_2", "v5", a)
        t.blowup(f"e{i}_3", a)
    t.blowup("f1", "v2", "v5")
    t.blowup("f2", "f1", "v5")
    t.blowdown("v1")
    t.blowdown("v9")
    # Figure 9's creation numbers, with Figure 14 as an independent table.
    prev = "v5"
    for i in range(1, 11):
        prev = t.blowup(f"h{i}", "v8", prev)
    t.blowup("h11", "h4", "h3")
    t.blowup("h12", "h2", "h1")
    t.blowup("h13", "h12", "h1")
    t.blowup("h14", "h1", "v5")
    t.blowup("h15", "h14", "v5")
    t.blowup("h16", "h15", "v5")
    return t, roots


def joint_configuration():
    t, roots = source_framework()
    old_names = list(t.w)
    finite = {"v14", "v12"}  # type 3 (lambda 5), type 4 (lambda 2)
    old_corners = [v for v in old_names if v not in finite]
    # An explicit integer certificate, discovered by a rational linear solve.
    # Verification below multiplies the displayed vector; it does not solve
    # for labels chosen to make an admissibility check succeed.
    pole = {
        "v2": 27, "v3": 3, "v4": 6, "v5": 9, "v6": 1, "v7": 2,
        "v8": 3, "v10": 45, "v11": 18, "v13": 9, "f1": 36, "f2": 45,
    }
    pole.update({f"a{i}": 2 for i in range(8)})
    for i in range(5):
        pole.update({f"b{i}_1": 3, f"b{i}_2": 6, f"b{i}_3": 3})
    for i in range(3):
        pole.update({f"c{i}_{j}": z for j, z in enumerate(
            (3, 3, 3, 3, 3, 6, 9, 9, 9), 1)})
    for i in range(8):
        pole.update({f"d{i}_1": 9, f"d{i}_2": 9})
    for i in range(4):
        pole.update({f"e{i}_1": 9, f"e{i}_2": 18, f"e{i}_3": 9})
    pole.update({f"h{i}": z for i, z in enumerate(
        (12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 39, 27, 39, 21, 30, 39), 1)})
    assert set(pole) == set(old_corners)
    assert t.matrix(old_corners) * sp.Matrix([pole[v] for v in old_corners]) == sp.Matrix(
        [int(v in roots) for v in old_corners])
    assert all(pole[v] == 2 for v in roots)
    assert pole["v13"] == 9
    m = {v: pole.get(v, 0) for v in old_names}
    n = m.copy()
    roles = {v: "C" for v in old_corners}
    roles.update({"v14": "Dd", "v12": "VF"})
    # Two chains of length two, at distinct smooth points of each a_i.
    for i, root in enumerate(roots):
        p = t.blowup(f"p{i}_1", root)
        ps = t.blowup(f"p{i}_2", p)
        q = t.blowup(f"q{i}_1", root)
        qs = t.blowup(f"q{i}_2", q)
        m.update({p: 1, ps: 0, q: 2, qs: 2})
        n.update({p: 2, ps: 2, q: 1, qs: 0})
        roles.update({p: "C", ps: "Ps", q: "C", qs: "Qs"})
    names = list(t.w)
    return dict(
        source="Borisov 2020 First Framework; explicit joint-tail construction",
        mu=16,
        vertices=[dict(name=v, role=roles[v], w=t.w[v], lam=t.lam[v],
                       m=m[v], n=n[v]) for v in names],
        edges=[list(edge) for edge in sorted(t.edges)],
        operations=t.ops,
    )


def summary(data):
    vs = data["vertices"]
    names = [v["name"] for v in vs]
    ix = {v: i for i, v in enumerate(names)}
    mat = sp.diag(*(v["w"] for v in vs))
    for a, b in data["edges"]:
        mat[ix[a], ix[b]] = mat[ix[b], ix[a]] = 1
    a = sp.Matrix([v["m"] for v in vs])
    b = sp.Matrix([v["n"] for v in vs])
    k = sp.Matrix([v["lam"] - 1 for v in vs])
    print("vertices", len(vs), "edges", len(data["edges"]))
    print("roles", {r: sum(v["role"] == r for v in vs)
                    for r in ("C", "Ps", "Qs", "Dd", "VF")})
    print("det", mat.det(method="domain-ge"))
    print("A2", (a.T * mat * a)[0], "B2", (b.T * mat * b)[0],
          "AB", (a.T * mat * b)[0])
    print("K2", (k.T * mat * k)[0], "10-r", 10 - len(vs))
    print("KA", (k.T * mat * a)[0], "KB", (k.T * mat * b)[0])
    print("adjunction", mat * k == sp.Matrix([-2 - v["w"] for v in vs]))
    print("corner-resonance", all(v["lam"] + v["m"] + v["n"] >= 0
                                   for v in vs if v["role"] == "C"))
    print("D-data", [v for v in vs if v["role"] in ("Dd", "VF")])
    print("pole-table", [(v["name"], v["m"]) for v in vs
                         if v["role"] == "C" and v["m"] == v["n"]])


if __name__ == "__main__":
    candidate = joint_configuration()
    if "--json" in sys.argv:
        print(json.dumps(candidate, indent=2, sort_keys=True))
    else:
        summary(candidate)

#!/usr/bin/env python3
"""Independent exact audit of the CI-04d degree-99 reduction.

The checker does not import the author continuation or the earlier review
oracle.  It reconstructs the blowup operation list, strict-component classes,
the two contracted pullbacks, and the point multiplicities over Q/Z.
"""

from fractions import Fraction
from copy import deepcopy


def edge(a, b):
    if a == b:
        raise AssertionError("loop")
    return tuple(sorted((a, b)))


class Surface:
    def __init__(self):
        self.vertices = {"v1"}
        self.edges = set()
        self.ops = []

    def blowup(self, name, a, b=None):
        if name in self.vertices or a not in self.vertices:
            raise AssertionError("invalid blowup parent")
        self.vertices.add(name)
        self.edges.add(edge(name, a))
        if b is not None:
            old = edge(a, b)
            if old not in self.edges:
                raise AssertionError("node parent is not an edge")
            self.edges.remove(old)
            self.edges.add(edge(name, b))
        self.ops.append(("blowup", name, a) if b is None else
                        ("blowup", name, a, b))


def operation_ledger():
    """141 blowups, retaining v1 and v9 rather than applying contractions."""
    s = Surface()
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
    for i in range(8):
        s.blowup("a%d" % i, "v8")
    for i in range(5):
        a = "b%d_1" % i
        s.blowup(a, "v8")
        s.blowup("b%d_2" % i, "v8", a)
        s.blowup("b%d_3" % i, a)
    for i in range(3):
        chain = []
        for j in range(1, 6):
            name = "c%d_%d" % (i, j)
            s.blowup(name, "v8" if j == 1 else chain[-1])
            chain.append(name)
        s.blowup("c%d_6" % i, chain[3], chain[4])
        s.blowup("c%d_7" % i, chain[3], "c%d_6" % i)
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
    for i in range(8):
        root = "a%d" % i
        s.blowup("p%d_1" % i, root)
        s.blowup("p%d_2" % i, "p%d_1" % i)
        s.blowup("q%d_1" % i, root)
        s.blowup("q%d_2" % i, "q%d_1" % i)
    if len(s.ops) != 141:
        raise AssertionError("operation count")
    return s


def strict_classes(ops):
    """Strict component classes in the diagonal basis H,E_j^*."""
    classes = {"v1": {"H": 1}}
    for _, name, *parents in ops:
        if name in classes or any(p not in classes for p in parents):
            raise AssertionError("non-predecessor operation")
        for p in parents:
            classes[p][name] = classes[p].get(name, 0) - 1
        classes[name] = {name: 1}
    return classes


def add_vertex(table, name, value):
    if name in table:
        raise AssertionError("duplicate coefficient")
    table[name] = value


def coefficient_tables(classes):
    """The two 140-row boundary coefficient tables from the displayed data."""
    base = {
        "v2": 27, "v3": 3, "v4": 6, "v5": 9, "v6": 1, "v7": 2,
        "v8": 3, "v10": 45, "v11": 18, "v13": 9, "f1": 36, "f2": 45,
    }
    h = (12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 39, 27, 39, 21, 30, 39)
    for i, t in enumerate(h, 1):
        base["h%d" % i] = t
    for i in range(8):
        base["a%d" % i] = 2
    for i in range(5):
        for j, t in enumerate((3, 6, 3), 1):
            base["b%d_%d" % (i, j)] = t
    for i in range(3):
        for j, t in enumerate((3, 3, 3, 3, 3, 6, 9, 9, 9), 1):
            base["c%d_%d" % (i, j)] = t
    for i in range(8):
        base["d%d_1" % i] = base["d%d_2" % i] = 9
    for i in range(4):
        for j, t in enumerate((9, 18, 9), 1):
            base["e%d_%d" % (i, j)] = t

    m = dict(base)
    n = dict(base)
    for i in range(8):
        m["p%d_1" % i], m["p%d_2" % i] = 1, 0
        n["p%d_1" % i], n["p%d_2" % i] = 2, 2
        m["q%d_1" % i], m["q%d_2" % i] = 2, 2
        n["q%d_1" % i], n["q%d_2" % i] = 1, 0
    m["v12"] = m["v14"] = 0
    n["v12"] = n["v14"] = 0
    for c in (m, n):
        c["v9"] = c["v2"] + c["v10"]
        c["v1"] = 2 * c["v2"] + c["v10"]
        if set(c) != set(classes):
            raise AssertionError("coefficient table does not cover ledger")
    return m, n


def aggregate(coefficients, classes):
    result = {}
    for name, coeff in coefficients.items():
        for basis, value in classes[name].items():
            result[basis] = result.get(basis, 0) + coeff * value
    return {k: v for k, v in result.items() if v}


def pairing(left, right):
    return left.get("H", 0) * right.get("H", 0) - sum(
        value * right.get(basis, 0)
        for basis, value in left.items() if basis != "H")


def canonical(ops):
    return {"H": -3, **{op[1]: 1 for op in ops}}


def multiplicities(coefficients, ops):
    return {new: sum(coefficients[p] for p in parents) - coefficients[new]
            for _, new, *parents in ops}


def expected(degree, beta):
    return {"H": degree, **{name: -b for name, b in beta.items() if b}}


def check(name, condition, failures):
    print(("PASS " if condition else "FAIL ") + name)
    if not condition:
        failures.append(name)


def audit():
    failures = []
    s = operation_ledger()
    classes = strict_classes(s.ops)
    k = canonical(s.ops)
    m, n = coefficient_tables(classes)
    classes_by_key = {"m": aggregate(m, classes), "n": aggregate(n, classes)}
    betas = {key: multiplicities(c, s.ops) for key, c in (("m", m), ("n", n))}

    check("141 blowups and 142 vertices before contractions", len(s.ops) == 141 and len(s.vertices) == 142, failures)
    check("contraction pullback coefficients", (m["v1"], m["v9"], n["v1"], n["v9"]) == (99, 72, 99, 72), failures)
    for key in ("m", "n"):
        F = classes_by_key[key]
        check(key + ": orthogonal to v1 and v9", pairing(F, classes["v1"]) == 0 and pairing(F, classes["v9"]) == 0, failures)
        check(key + ": strict and multiplicity reconstructions agree",
              F == expected(99, betas[key]), failures)
        positive = {p: b for p, b in betas[key].items() if b > 0}
        check(key + ": 37 positive base points", len(positive) == 37, failures)
        check(key + ": nonnegative multiplicities", all(b >= 0 for b in betas[key].values()), failures)
        check(key + ": sum beta and beta square", (sum(positive.values()), sum(b*b for b in positive.values())) == (309, 9801), failures)
        check(key + ": square and canonical degree", (pairing(F, F), pairing(k, F)) == (0, 12), failures)

    check("mixed intersection 16", pairing(classes_by_key["m"], classes_by_key["n"]) == 16, failures)

    common_coeff = {name: max(m[name], n[name]) for name in classes}
    common_class = aggregate(common_coeff, classes)
    common_beta = multiplicities(common_coeff, s.ops)
    check("common divisor is effective", all(value >= 0 for value in common_coeff.values()), failures)
    check("common divisor descends through v1 and v9",
          pairing(common_class, classes["v1"]) == 0 and
          pairing(common_class, classes["v9"]) == 0, failures)
    check("common divisor has 21 positive plane points", sum(b > 0 for b in common_beta.values()) == 21, failures)
    check("common divisor has no tail conditions", all(common_beta[name] == 0 for name in common_beta if name.startswith(("p", "q"))), failures)
    check("common square/canonical/mixed", (pairing(common_class, common_class), pairing(k, common_class),
          pairing(common_class, classes_by_key["m"]), pairing(common_class, classes_by_key["n"])) == (16, -4, 16, 16), failures)
    for key in ("m", "n"):
        difference = {name: betas[key][name] - common_beta[name] for name in common_beta}
        check(key + ": sixteen simple tail conditions", sum(x != 0 for x in difference.values()) == 16 and set(difference.values()) == {0, 1}, failures)
        expected_difference = {name: 1 for name in difference if name.startswith(("p", "q")) and
                              ((key == "m" and name.startswith("p")) or
                               (key == "n" and name.startswith("q")))}
        check(key + ": class equals T0 pullback minus its own tails",
              {basis: common_class.get(basis, 0) - classes_by_key[key].get(basis, 0)
               for basis in set(common_class) | set(classes_by_key[key]) if
               common_class.get(basis, 0) != classes_by_key[key].get(basis, 0)} == expected_difference,
              failures)

    # The first 109 operations end at h16, before the 32 joint-tail blowups.
    prefix = s.ops[:109]
    check("pre-tail ledger has 109 blowups", len(prefix) == 109, failures)
    prefix_classes = strict_classes(prefix)
    prefix_coeff = {name: common_coeff[name] for name in prefix_classes}
    common_pre = aggregate(prefix_coeff, prefix_classes)
    check("common class is pullback of pre-tail T0", common_pre == common_class, failures)
    check("T0 square and canonical intersection", (pairing(common_pre, common_pre), pairing(k, common_pre)) == (16, -4), failures)
    # Pairings with every strict boundary component in the pre-tail surface.
    expected_boundary = {name: (9 if name == "v14" else 1 if name.startswith("a") else 0)
                         for name in prefix_classes}
    check("T0 boundary intersections", all(pairing(common_pre, prefix_classes[name]) == value
          for name, value in expected_boundary.items()), failures)
    check("T0 Riemann-Roch Euler characteristic", 1 + (16 - (-4)) // 2 == 11, failures)

    essential = {name for name, b in betas["m"].items() if b or betas["n"][name]}
    predecessors = set(essential) | {"v1"}
    changed = True
    while changed:
        changed = False
        for _, name, *parents in s.ops:
            if name in predecessors:
                before = len(predecessors)
                predecessors.update(parents)
                changed |= len(predecessors) != before
    essential_ops = [op for op in s.ops if op[1] in essential]
    smooth_essential = sum(len(op) == 3 for op in essential_ops)
    node_essential = sum(len(op) == 4 for op in essential_ops)
    smooth_all = sum(len(op) == 3 for op in s.ops)
    check("essential points predecessor-closed", predecessors == essential | {"v1"}, failures)
    check("53 essential and 88 pullback-only blowups", (len(essential_ops), len(s.ops)-len(essential_ops)) == (53, 88), failures)
    check("47 essential smooth slots and 6 prescribed nodes", (smooth_essential, node_essential) == (47, 6), failures)
    check("102 smooth slots in full ledger", smooth_all == 102, failures)

    check("5050 degree-99 coefficients", 99 * 100 // 2 == 4950 and 101 * 100 // 2 == 5050, failures)
    check("5055 nominal conditions", sum(b*(b+1)//2 for b in betas["m"].values()) == 5055, failures)
    check("common virtual dimension 11", 5050 - sum(b*(b+1)//2 for b in common_beta.values()) == 11, failures)

    # Controls: a line pencil, and mutations of the contraction/multiplicity data.
    small_ops = [("blowup", "e1", "v1")]
    small_classes = strict_classes(small_ops)
    line = aggregate({"v1": 1, "e1": 0}, small_classes)
    small_k = canonical(small_ops)
    check("positive line-pencil control", line == {"H": 1, "e1": -1} and pairing(line, line) == 0 and pairing(small_k, line) == -2, failures)
    bad = dict(m)
    bad["v9"] += 1
    bad_class = aggregate(bad, classes)
    check("wrong restored coefficient mutation", pairing(bad_class, classes["v1"]) != 0 or pairing(bad_class, classes["v9"]) != 0, failures)
    bad_beta = dict(betas["m"])
    bad_beta["p0_2"] = 0
    bad_class = expected(99, bad_beta)
    check("omitted tail condition mutation", pairing(bad_class, bad_class) != 0, failures)
    bad_beta = dict(betas["m"])
    bad_beta["v4"] = m["v2"] - m["v4"]
    check("node-as-smooth mutation", expected(99, bad_beta) != classes_by_key["m"], failures)

    print("METRICS", {"F_square": pairing(classes_by_key["m"], classes_by_key["m"]),
                       "K_F": pairing(k, classes_by_key["m"]),
                       "mixed": pairing(classes_by_key["m"], classes_by_key["n"]),
                       "T_square": pairing(common_class, common_class),
                       "T_K": pairing(k, common_class),
                       "essential": len(essential), "smooth_essential": smooth_essential,
                       "nodes": node_essential, "smooth_all": smooth_all})
    print("FAILS", len(failures), failures)
    return failures


if __name__ == "__main__":
    raise SystemExit(bool(audit()))

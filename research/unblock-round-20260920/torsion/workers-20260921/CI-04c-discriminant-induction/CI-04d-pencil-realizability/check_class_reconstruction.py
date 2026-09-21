#!/usr/bin/env python3
"""Exact CI-04d class calculation; no unspecified point is instantiated.

Uses the frozen, independently reviewed CI-04c table/operation ledger as
input. All new arithmetic is integral. This is author validation, not an
independent review of this continuation or a polynomial-pencil solver.
"""

from collections import defaultdict
from hashlib import sha256
import importlib.util
from pathlib import Path
import sys


sys.dont_write_bytecode = True
INPUT = Path(__file__).resolve().parents[1] / "review-luna-20260922/independent_oracle.py"
INPUT_SHA256 = "67a49753574c3e71426d68a34fc447fa0ad5895fa39003a938b6d4c78806eb9d"


def load_input():
    actual = sha256(INPUT.read_bytes()).hexdigest()
    if actual != INPUT_SHA256:
        raise RuntimeError("Reviewed input changed: " + actual)
    spec = importlib.util.spec_from_file_location("ci04c_reviewed_input", INPUT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def strict_classes(operations):
    """Retain the two contracted curves; track every class in H,E_j^*."""
    result = {"v1": {"H": 1}}
    for op in operations:
        if op[0] != "blowup":
            continue
        _, new, *parents = op
        if new in result or any(p not in result for p in parents):
            raise ValueError("Invalid predecessor")
        for p in parents:
            result[p][new] = result[p].get(new, 0) - 1
        result[new] = {new: 1}
    return result


def aggregate(coefficients, strict):
    result = defaultdict(int)
    for name, coefficient in coefficients.items():
        for basis, value in strict[name].items():
            result[basis] += coefficient * value
    return {basis: value for basis, value in result.items() if value}


def pairing(left, right):
    return left.get("H", 0) * right.get("H", 0) - sum(
        value * right.get(basis, 0)
        for basis, value in left.items() if basis != "H"
    )


def multiplicities(coefficients, operations):
    return {
        op[1]: sum(coefficients[p] for p in op[2:]) - coefficients[op[1]]
        for op in operations if op[0] == "blowup"
    }


def expected_vector(degree, mults):
    return {"H": degree, **{name: -b for name, b in mults.items() if b}}


def canonical(operations):
    return {"H": -3, **{op[1]: 1 for op in operations if op[0] == "blowup"}}


def main():
    frozen = load_input()
    data = frozen.certificate()
    operations = frozen.operation_ledger().log
    strict = strict_classes(operations)
    k = canonical(operations)
    failures = []

    def check(name, condition):
        print(("PASS " if condition else "FAIL ") + name)
        if not condition:
            failures.append(name)

    classes, coefficients, mults = {}, {}, {}
    for key in ("m", "n"):
        c = {name: vertex[key] for name, vertex in data["vertices"].items()}
        c["v9"] = c["v2"] + c["v10"]
        c["v1"] = 2 * c["v2"] + c["v10"]
        coefficients[key] = c
        classes[key] = aggregate(c, strict)
        mults[key] = multiplicities(c, operations)
        check(key + ": actual pullback over both contractions",
              pairing(classes[key], strict["v1"]) == 0
              and pairing(classes[key], strict["v9"]) == 0)
        check(key + ": restored coefficients", (c["v1"], c["v9"]) == (99, 72))
        check(key + ": two class reconstructions agree",
              classes[key] == expected_vector(99, mults[key]))
        positive = {p: b for p, b in mults[key].items() if b}
        check(key + ": nonnegative multiplicities", all(b >= 0 for b in mults[key].values()))
        check(key + ": 37 positive points", len(positive) == 37)
        check(key + ": sum and squares", (sum(positive.values()), sum(b*b for b in positive.values())) == (309, 9801))
        check(key + ": square and canonical degree",
              (pairing(classes[key], classes[key]), pairing(k, classes[key])) == (0, 12))
        print(key + " positive multiplicities", positive)
    check("mixed intersection 16", pairing(classes["m"], classes["n"]) == 16)

    common = {name: max(coefficients["m"][name], coefficients["n"][name])
              for name in strict}
    common_class = aggregate(common, strict)
    common_mult = multiplicities(common, operations)
    check("common class: no tail multiplicities",
          all(b == 0 for name, b in common_mult.items() if name.startswith(("p", "q"))))
    check("common class: 21 positive points", sum(b > 0 for b in common_mult.values()) == 21)
    check("common class: square, canonical, mixed",
          (pairing(common_class, common_class), pairing(k, common_class),
           pairing(common_class, classes["m"]), pairing(common_class, classes["n"])) == (16, -4, 16, 16))
    check("common class: boundary intersections",
          all(pairing(common_class, strict[name]) ==
              (9 if name == "v14" else 1 if name.startswith("a") else 0)
              for name in strict))
    for key in ("m", "n"):
        difference = {name: mults[key][name]-common_mult[name] for name in common_mult}
        check(key + ": exactly sixteen simple added conditions",
              sum(b != 0 for b in difference.values()) == 16
              and set(difference.values()) == {0, 1})

    essential = {name for name in mults["m"] if mults["m"][name] or mults["n"][name]}
    with_predecessors = essential | {"v1"}
    for op in reversed(operations):
        if op[0] == "blowup" and op[1] in with_predecessors:
            with_predecessors.update(op[2:])
    check("essential cluster is predecessor-closed", with_predecessors == essential | {"v1"})
    essential_ops = [op for op in operations if op[0] == "blowup" and op[1] in essential]
    all_blowups = [op for op in operations if op[0] == "blowup"]
    check("53 essential / 88 pullback-only points", (len(essential_ops), len(all_blowups)-len(essential_ops)) == (53, 88))
    check("47 free / 6 prescribed-node essential points",
          (sum(len(op) == 3 for op in essential_ops), sum(len(op) == 4 for op in essential_ops)) == (47, 6))
    check("102 free in full ledger", sum(len(op) == 3 for op in all_blowups) == 102)
    print("essential smooth centres", [op[1:] for op in essential_ops if len(op) == 3])
    check("5050 variables / 5055 nominal conditions", 101*100//2 == 5050 and sum(b*(b+1)//2 for b in mults["m"].values()) == 5055)
    check("common virtual dimension 11", 5050 - sum(b*(b+1)//2 for b in common_mult.values()) == 11)

    # Positive geometric oracle: the pencil of lines Y-alpha X=cZ.
    # Blowing up [1:alpha:0] once resolves it, with class H-E.
    small_ops = [("blowup", "e1", "v1")]
    small_strict = strict_classes(small_ops)
    small = aggregate({"v1": 1, "e1": 0}, small_strict)
    check("positive line-pencil class", small == {"H": 1, "e1": -1}
          and pairing(small, small) == 0 and pairing(canonical(small_ops), small) == -2)
    alpha, beta = 3, 4
    leading = lambda slope: slope - alpha  # (Y-alpha X)(1,slope,0)
    check("marked-centre positive polynomial test", leading(alpha) == 0)
    check("wrong-centre negative polynomial test", leading(beta) != 0)

    bad = dict(coefficients["m"])
    bad["v9"] += 1
    bad_class = aggregate(bad, strict)
    check("mutation: wrong restored coefficient rejected",
          pairing(bad_class, strict["v1"]) != 0
          or pairing(bad_class, strict["v9"]) != 0)
    bad_mult = dict(mults["m"])
    bad_mult["p0_2"] = 0
    bad_class = expected_vector(99, bad_mult)
    check("mutation: omitted tail condition rejected", pairing(bad_class, bad_class) != 0)
    bad_mult = dict(mults["m"])
    bad_mult["v4"] = coefficients["m"]["v2"]-coefficients["m"]["v4"]
    check("mutation: node treated as smooth rejected",
          expected_vector(99, bad_mult) != classes["m"])
    print("Python", sys.version.split()[0])
    print("input SHA256", INPUT_SHA256)
    print("script SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
    print("FAILS", len(failures), failures)
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()

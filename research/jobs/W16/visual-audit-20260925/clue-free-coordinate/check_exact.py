#!/usr/bin/env python3
"""Exact Q-polynomial audit of the frozen free-coordinate clue."""
import ast
import hashlib
import json
import pathlib
import re
import sys
from fractions import Fraction

sys.setrecursionlimit(10000)
HERE = pathlib.Path(__file__).resolve().parent
FREEZE = json.loads((HERE / "freeze.json").read_text())
MANIFEST_PATH = (HERE / FREEZE["source_manifest"]).resolve()
MANIFEST = json.loads(MANIFEST_PATH.read_text())
assert hashlib.sha256(MANIFEST_PATH.read_bytes()).hexdigest() == FREEZE["source_manifest_sha256"]
MANIFEST_ROWS = {row["path"]: row for row in MANIFEST["sources"]}
FILES = {}
for rec in FREEZE["sources"]:
    data = (HERE / rec["frozen_copy"]).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    row = MANIFEST_ROWS[rec["source_path"]]
    assert len(data) == rec["bytes"] == row["bytes"]
    assert digest == rec["sha256"] == row["sha256"]
    assert rec["raw_manifest_path"] == row["raw"]
    FILES[pathlib.PurePosixPath(rec["source_path"]).name] = data

# A polynomial is a dict: sorted tuple of (variable, exponent) -> Fraction.
def add(a, b, sign=1):
    out = dict(a)
    for mon, coeff in b.items():
        out[mon] = out.get(mon, Fraction(0)) + sign * coeff
    return {mon: coeff for mon, coeff in out.items() if coeff}


def mul(a, b):
    out = {}
    for mon_a, coeff_a in a.items():
        for mon_b, coeff_b in b.items():
            exponents = dict(mon_a)
            for variable, exponent in mon_b:
                exponents[variable] = exponents.get(variable, 0) + exponent
            mon = tuple(sorted((v, e) for v, e in exponents.items() if e))
            out[mon] = out.get(mon, Fraction(0)) + coeff_a * coeff_b
    return {mon: coeff for mon, coeff in out.items() if coeff}


def power(poly, exponent):
    out = {(): Fraction(1)}
    while exponent:
        if exponent & 1:
            out = mul(out, poly)
        exponent //= 2
        if exponent:
            poly = mul(poly, poly)
    return out


def evaluate(node):
    if isinstance(node, ast.Expression):
        return evaluate(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, int):
        return {(): Fraction(node.value)} if node.value else {}
    if isinstance(node, ast.Name):
        return {((node.id, 1),): Fraction(1)}
    if isinstance(node, ast.UnaryOp):
        poly = evaluate(node.operand)
        if isinstance(node.op, ast.UAdd):
            return poly
        if isinstance(node.op, ast.USub):
            return {mon: -coeff for mon, coeff in poly.items()}
    if isinstance(node, ast.BinOp):
        left, right = evaluate(node.left), evaluate(node.right)
        if isinstance(node.op, ast.Add):
            return add(left, right)
        if isinstance(node.op, ast.Sub):
            return add(left, right, -1)
        if isinstance(node.op, ast.Mult):
            return mul(left, right)
        if isinstance(node.op, ast.Div):
            if len(right) != 1 or () not in right or not right[()]:
                raise ValueError("division is only supported by nonzero rational constants")
            return {mon: coeff / right[()] for mon, coeff in left.items()}
        if isinstance(node.op, ast.Pow):
            if len(right) != 1 or () not in right or right[()] < 0 or right[()].denominator != 1:
                raise ValueError("only nonnegative integer powers are supported")
            return power(left, int(right[()]))
    raise ValueError(f"unsupported syntax: {ast.dump(node)}")


def parse_poly(expression):
    return evaluate(ast.parse(expression.replace("^", "**"), mode="eval"))


def x_coefficient(poly, variable, degree):
    out = {}
    for mon, coeff in poly.items():
        exponents = dict(mon)
        found = exponents.pop(variable, 0)
        if found == degree:
            key = tuple(sorted(exponents.items()))
            out[key] = out.get(key, Fraction(0)) + coeff
    return {mon: coeff for mon, coeff in out.items() if coeff}


def x_degree(poly, variable):
    return max((dict(mon).get(variable, 0) for mon in poly), default=-1)


base = pathlib.Path("sources")
singular = FILES["unsaturated_radical_quotient.sing"].decode()
quotient = json.loads(FILES["radical_quotient.json"])
elimination = json.loads(FILES["unit_elimination.json"])
match = re.search(r"ring\s+R\s*=\s*0,\((.*?)\),dp;", singular, re.S)
assert match, "could not parse 50-variable ring declaration"
variables = match.group(1).split(",")
ideal_match = re.search(r"ideal\s+I\s*=\s*(.*?);", singular, re.S)
assert ideal_match, "could not parse I generator block"
rows = [row.strip() for row in ideal_match.group(1).split(",")]
assert len(variables) == quotient["remaining_variables"] == 50
assert len(rows) == quotient["remaining_generators"] == 177
assert quotient["input_generators_including_rabinowitsch"] == 178
assert quotient["removed_rabinowitsch_row_1based"] == 178
assert "b0_0" in variables
row_polys = [parse_poly(row) for row in rows]
for poly in row_polys:
    used = {variable for mon in poly for variable, exponent in mon if exponent}
    assert used <= set(variables)
    assert "b0_0" not in used

assert elimination["eliminated_rows_1based"] == {"gamma": 74, "kappa": 92}
assert elimination["unit_coefficients"] == {"gamma": -1, "kappa": -1}
gamma = parse_poly(elimination["gamma_expression"])
kappa = parse_poly(elimination["kappa_expression"])
gamma0 = x_coefficient(gamma, "b0_0", 0)
gamma1 = x_coefficient(gamma, "b0_0", 1)
assert x_degree(gamma, "b0_0") == 1
assert gamma1 == {(): Fraction(2)}
assert x_degree(kappa, "b0_0") <= 0
kappa_variables = {variable for mon in kappa for variable, exponent in mon if exponent}
assert len(kappa_variables) == 9

F = parse_poly(quotient["gamma_kappa_image"])
assert F == mul(gamma, kappa)
assert x_degree(F, "b0_0") == 1
assert x_coefficient(F, "b0_0", 1) == mul(gamma1, kappa)
assert x_coefficient(F, "b0_0", 0) == mul(gamma0, kappa)

print("HASHES_PASS=4/4")
print(f"RING_VARIABLES={len(variables)}; GENERATORS={len(rows)}; b0_0_absent=177/177")
print("GAMMA=2*b0_0+gamma0; LEADING_COEFFICIENT=2 in Q^*")
print(f"KAPPA_VARIABLES={len(kappa_variables)}; KAPPA_HAS_b0_0=false")
print(f"F_EQUALS_GAMMA_TIMES_KAPPA=true; F_TERMS={len(F)}; [b0_0]F=2*kappa")

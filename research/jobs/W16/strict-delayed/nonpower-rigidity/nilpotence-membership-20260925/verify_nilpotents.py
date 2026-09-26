#!/usr/bin/env python3
"""Verify the exact nilpotent-coordinate relations in the 59-variable quotient."""
import hashlib
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "unsaturated_linear_quotient.sing"
EXPECTED_SHA256 = "d36388ad625504f18c40c673b6348b7a8eb963ffeb08cbcb4864acc940f225fe"
raw = SOURCE.read_bytes()
digest = hashlib.sha256(raw).hexdigest()
if digest != EXPECTED_SHA256:
    raise SystemExit(f"linear quotient hash mismatch: {digest}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
local = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
rows = [line.rstrip(",;").strip() for line in lines[begin:]]
rows = [row for row in rows if row]
expressions = [sp.sympify(row.replace("^", "**"), locals=local) for row in rows]
c, b3, b4, b5, b11, x, y, b4_11 = [local[name] for name in
    ("b5_13", "b5_3", "b5_4", "b5_5", "b5_11", "b5_12", "b4_12", "b4_11")]
expected = {
    79: -c**2/3,
    81: 2*y-sp.Rational(2,3)*b11*c-x**2/3,
    97: -sp.Rational(2,3)*b3*b5-b4**2/3,
    99: -b3**2/3,
    122: 2*b4_11*c-sp.Rational(8,3)*y*x-sp.Rational(8,3)*y*c-6*c**2,
}
for number, expression in expected.items():
    if sp.expand(expressions[number-1]-expression) != 0:
        raise SystemExit(f"source quotient row {number} changed")

def check(generators, target, variables):
    basis = sp.groebner(generators, *variables, domain=sp.QQ, order="lex")
    return basis.reduce(target)[1] == 0

variables = [b4_11, b11, y, x, c]
checks = {
    "b5_13^2": check([expressions[78]], c**2, variables),
    "b5_3^2": check([expressions[98]], b3**2, variables+[b3]),
    "b5_4^4": check([expressions[96], expressions[98]], b4**4,
                     variables+[b3,b4,b5]),
    "b5_12^3_mod_b5_13": check([expressions[80], expressions[121], c], x**3, variables),
    "b5_12^6": check([expressions[78], expressions[80], expressions[121]], x**6, variables),
}
if not all(checks.values()):
    raise SystemExit(f"nilpotence check failed: {checks}")
print("NILPOTENCE_CHECK=PASS")
print("coordinate_exponents=2,2,4,6")
print("coordinate_ideal_power=11")

#!/usr/bin/env python3
"""Quotient by four exact nilpotent coordinates and run rational modStd."""
import hashlib
import json
import re
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "linear_quotient_modstd.sing"
EXPECTED_SHA256 = "97faa879cdbb93a2b4f849bce43a76b131bc42dd6da4b1115a19fe484421121a"
NILPOTENT_EXPONENTS = {"b5_13": 2, "b5_3": 2, "b5_4": 4, "b5_12": 6}
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"linear quotient hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
local = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "modstd.lib";'))
rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
expressions = [sp.sympify(line.replace("^", "**"), locals=local) for line in rows]
# These are exact rows of the 60-variable linear quotient, before this script
# sets any coordinate to zero. Pin both the row locations and the identities
# used in the nilpotent-ideal argument.
c, b3, b4, b5, b11, x, y, b4_11 = [local[name] for name in
    ("b5_13", "b5_3", "b5_4", "b5_5", "b5_11", "b5_12", "b4_12", "b4_11")]
expected_rows = {
    79: -c**2 / 3,
    81: 2*y - sp.Rational(2, 3)*b11*c - x**2 / 3,
    97: -sp.Rational(2, 3)*b3*b5 - b4**2 / 3,
    99: -b3**2 / 3,
    122: 2*b4_11*c - sp.Rational(8, 3)*y*x - sp.Rational(8, 3)*y*c - 6*c**2,
}
for row_number, expected in expected_rows.items():
    if sp.expand(expressions[row_number - 1] - expected) != 0:
        raise SystemExit(f"nilpotence source row {row_number} changed")

def assert_ideal_membership(generators, target, variables, label):
    basis = sp.groebner(generators, *variables, domain=sp.QQ, order="lex")
    remainder = basis.reduce(target)[1]
    if remainder != 0:
        raise SystemExit(f"exact nilpotence check failed for {label}: {remainder}")

vars_xy = [b4_11, b11, y, x, c]
assert_ideal_membership([expressions[78]], c**2, vars_xy, "b5_13^2")
assert_ideal_membership([expressions[98]], b3**2, vars_xy + [b3], "b5_3^2")
assert_ideal_membership([expressions[96], expressions[98]], b4**4,
                         vars_xy + [b3, b4, b5], "b5_4^4")
assert_ideal_membership([expressions[80], expressions[121], c], x**3,
                         vars_xy, "b5_12^3 modulo b5_13")
assert_ideal_membership([expressions[78], expressions[80], expressions[121]], x**6,
                         vars_xy, "b5_12^6")
subs = {local[name]: 0 for name in NILPOTENT_EXPONENTS}
free_names = [name for name in names if name not in NILPOTENT_EXPONENTS]
reduced, seen = [], set()
for expr in expressions:
    expr = sp.expand(expr.subs(subs))
    if expr == 0:
        continue
    key = min(sp.srepr(expr), sp.srepr(-expr))
    if key not in seen:
        seen.add(key)
        reduced.append(expr)

def singular_poly(expr):
    poly = sp.Poly(sp.expand(expr), *(local[name] for name in free_names))
    out = ""
    for monomial, coefficient in poly.terms():
        coefficient = sp.Rational(coefficient)
        factors = [name if exponent == 1 else f"{name}^{exponent}"
                   for name, exponent in zip(free_names, monomial) if exponent]
        magnitude = abs(coefficient)
        term = str(magnitude) if magnitude != 1 or not factors else ""
        if factors:
            term += ("*" if term else "") + "*".join(factors)
        out += (("-" if coefficient < 0 else "+") if out else ("-" if coefficient < 0 else "")) + term
    return out or "0"

sing = [f"ring R=0,({','.join(free_names)}),dp;", "ideal I="]
sing += ["  " + singular_poly(expr) + ("," if i+1 < len(reduced) else ";")
         for i, expr in enumerate(reduced)]
sing += ['LIB "modstd.lib";', "option(redSB);", "ideal G=modStd(I,1);",
         'print("GB_SIZE="+string(size(G)));',
         'print("UNIT="+string(reduce(1,G)==0));',
         "int unitIndex=0;",
         "for(int j=1;j<=size(G);j++){if(G[j]==1){unitIndex=j;break;}}",
         "if(unitIndex>0){", "  matrix L=lift(I,G);", "  poly C=0;",
         "  for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,unitIndex];}",
         '  print("CERT_CHECK="+string(C==1));',
         '  write("research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/nilpotent-quotient-certificate.txt",C);',
         "}", "quit;"]
(OUT / "nilpotent_quotient_modstd.sing").write_text("\n".join(sing) + "\n")
metadata = {
    "source_sha256": source_hash,
    "row_numbering": "1-based rows in the 60-variable linear quotient, before nilpotent coordinates are set to zero",
    "variables_set_to_zero": NILPOTENT_EXPONENTS,
    "reduced_variables": len(free_names),
    "reduced_equations": len(reduced),
    "nilpotence_argument": [
        "Exact Groebner remainder checks: rows 79, 99, and (97,99) contain b5_13^2, b5_3^2, and b5_4^4, respectively.",
        "With c=b5_13, x=b5_12, y=b4_12, exact rows 81 and 122 give x^3 in (c); rows 79,81,122 contain x^6.",
        "Thus N=(b5_13,b5_3,b5_4,b5_12) is nilpotent modulo the full ideal (N^11=0). Setting N=0 preserves its complex zero set. If the quotient ideal is the unit ideal, then the full Rabinowitsch ideal is also unit.",
    ],
}
(OUT / "nilpotent_reduction.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(f"variables_before={len(names)} variables_after={len(free_names)}")
print(f"equations_before={len(expressions)} equations_after={len(reduced)}")
print("nilpotent exponent sum=11")
print("wrote", OUT / "nilpotent_quotient_modstd.sing")

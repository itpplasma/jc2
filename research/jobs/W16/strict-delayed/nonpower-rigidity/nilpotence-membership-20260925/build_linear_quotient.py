#!/usr/bin/env python3
"""Exact quotient of the frozen 296-row ideal by its linear generators."""
import hashlib
import json
import re
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "inputs/fixed_profile_system.sing"
EXPECTED_SHA256 = "c7084e18116829c804047833a46dbe9954d1f7b8f9db6501c3a8d0ecefc66ed4"
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"frozen 296-row input hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
local = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "elim.lib";'))
raw_rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
expressions = [sp.sympify(row.replace("^", "**"), locals=local) for row in raw_rows]
if len(expressions) != 296:
    raise SystemExit(f"expected 296 exact source rows, found {len(expressions)}")

linear_indices = []
for index, text in enumerate(raw_rows):
    if "^" not in text and not re.search(r"[a-z][a-z0-9_]*\*[a-z][a-z0-9_]*", text):
        linear_indices.append(index)
if len(linear_indices) != 37:
    raise SystemExit(f"expected 37 homogeneous linear rows, found {len(linear_indices)}")
all_symbols = [local[name] for name in names]
for index in linear_indices:
    if sp.Poly(expressions[index], *all_symbols).total_degree() > 1:
        raise SystemExit(f"row {index+1} was misclassified as linear")
    if expressions[index].subs({v: 0 for v in all_symbols}) != 0:
        raise SystemExit(f"row {index+1} is not homogeneous linear")

linear_vars = sorted({name for index in linear_indices
                      for name in re.findall(r"[a-z][a-z0-9_]*", raw_rows[index])})
linear_symbols = [local[name] for name in linear_vars]
matrix = sp.Matrix([[sp.diff(expressions[index], variable) for variable in linear_symbols]
                    for index in linear_indices])
rr, pivots = matrix.rref()
if len(pivots) != 16:
    raise SystemExit(f"expected exact linear rank 16, found {len(pivots)}")
free_positions = [i for i in range(len(linear_vars)) if i not in pivots]
substitution = {}
for row, pivot in enumerate(pivots):
    substitution[linear_symbols[pivot]] = sp.expand(-sum(
        rr[row, j] * linear_symbols[j] for j in free_positions))
for index in linear_indices:
    if sp.expand(expressions[index].subs(substitution)) != 0:
        raise SystemExit(f"RREF substitution failed to kill source row {index+1}")

pivot_names = {linear_vars[index] for index in pivots}
remaining_names = [name for name in names if name not in pivot_names]
reduced, origins, seen = [], [], set()
for index, expression in enumerate(expressions, start=1):
    image = sp.expand(expression.subs(substitution))
    if image == 0:
        continue
    key = min(sp.srepr(image), sp.srepr(-image))
    if key in seen:
        continue
    seen.add(key)
    reduced.append(image)
    origins.append(index)
if len(remaining_names) != 59 or len(reduced) != 239:
    raise SystemExit(f"unexpected quotient size: {len(remaining_names)} variables, {len(reduced)} rows")

def singular_poly(expression):
    polynomial = sp.Poly(sp.expand(expression), *(local[name] for name in remaining_names))
    output = ""
    for monomial, coefficient in polynomial.terms():
        coefficient = sp.Rational(coefficient)
        factors = [name if exponent == 1 else f"{name}^{exponent}"
                   for name, exponent in zip(remaining_names, monomial) if exponent]
        magnitude = abs(coefficient)
        term = str(magnitude) if magnitude != 1 or not factors else ""
        if factors:
            term += ("*" if term else "") + "*".join(factors)
        output += (("-" if coefficient < 0 else "+") if output else
                   ("-" if coefficient < 0 else "")) + term
    return output or "0"

singular = [f"ring R=0,({','.join(remaining_names)}),dp;", "ideal I="]
singular += ["  " + singular_poly(expression) +
             ("," if i + 1 < len(reduced) else ";")
             for i, expression in enumerate(reduced)]
target = OUT / "unsaturated_linear_quotient.sing"
target.write_text("\n".join(singular) + "\n")
metadata = {
    "input_sha256": source_hash,
    "source_equations": len(expressions),
    "linear_source_rows_1based": [index + 1 for index in linear_indices],
    "linear_row_rank": len(pivots),
    "eliminated_variables": {linear_vars[pivot]: sp.sstr(substitution[linear_symbols[pivot]])
                              for pivot in pivots},
    "remaining_variables": len(remaining_names),
    "remaining_generators": len(reduced),
    "generator_origin_rows_1based": origins,
    "map": "Substitute the 16 pivot variables by the exact rational RREF expressions. Its kernel is the rank-16 linear ideal spanned by 37 actual source generators, so the quotient is isomorphic to the original quotient by those generators.",
}
(OUT / "linear_quotient.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(f"source_equations={len(expressions)} linear_rows=37 rank=16")
print(f"variables={len(remaining_names)} exact_generators={len(reduced)}")
print(f"wrote {target}")

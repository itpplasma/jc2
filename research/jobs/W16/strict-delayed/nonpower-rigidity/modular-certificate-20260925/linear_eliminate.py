#!/usr/bin/env python3
"""Quotient the full coefficient ideal by its exact linear generators."""
import hashlib
import json
import re
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[6]
SOURCE = ROOT / "research/jobs/W16/strict-delayed/nonpower-rigidity/continuation-20260925/fixed_profile_system.sing"
EXPECTED_SHA256 = "c7084e18116829c804047833a46dbe9954d1f7b8f9db6501c3a8d0ecefc66ed4"
OUT = Path(__file__).resolve().parent
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"frozen exact-system hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
ring_text = lines[0]
vars_text = ring_text.split("(", 1)[1].split(")", 1)[0]
all_names = vars_text.split(",")
local = {name: sp.Symbol(name) for name in all_names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "elim.lib";'))
rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
expressions = [sp.sympify(line.replace("^", "**"), locals=local) for line in rows]

# The raw input has 37 pure linear coefficient rows. They are generators of I,
# so quotienting by their row space preserves the full variety and ideal test.
linear_indices = []
for i, text in enumerate(rows):
    if "^" not in text and not re.search(r"[a-z][a-z0-9_]*\*[a-z][a-z0-9_]*", text):
        linear_indices.append(i)
if len(linear_indices) != 37:
    raise SystemExit(f"expected 37 linear rows, found {len(linear_indices)}")
all_symbols = [local[name] for name in all_names]
for i in linear_indices:
    if sp.Poly(expressions[i], *all_symbols).total_degree() > 1:
        raise SystemExit(f"row {i + 1} was misclassified as linear")
    if expressions[i].subs({v: 0 for v in all_symbols}) != 0:
        raise SystemExit(f"linear row {i + 1} is not homogeneous")
linear_vars = sorted({name for i in linear_indices
                      for name in re.findall(r"[a-z][a-z0-9_]*", rows[i])})
linear_symbols = [local[name] for name in linear_vars]
matrix = sp.Matrix([[sp.diff(expressions[i], v) for v in linear_symbols]
                    for i in linear_indices])
rr, pivots = matrix.rref()
if len(pivots) != 16:
    raise SystemExit(f"expected linear rank 16, found {len(pivots)}")
free_positions = [i for i in range(len(linear_vars)) if i not in pivots]
substitution = {}
for row, pivot in enumerate(pivots):
    substitution[linear_symbols[pivot]] = sp.expand(-sum(
        rr[row, j] * linear_symbols[j] for j in free_positions))
for i in linear_indices:
    if sp.expand(expressions[i].subs(substitution)) != 0:
        raise SystemExit(f"RREF substitution does not annihilate row {i + 1}")

free_names = [name for name in all_names if name not in {linear_vars[i] for i in pivots}]
reduced_rows = []
row_origins = []
seen = set()
for i, expr in enumerate(expressions):
    reduced = sp.expand(expr.subs(substitution))
    if reduced == 0:
        continue
    key = min(sp.srepr(reduced), sp.srepr(-reduced))
    if key in seen:
        continue
    seen.add(key)
    reduced_rows.append(reduced)
    row_origins.append(i + 1)
reduced_rows.append(local["kappa"] * local["gamma"] * sp.Symbol("rho") - 1)
free_names.append("rho")

def singular_poly(expr):
    poly = sp.Poly(sp.expand(expr), *(sp.Symbol(name) for name in free_names))
    terms = []
    for monomial, coefficient in poly.terms():
        coefficient = sp.Rational(coefficient)
        factors = [name if exponent == 1 else f"{name}^{exponent}"
                   for name, exponent in zip(free_names, monomial) if exponent]
        magnitude = abs(coefficient)
        if magnitude == 1 and factors:
            term = "*".join(factors)
        else:
            term = str(magnitude)
            if factors:
                term += "*" + "*".join(factors)
        terms.append((coefficient < 0, term))
    out = ""
    for i, (negative, term) in enumerate(terms):
        if i == 0:
            out += ("-" if negative else "") + term
        else:
            out += ("-" if negative else "+") + term
    return out or "0"

sing = [f"ring R=0,({','.join(free_names)}),dp;", "ideal I="]
sing += ["  " + singular_poly(expr) + ("," if i+1 < len(reduced_rows) else ";")
         for i, expr in enumerate(reduced_rows)]
sing += ['LIB "modstd.lib";', "option(redSB);", "ideal G=modStd(I,1);",
         'print("GB_SIZE="+string(size(G)));',
         'print("UNIT="+string(reduce(1,G)==0));',
         "int unitIndex=0;",
         "for(int j=1;j<=size(G);j++){if(G[j]==1){unitIndex=j;break;}}",
         "if(unitIndex>0){", "  matrix L=lift(I,G);", "  poly C=0;",
         "  for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,unitIndex];}",
         '  print("CERT_CHECK="+string(C==1));',
         '  write("research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/linear-quotient-certificate.txt",C);',
         "}", "quit;"]
(OUT / "linear_quotient_modstd.sing").write_text("\n".join(sing) + "\n")
metadata = {
    "input_system_sha256": source_hash,
    "raw_coefficient_rows": len(rows),
    "linear_generator_rows_1based": [i + 1 for i in linear_indices],
    "linear_row_count": len(linear_indices),
    "linear_rank": len(pivots),
    "eliminated_variables": {
        linear_vars[pivot]: sp.sstr(substitution[linear_symbols[pivot]])
        for pivot in pivots
    },
    "free_variables": free_names,
    "reduced_equation_count_including_rabinowitsch": len(reduced_rows),
    "reduced_equation_origins_1based": row_origins,
    "equivalence": "All 37 linear equations are actual generators of the frozen full ideal. Their row-reduced affine substitution is the quotient by a rank-16 linear ideal contained in the full ideal; the reduced equations are images of all remaining exact generators.",
}
(OUT / "linear_reduction.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(f"raw_equations={len(rows)} linear_rows={len(linear_indices)} rank={len(pivots)}")
print(f"variables_before=76 variables_after={len(free_names)}")
print(f"reduced_equations_including_rabinowitsch={len(reduced_rows)}")
print("wrote", OUT / "linear_quotient_modstd.sing")

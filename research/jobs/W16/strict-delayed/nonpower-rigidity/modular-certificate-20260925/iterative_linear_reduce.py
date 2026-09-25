#!/usr/bin/env python3
"""Solve every new exact linear row after the nilpotent quotient."""
import hashlib
import json
import re
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "nilpotent_quotient_modstd.sing"
EXPECTED_SHA256 = "37b4ee5472f655a82d0e8aebcba5ac9509f2c0c7e90dd6ad28c91dda4b10a538"
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if EXPECTED_SHA256 != "PENDING" and source_hash != EXPECTED_SHA256:
    raise SystemExit(f"nilpotent input hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
symbols = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "modstd.lib";'))
rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
equations = [sp.expand(sp.sympify(row.replace("^", "**"), locals=symbols)) for row in rows]
active_names = list(names)
substitutions = {}
steps = []

while True:
    vars_now = [symbols[name] for name in active_names]
    candidates = [expr for expr in equations
                  if sp.Poly(expr, *vars_now).total_degree() <= 1]
    if not candidates:
        break
    M = sp.Matrix([[sp.diff(expr, var) for var in vars_now] + [-expr.subs({v:0 for v in vars_now})]
                   for expr in candidates])
    rr, pivots = M.rref()
    if len(pivots) == len(active_names) + 1:
        raise SystemExit("linear rows contain a constant contradiction")
    if len(pivots) == 0 or pivots[-1] == len(active_names):
        raise SystemExit("linear contradiction detected in the augmented column")
    variable_pivots = [p for p in pivots if p < len(active_names)]
    free_positions = [i for i in range(len(active_names)) if i not in variable_pivots]
    step_subs = {}
    for row, pivot in enumerate(variable_pivots):
        step_subs[vars_now[pivot]] = sp.expand(-rr[row, len(active_names)]
                    - sum(rr[row,j]*vars_now[j] for j in free_positions))
    if not step_subs:
        break
    equations = [sp.expand(expr.subs(step_subs)) for expr in equations]
    substitutions = {key: sp.expand(value.subs(step_subs))
                     for key, value in substitutions.items()}
    substitutions.update(step_subs)
    active_names = [name for name in active_names if symbols[name] not in step_subs]
    compact, new_rows, seen = [], [], set()
    for expr in equations:
        if expr == 0:
            continue
        key = min(sp.srepr(expr), sp.srepr(-expr))
        if key not in seen:
            seen.add(key)
            compact.append(expr)
            new_rows.append(sp.sstr(expr))
    equations, rows = compact, new_rows
    steps.append({"linear_candidates": len(candidates), "rank": len(step_subs),
                  "variables_left": len(active_names), "equations_left": len(equations)})

def singular_poly(expr):
    poly = sp.Poly(sp.expand(expr), *(symbols[name] for name in active_names))
    out = ""
    for monomial, coefficient in poly.terms():
        coefficient = sp.Rational(coefficient)
        factors = [name if exponent == 1 else f"{name}^{exponent}"
                   for name, exponent in zip(active_names, monomial) if exponent]
        magnitude = abs(coefficient)
        term = str(magnitude) if magnitude != 1 or not factors else ""
        if factors:
            term += ("*" if term else "") + "*".join(factors)
        out += (("-" if coefficient < 0 else "+") if out else ("-" if coefficient < 0 else "")) + term
    return out or "0"

sing = [f"ring R=0,({','.join(active_names)}),dp;", "ideal I="]
sing += ["  " + singular_poly(expr) + ("," if i+1 < len(equations) else ";")
         for i, expr in enumerate(equations)]
sing += ['LIB "modstd.lib";', "option(redSB);", "ideal G=modStd(I,1);",
         'print("GB_SIZE="+string(size(G)));',
         'print("UNIT="+string(reduce(1,G)==0));',
         "int unitIndex=0;",
         "for(int j=1;j<=size(G);j++){if(G[j]==1){unitIndex=j;break;}}",
         "if(unitIndex>0){", "  matrix L=lift(I,G);", "  poly C=0;",
         "  for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,unitIndex];}",
         '  print("CERT_CHECK="+string(C==1));',
         '  write("research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/iterated-quotient-certificate.txt",C);',
         "}", "quit;"]
(OUT / "iterated_linear_modstd.sing").write_text("\n".join(sing) + "\n")
metadata = {"source_sha256": source_hash, "steps": steps,
            "variables_left": len(active_names), "equations_left": len(equations),
            "linear_substitutions": {str(k): sp.sstr(v) for k,v in substitutions.items()}}
(OUT / "iterative_linear_reduction.json").write_text(json.dumps(metadata, indent=2) + "\n")
print("steps", json.dumps(steps))
print(f"final_variables={len(active_names)} final_equations={len(equations)}")
print("wrote", OUT / "iterated_linear_modstd.sing")

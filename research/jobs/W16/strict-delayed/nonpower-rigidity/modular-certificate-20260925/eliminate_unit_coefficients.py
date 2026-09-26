#!/usr/bin/env python3
"""Eliminate gamma and kappa using unit-coefficient rows of the exact ideal."""
import hashlib
import json
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
SOURCE = OUT / "iterated_linear_modstd.sing"
EXPECTED_SHA256 = "edd8cdae6d43e341aa7d08be5eb07c523609bc5dd652f4638a7c5f238490c66a"
raw = SOURCE.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
if source_hash != EXPECTED_SHA256:
    raise SystemExit(f"53-variable exact ideal hash mismatch: {source_hash}")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
local = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "modstd.lib";'))
source_rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
expressions = [sp.sympify(row.replace("^", "**"), locals=local) for row in source_rows]

gamma, kappa = local["gamma"], local["kappa"]
gamma_row, kappa_row = 74, 92  # 1-based rows in the frozen 53-variable ideal
for label, row_number, variable, expected_coefficient in (
        ("gamma", gamma_row, gamma, -1),
        ("kappa", kappa_row, kappa, -1)):
    polynomial = sp.Poly(expressions[row_number - 1], variable)
    if polynomial.degree() != 1:
        raise SystemExit(f"row {row_number} is not affine-linear in {label}")
    coefficient = sp.expand(polynomial.coeff_monomial(variable))
    if coefficient != expected_coefficient:
        raise SystemExit(f"row {row_number} coefficient on {label} changed: {coefficient}")
    if coefficient.has(gamma, kappa):
        raise SystemExit(f"row {row_number} coefficient is not a scalar unit")

gamma_expression = sp.expand(expressions[gamma_row - 1] + gamma)
kappa_expression = sp.expand(expressions[kappa_row - 1] + kappa)
if gamma_expression.has(gamma, kappa) or kappa_expression.has(gamma, kappa):
    raise SystemExit("chosen unit rows do not solve independently for gamma and kappa")
substitution = {gamma: gamma_expression, kappa: kappa_expression}
eliminated, seen, origins = [], set(), []
for index, expression in enumerate(expressions, start=1):
    if index in (gamma_row, kappa_row):
        continue
    reduced = sp.expand(expression.subs(substitution, simultaneous=True))
    if reduced == 0:
        continue
    key = min(sp.srepr(reduced), sp.srepr(-reduced))
    if key in seen:
        continue
    seen.add(key)
    eliminated.append(reduced)
    origins.append(index)

remaining_names = [name for name in names if name not in {"gamma", "kappa"}]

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
             ("," if i + 1 < len(eliminated) else ";")
             for i, expression in enumerate(eliminated)]
singular += ['LIB "modstd.lib";', "option(redSB);", "ideal G=modStd(I,1);",
             'print("GB_SIZE="+string(size(G)));',
             'print("UNIT="+string(reduce(1,G)==0));',
             "int unitIndex=0;",
             "for(int j=1;j<=size(G);j++){if(G[j]==1){unitIndex=j;break;}}",
             "if(unitIndex>0){", "  matrix L=lift(I,G);", "  poly C=0;",
             "  for(int i=1;i<=size(I);i++){C=C+I[i]*L[i,unitIndex];}",
             '  print("CERT_CHECK="+string(C==1));',
             '  write("research/jobs/W16/strict-delayed/nonpower-rigidity/modular-certificate-20260925/unit-eliminated-certificate.txt",C);',
             "}", "quit;"]
target = OUT / "unit_eliminated_modstd.sing"
target.write_text("\n".join(singular) + "\n")
metadata = {
    "source_sha256": source_hash,
    "source_variables": len(names),
    "source_equations": len(expressions),
    "eliminated_rows_1based": {"gamma": gamma_row, "kappa": kappa_row},
    "unit_coefficients": {"gamma": -1, "kappa": -1},
    "eliminated_variables": 2,
    "remaining_variables": len(remaining_names),
    "remaining_equations": len(eliminated),
    "remaining_row_origins_1based": origins,
    "gamma_expression": sp.sstr(gamma_expression),
    "kappa_expression": sp.sstr(kappa_expression),
    "exactness": "Each eliminated equation has coefficient -1 on its named variable and no other occurrence of gamma or kappa in that coefficient. Substitution is the exact quotient by these two actual ideal generators; the Rabinowitsch generator remains after substitution.",
}
(OUT / "unit_elimination.json").write_text(json.dumps(metadata, indent=2) + "\n")
print(f"source_variables={len(names)} source_equations={len(expressions)}")
print(f"eliminated_variables=2 remaining_variables={len(remaining_names)}")
print(f"remaining_equations={len(eliminated)}")
print(f"gamma_row={gamma_row} kappa_row={kappa_row}")
print(f"wrote {target}")

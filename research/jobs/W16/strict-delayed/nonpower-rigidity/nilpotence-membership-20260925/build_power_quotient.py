#!/usr/bin/env python3
"""Drop the Rabinowitsch row from the frozen exact radical quotient."""
import hashlib
import json
from pathlib import Path
import sympy as sp

OUT = Path(__file__).resolve().parent
INPUT = OUT / "inputs/modular-certificate-20260925/unit_eliminated_modstd.sing"
META = OUT / "inputs/modular-certificate-20260925/unit_elimination.json"
EXPECTED_INPUT_SHA256 = "11862796850ac9b49acc13654cee0e249d7fff078203190c37b1a2c806674423"
raw = INPUT.read_bytes()
input_hash = hashlib.sha256(raw).hexdigest()
if input_hash != EXPECTED_INPUT_SHA256:
    raise SystemExit(f"frozen radical-quotient input hash mismatch: {input_hash}")
metadata = json.loads(META.read_text())
if metadata["source_sha256"] != "edd8cdae6d43e341aa7d08be5eb07c523609bc5dd652f4638a7c5f238490c66a":
    raise SystemExit("gamma/kappa elimination metadata cites another source ideal")
lines = raw.decode().splitlines()
names = lines[0].split("(", 1)[1].split(")", 1)[0].split(",")
if "rho" not in names or "gamma" in names or "kappa" in names:
    raise SystemExit("expected quotient ring with rho but eliminated gamma,kappa")
local = {name: sp.Symbol(name) for name in names}
begin = lines.index("ideal I=") + 1
end = next(i for i, line in enumerate(lines) if line.startswith('LIB "modstd.lib";'))
rows = [line.rstrip(",;").strip() for line in lines[begin:end]]
expressions = [sp.sympify(row.replace("^", "**"), locals=local) for row in rows]
rho_rows = [i for i, expression in enumerate(expressions) if expression.has(local["rho"])]
if len(expressions) != 178 or len(rho_rows) != 1:
    raise SystemExit(f"unexpected saturated ideal size/rho rows: {len(expressions)}/{rho_rows}")

gamma_expression = sp.sympify(metadata["gamma_expression"], locals=local)
kappa_expression = sp.sympify(metadata["kappa_expression"], locals=local)
rho_relation = expressions[rho_rows[0]]
if sp.expand(rho_relation - (local["rho"] * gamma_expression * kappa_expression - 1)) != 0:
    raise SystemExit("removed generator is not the pinned gamma*kappa Rabinowitsch relation")

remaining_names = [name for name in names if name != "rho"]
unsaturated = [expression for i, expression in enumerate(expressions) if i not in rho_rows]
if any(expression.has(local["rho"]) for expression in unsaturated):
    raise SystemExit("rho remained after deleting its unique generator")
if len(remaining_names) != 50 or len(unsaturated) != 177:
    raise SystemExit(f"unexpected exact unsaturated quotient size: {len(remaining_names)}/{len(unsaturated)}")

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
             ("," if i + 1 < len(unsaturated) else ";")
             for i, expression in enumerate(unsaturated)]
target = OUT / "unsaturated_radical_quotient.sing"
target.write_text("\n".join(singular) + "\n")
metadata_out = {
    "input_sha256": input_hash,
    "input_generators_including_rabinowitsch": len(expressions),
    "removed_rabinowitsch_row_1based": rho_rows[0] + 1,
    "remaining_variables": len(remaining_names),
    "remaining_generators": len(unsaturated),
    "gamma_kappa_image": sp.sstr(sp.expand(gamma_expression * kappa_expression)),
    "nilpotent_coordinates": {"b5_13": 2, "b5_3": 2, "b5_4": 4, "b5_12": 6},
    "nilpotent_ideal_power": 11,
    "transfer": "If image(gamma*kappa)^N is in this ideal, the exact quotient/reduction chain gives (gamma*kappa)^N in I+Nideal in the original 296-row quotient. Since Nideal^11 is contained in I, (gamma*kappa)^(11*N) belongs to the original unsaturated ideal.",
}
(OUT / "radical_quotient.json").write_text(json.dumps(metadata_out, indent=2) + "\n")
print(f"saturated_generators={len(expressions)} removed_rho_row={rho_rows[0]+1}")
print(f"unsaturated_variables={len(remaining_names)} generators={len(unsaturated)}")
print(f"wrote {target}")

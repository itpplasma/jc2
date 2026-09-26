#!/usr/bin/env python3
"""Replay the fixed-profile membership map and emit its complete exact ideal."""
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[6]
DATA = ROOT / "research/jobs/W16/strategy-astra-max-20260925/data/fixed-profile-membership.json"
OUT = Path(__file__).resolve().parent
s, t, u, c = sp.symbols("s t u c")
records = json.loads(DATA.read_text())
params = sorted({name for rec in records for name in rec["free_symbols"]})
symbols = {name: sp.Symbol(name) for name in params}
P = Q = None
for rec in records:
    coeffs = [sp.sympify(text, locals={**symbols, "s": s})
              for text in rec["source_coefficients"]]
    f = sum(coeff * t**i for i, coeff in enumerate(coeffs))
    direct = sp.Poly(sp.expand(f.subs({s: 1/u, t: u**3*c-u**2})), u, c)
    if any(exponent[0] < 0 for exponent, _ in direct.terms()):
        raise SystemExit("direct source substitution has a negative u power")
    if rec["t_degree"] == 4:
        P = f
    else:
        Q = f

R = s**3*(s-1)
kappa, gamma = sp.symbols("kappa gamma")
W = sp.Poly(sp.expand(Q**2-P**3), t)
J = sp.Poly(sp.expand(sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)), t)

def source_coefficients(expr):
    poly = sp.Poly(sp.expand(expr), s)
    return [sp.expand(c0) for c0 in poly.all_coeffs() if c0 != 0]

power_equations = []
for degree in range(7, 12):
    power_equations.extend(source_coefficients(W.nth(degree)))
power_equations.extend(source_coefficients(W.nth(6)-gamma*R**3))
jacobian_equations = {
    degree: source_coefficients(J.nth(degree)-(kappa if degree == 0 else 0))
    for degree in range(0, 9)
}

# Remove exact duplicate equations up to sign.
def unique_equations(equations):
    seen, unique = set(), []
    for eq in equations:
        key = min(sp.srepr(eq), sp.srepr(-eq))
        if key not in seen:
            seen.add(key)
            unique.append(eq)
    return unique

def write_singular(path, equations):
    unique = unique_equations(equations)
    lines = [f"ring R=0,({','.join(ring_vars)}),dp;", "ideal I="]
    lines += ["  " + singular_poly(eq) + ("," if i+1 < len(unique) else ";")
              for i, eq in enumerate(unique)]
    lines += [
        'LIB "elim.lib";',
        "list Sat=sat(I,kappa*gamma);",
        "ideal S=Sat[1];",
        "ideal G=std(S);",
        'print("SAT_GENERATORS",size(G));',
        'print("SAT_UNIT",reduce(1,G)==0);',
        "quit;",
    ]
    path.write_text("\n".join(lines)+"\n")

unique = unique_equations(power_equations + sum(jacobian_equations.values(), []))
ring_vars = params + ["kappa", "gamma"]
def singular_poly(expr):
    text = sp.sstr(sp.expand(expr)).replace("**", "^")
    return text.replace(" ", "")

write_singular(OUT / "fixed_profile_system.sing",
               power_equations + sum(jacobian_equations.values(), []))
write_singular(OUT / "fixed_profile_system_reduced.sing",
               power_equations + sum((jacobian_equations[d] for d in range(4)), []))
print(f"parameters={len(params)} power_top_degree={W.degree()} jacobian_degree={J.degree()}")
print(f"power_rows=6 jacobian_rows=9 coefficient_equations={len(unique)}")
print(f"reduced_jacobian_rows=4 reduced_equations={len(unique_equations(power_equations + sum((jacobian_equations[d] for d in range(4)), [])))}")
print("direct_source_substitution=polynomial for all 73 parameters")
print("identical top cancellations:", f"W_t12={sp.simplify(W.nth(12)) == 0}",
      f"J_t9={sp.simplify(J.nth(9)) == 0}")
print("wrote exact saturated-ideal inputs:", OUT / "fixed_profile_system.sing",
      "and", OUT / "fixed_profile_system_reduced.sing")

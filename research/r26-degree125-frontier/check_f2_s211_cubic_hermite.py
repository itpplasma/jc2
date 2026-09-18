#!/usr/bin/env python3
"""Exact scoped checks for note 21.

This verifies only the displayed algebraic identities and finite degree/character
bookkeeping.  It is not a JC2 or Family-F2 certificate.
"""
from __future__ import annotations

import sympy as S

w, s, gamma, K = S.symbols("w s gamma K", nonzero=True)
checks: list[tuple[str, bool]] = []


def check(name: str, expr) -> None:
    checks.append((name, bool(S.simplify(expr))))


q = w**2 - 3*w + 3
q_shift = S.expand(q.subs(w, 1+s))
check("q_shift", S.expand(q_shift-(1-s+s**2)) == 0)
check("cubic_factor", S.expand((1+s)*(1-s+s**2)-(1+s**3)) == 0)

m_original = (1+s)**2*s**5*(1-s+s**2)**2
m_sparse = s**5*(1+s**3)**2
check("s211_sparse_modulus", S.expand(m_original-m_sparse) == 0)
check("sparse_expansion", S.expand(m_sparse-(s**5+2*s**8+s**11)) == 0)

rho = -K/(3*gamma**3) * s**-5 * (1+s**3)**-2
principal = K/(3*gamma**3)*(s**-5-2*s**-2)
series_principal = S.series(-rho, s, 0, 0).removeO()
check("endpoint_principal_part", S.expand(series_principal-principal) == 0)

# Literal depth-36 native degree: floor((150-36)/6)=19.
check("native_q36_degree", (150-36)//6 == 19)

# Infinity-degree bounds 5*m-ceil(N/6) for the eight dependent modes.
def ceildiv(a: int, b: int) -> int:
    return -((-a)//b)

bounds = []
for k in range(8):
    m = 5-k
    N = 36-5*k
    if m == 0 and N > 0:
        bounds.append(None)
    else:
        bounds.append(5*m-ceildiv(N, 6))
check("infinity_degree_table", bounds == [19,14,10,6,2,None,-6,-11])

# Character dimensions in the standard degree-<11 quotient basis.
classes = {r: [j for j in range(11) if j % 3 == r] for r in range(3)}
check("character_zero_basis", classes[0] == [0,3,6,9])
check("character_one_basis", classes[1] == [1,4,7,10])
check("character_two_basis", classes[2] == [2,5,8])
check("character_dimensions", [len(classes[r]) for r in range(3)] == [4,4,3])

# The modulus relation is homogeneous modulo 3: 11,8,5 all have residue 2.
check("modulus_character", len({11 % 3, 8 % 3, 5 % 3}) == 1)

failed = [name for name, ok in checks if not ok]
for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'} {name}")
print(f"{len(checks)-len(failed)}/{len(checks)} PASS")
if failed:
    raise SystemExit("failed: " + ", ".join(failed))

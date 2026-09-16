#!/usr/bin/env python3
"""Exact hostile controls for R13; not a universal H9/H10 certificate.

Dependencies: Python 3 and SymPy. No floating point, sampling, or network.
The accompanying note supplies universal proofs; these are regression checks.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

z, eps, a, kap, xi = sp.symbols('z eps a kappa xi')
checks: list[dict[str, object]] = []

def check(name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append({'name': name, 'status': 'PASS'})

def trunc_eps(expr: sp.Expr, order: int) -> sp.Expr:
    """Reduction modulo eps**order, retaining exact Laurent z coefficients."""
    p = sp.Poly(sp.expand(expr), eps)
    return sp.expand(sum(c * eps**mon[0] for mon, c in p.terms() if mon[0] < order))

def power_truncated(expr: sp.Expr, exponent: int, order: int) -> sp.Expr:
    out = sp.Integer(1)
    for _ in range(exponent):
        out = trunc_eps(out * expr, order)
    return out

# Prediction NC1: arbitrary nilpotence orders occur with BOTH power caps.
for N in range(2, 8):
    m, n, E, pole = N, N + 1, N - 1, 1
    R = z**E + eps*z**(-pole)
    H = sum(sp.binomial(m, j)*eps**j*z**(m*E-j*(E+pole)) for j in range(N))
    K = sum(sp.binomial(n, j)*eps**j*z**(n*E-j*(E+pole)) for j in range(N))
    check(f'NC1 N={N}: polynomial H cap', sp.Poly(H, z).degree() == m*E)
    check(f'NC1 N={N}: polynomial K cap', sp.Poly(K, z).degree() == n*E)
    check(f'NC1 N={N}: independent power H', sp.expand(power_truncated(R,m,N)-H) == 0)
    check(f'NC1 N={N}: independent power K', sp.expand(power_truncated(R,n,N)-K) == 0)
    check(f'NC1 N={N}: Wronskian', trunc_eps(n*sp.diff(H,z)*K-m*H*sp.diff(K,z),N) == 0)
    check(f'NC1 N={N}: common power relation', trunc_eps(power_truncated(H,n,N)-power_truncated(K,m,N),N) == 0)
    # Independent binomial/Vandermonde oracle, not a second derivative routine.
    expected = sum(sp.binomial(m*n,j)*eps**j*z**(m*n*E-j*(E+pole)) for j in range(N))
    check(f'NC1 N={N}: Vandermonde oracle', sp.expand(power_truncated(H,n,N)-expected) == 0)
    check(f'NC1 N={N}: first-order primitive has pole', sp.expand(H).coeff(eps,1)/(m*z**((m-1)*E)) == z**(-pole))
    check(f'NC1 N={N}: exact nilpotence order', trunc_eps(eps**(N-1),N) != 0 and trunc_eps(eps**N,N) == 0)

# Prediction NC2: the terminal affine scalar SMOOTHS the doubled point.
h = z**2+a
k = z**3+sp.Rational(3,2)*a*z
C = sp.expand(3*sp.diff(h,z)*k-2*h*sp.diff(k,z))
check('NC2: exact contact source', C == -3*a**2)
Hbar, Kbar = 1+a*xi**2, 1+sp.Rational(3,2)*a*xi**2
Hfrac = sp.series(Hbar**sp.Rational(3,2),xi,0,5).removeO().expand()
Kfrac = sp.series(Kbar**sp.Rational(2,3),xi,0,5).removeO().expand()
check('NC2: terminal source scalar', Hfrac.coeff(xi,4) == 3*a**2/8)
check('NC2: reverse source scalar', Kfrac.coeff(xi,4) == -a**2/4)
check('NC2: corrected pre-source jet H^(n/m)=K', sp.Poly(Hfrac-Kbar,xi).coeff_monomial(xi**2) == 0)
check('NC2: corrected pre-source jet K^(m/n)=H', sp.Poly(Kfrac-Hbar,xi).coeff_monomial(xi**2) == 0)
check('NC2: printed equality of fractional jets is false', Hfrac.coeff(xi,2) != Kfrac.coeff(xi,2))
G = sp.groebner([kap-3*a**2],kap,a,domain=sp.QQ)
for j in range(1,7):
    check(f'NC2: kappa^{j} not in relaxed contact ideal', G.reduce(kap**j)[1] == 3**j*a**(2*j))
check('NC2: nonzero kappa-unit point', (kap-3*a**2).subs({kap:3,a:1}) == 0)

out={'scope':'exact negative controls; no complete marked saturation certificate',
     'sympy_version':sp.__version__, 'passed':len(checks), 'failed':0, 'checks':checks}
Path(__file__).with_name('check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"{len(checks)} PASS; 0 FAIL. Universal H9/H10 NOT asserted.")

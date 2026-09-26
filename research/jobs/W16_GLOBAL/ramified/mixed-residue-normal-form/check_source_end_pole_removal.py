#!/usr/bin/env python3
"""Exact identity/countercontrol tests, not an implementation of general RR.

The universal mathematical claims are in source-end-pole-removal-20260926.md.
Every assertion uses characteristic-zero rational arithmetic.  No tested
polynomial degree is interpreted as a bound for the theorem.
"""
from __future__ import annotations

import json
from pathlib import Path
import sympy as sp

x, y, u, c, z, h, T = sp.symbols('x y u c z h T')
checks: list[str] = []


def equal(label: str, left: sp.Expr, right: sp.Expr = sp.S.Zero) -> None:
    if sp.cancel(left - right) != 0:
        raise AssertionError(f'{label}: {sp.factor(left-right)}')
    checks.append(label)


def require(label: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(label)
    checks.append(label)


def jac(p: sp.Expr, q: sp.Expr, a=x, b=y) -> sp.Expr:
    return sp.cancel(sp.diff(p, a)*sp.diff(q, b)-sp.diff(p, b)*sp.diff(q, a))


def order(expr: sp.Expr, variable: sp.Symbol) -> int | sp.Number:
    num, den = sp.fraction(sp.cancel(expr))
    if num == 0:
        return sp.oo
    def min_power(poly: sp.Expr) -> int:
        terms = sp.Poly(poly, variable).terms()
        return min(mon[0] for mon, coeff in terms if coeff != 0)
    return min_power(num) - min_power(den)


def principal_part(expr: sp.Expr, variable: sp.Symbol, point=0) -> sp.Expr:
    shifted = sp.cancel(expr.subs(variable, point+h))
    m = max(0, -int(order(shifted, h))) if shifted != 0 else 0
    if m == 0:
        return sp.S.Zero
    regular = sp.cancel(h**m*shifted)
    result = sum(
        sp.cancel(sp.diff(regular, h, j).subs(h, 0))
        / sp.factorial(j) * (variable-point)**(j-m)
        for j in range(m)
    )
    return sp.cancel(result)


# Repairable pole data on two actual irreducible source fibres.
Q = x+y**2
R = -y+1/Q+2/(Q-1)**2
P = -y
correction = 1/Q+2/(Q-1)**2
equal('repair-full-rational-jacobian', jac(R, Q), 1)
equal('repair-explicit-polynomial-mate', R-correction, P)
equal('repair-full-polynomial-jacobian', jac(P, Q), 1)
R_generic = sp.cancel(R.subs(x, T-y**2))
equal('repair-fibre-zero-principal-part', principal_part(R_generic, T, 0), 1/T)
equal('repair-fibre-one-principal-part', principal_part(R_generic, T, 1), 2/(T-1)**2)

# The FINAL polynomial correction preserves any existing literal target ring.
Q = x+y**2
P0 = -y+Q**7+3*Q
P1 = -y
shift = Q**7+3*Q
equal('final-mate-same-J', jac(P0, Q), 1)
equal('final-mate-target-shear', P0-shift, P1)
equal('final-mate-target-shear-inverse', P1+shift, P0)
equal('final-mate-target-shear-det', jac(x-y**7-3*y, y), 1)

# Rational exactness passes but componentwise source-end data do not match.
# This bounded execution corroborates the displayed proof for all n>=2.
for n in range(2, 8):
    Q = x+x**n*y
    R = x**(1-n)/sp.Integer(1-n)
    E1 = 1+x**(n-1)*y
    L = Q**(1-n)/sp.Integer(1-n)
    equal(f'n{n}-full-rational-J', jac(R, Q), 1)
    equal(f'n{n}-source-submersion-on-x-zero', sp.diff(Q, x).subs(x, 0), 1)
    equal(f'n{n}-full-zero-fibre', Q, x*E1)
    require(f'n{n}-E0-whole-principal-part', order(R-L, x) >= 0)
    # z=E1 is a local transverse parameter; x is a unit on E1.
    on_E1 = {y:(z-1)/x**(n-1)}
    require(f'n{n}-E1-zero-principal-part', order(R.subs(on_E1), z) >= 0)
    require(f'n{n}-common-correction-introduces-E1-pole', order((R-L).subs(on_E1), z) == 1-n)
    # An arbitrary common base correction changes both entries identically.
    common = 2/Q**2+3/(Q-1)
    E0_part = L+2/Q**2
    E1_part = 2/Q**2
    require(f'n{n}-shift-E0-principal-part', order(R+common-E0_part, x) >= 0)
    require(f'n{n}-shift-E1-principal-part', order((R+common-E1_part).subs(on_E1), z) >= 0)
    equal(f'n{n}-obstruction-invariant', E0_part-E1_part, L)
    pull = {x:1/u, y:u**n*c-u**(n-1)}
    Qc = sp.cancel(Q.subs(pull, simultaneous=True))
    Rc = sp.cancel(R.subs(pull, simultaneous=True))
    equal(f'n{n}-same-chart-Q', Qc, c)
    equal(f'n{n}-same-chart-R', Rc, u**(n-1)/sp.Integer(1-n))
    equal(f'n{n}-same-chart-J', jac(Rc, Qc, u, c), -u**(n-2))
    require(f'n{n}-horizontal-chart-regularity', order(Rc, u) >= 0)

# Rational exactness can fail before any fibre matching: nonzero residues.
g = x**2*(x-1)**2
Q = x+g*y
omega_coefficient = 1/g
equal('nonexact-source-submersion-x0', sp.diff(Q, x).subs(x, 0), 1)
equal('nonexact-source-submersion-x1', sp.diff(Q, x).subs(x, 1), 1)
equal('nonexact-residue-x0', sp.residue(omega_coefficient, x, 0), 2)
equal('nonexact-residue-x1', sp.residue(omega_coefficient, x, 1), -2)
equal('nonexact-generic-curve-chain-rule', jac(x, Q), g)

# Mutation: critical/nonreduced fibres do not meet the hypotheses.
Q = x**2*y
R = -1/x
equal('critical-Q-rational-J', jac(R, Q), 1)
equal('critical-Q-gradient-x-on-line', sp.diff(Q, x).subs(x, 0), 0)
equal('critical-Q-gradient-y-on-line', sp.diff(Q, y).subs(x, 0), 0)
require('critical-Q-base-uniformizer-fails', order(Q, x) == 2)

# Mutation: dropping geometric connectedness loses the stated constant field.
Q = x**2
equal('disconnected-generic-constant-field-extra-invariant', jac(x, Q), 0)
require('extra-invariant-not-fixed-by-base-involution', x.subs(x, -x) != x)
equal('base-fixed-by-involution', Q.subs(x, -x), Q)

# Mutation: missing-boundary regularity requires Q(0,c) nonconstant.
Q = u**3*c-u**2
R = 1/u
equal('vertical-boundary-full-chart-J', jac(R, Q, u, c), -u)
equal('vertical-boundary-Q-is-constant', Q.subs(u, 0), 0)
require('vertical-boundary-R-has-pole', order(R, u) == -1)
require('vertical-boundary-Qc-is-not-unit', order(sp.diff(Q, c), u) == 3)

report = {
    'status':'PASS',
    'checks_passed':len(checks),
    'sympy':sp.__version__,
    'scope':'Exact displayed identities and hostile controls. Not general Riemann--Roch implementation, independent review, or W16 closure.',
    'checks':checks,
}
output = Path(__file__).with_suffix('.checks.json')
output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k != 'checks'}, indent=2))

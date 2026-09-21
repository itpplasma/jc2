#!/usr/bin/env python3
"""Exact C-to-A controls; not a proof of source applicability or JC2."""
from __future__ import annotations
import argparse
from collections import Counter
from hashlib import sha256
from math import gcd
from pathlib import Path
import json
import platform
import sympy as sp

u, v, t, x, y, s, p, q, r = sp.symbols('u v t x y s p q r')
checks: list[dict[str, object]] = []

def ck(category: str, name: str, condition: object) -> None:
    ok = bool(condition)
    checks.append({'category': category, 'name': name, 'pass': ok})
    if not ok:
        raise AssertionError(f'{category}: {name}')

def equal(a: sp.Expr, b: sp.Expr) -> bool:
    return sp.cancel(a-b) == 0

def companion(a: int, eta: int = 1) -> sp.Matrix:
    if a < 1 or eta == 0:
        raise ValueError('Positive degree and nonzero eta required')
    M = sp.zeros(a)
    for j in range(a-1):
        M[j+1, j] = 1
    M[0, a-1] = eta*u
    return M

def trace_laurent(expr: sp.Expr, a: int, eta: int = 1) -> sp.Expr:
    """Monomial trace in Q(u,v)[t]/(t^a-eta*u), including negative powers."""
    out = 0
    for term in sp.Add.make_args(sp.expand(expr)):
        exponent = term.as_powers_dict().get(t, sp.Integer(0))
        if not exponent.is_Integer:
            raise ValueError('Nonintegral Laurent exponent')
        j = int(exponent)
        coeff = sp.cancel(term/t**j)
        if coeff.has(t):
            raise ValueError('Non-Laurent input')
        if j % a == 0:
            out += a*coeff*(eta*u)**(j//a)
    return sp.cancel(out)

def leading(expr: sp.Expr) -> tuple[int, sp.Expr]:
    num, den = sp.fraction(sp.cancel(expr))
    if num == 0:
        raise ValueError('Zero has no finite leading valuation')
    pn, pd = sp.Poly(num, u), sp.Poly(den, u)
    nn = min(mon[0] for mon, c in pn.terms())
    nd = min(mon[0] for mon, c in pd.terms())
    return nn-nd, sp.cancel(pn.nth(nn)/pd.nth(nd))

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('checks.json'))
    args = parser.parse_args()
    for a in range(1, 7):
        M = companion(a)
        G = sp.Matrix(a, a, lambda i, j: sp.trace(M**(i+j)))
        expected = (-1)**((a-1)*(a-2)//2)*a**a*u**(a-1)
        ck('different', f'gram_det_{a}', equal(G.det(), expected))
        ck('different', f'discriminant_{a}', equal(G.det(), sp.discriminant(t**a-u,t)))
        for i in range(a):
            for j in range(a):
                ck('trace_dual', f'dual_{a}_{i}_{j}',
                   equal(sp.trace(M**(j-i))/a, sp.Integer(i==j)))
        for eta in (1,-1,2):
            for m in range(1,7):
                n = a//gcd(a,m)
                pole = m//gcd(a,m)
                z = t**(-m)*(1+t+2*t**2)
                tr = trace_laurent(z**n,a,eta)
                order, coeff = leading(tr)
                ck('dominant_pole', f'order_{a}_{eta}_{m}', order == -pole)
                ck('dominant_pole', f'coefficient_{a}_{eta}_{m}',
                   equal(coeff,a*sp.Rational(eta)**(-pole)))
        for m in (1,2):
            n = a//gcd(a,m)
            zM = M**(-m)*(sp.eye(a)+M)
            ck('matrix_crosscheck', f'moment_{a}_{m}',
               equal(sp.trace(zM**n),trace_laurent((t**(-m)*(1+t))**n,a)))

    # All-k containment on actual finite Kummer maps with tangent target branches.
    # Target (U,V)=(v,t^a), omitted prime t=0, retained pullback V-U^h.
    for a in range(1,6):
        for h in (1,2,3):
            c = t**a-v**h
            for k in (1,2,3):
                for j in (0,a-1,a):
                    tr = trace_laurent(c**k*t**j,a)
                    quotient = sp.cancel(tr/(u-v**h)**k)
                    ck('all_k_saturation', f'a{a}_h{h}_k{k}_j{j}',
                       sp.fraction(quotient)[1] == 1)

    # If both ramified axes are omitted, the codifferent cannot repair the test.
    for a in range(2,6):
        for b in range(2,6):
            delta = a*b*s**(a-1)*t**(b-1)
            gb = sp.groebner([s**a,t**b],s,t)
            ck('mutation',f'two_missing_axes_{a}_{b}',gb.reduce(delta)[1] != 0)

    # A normal singular ring: symbolic retained power cannot be ordinary power.
    gb = sp.groebner([p*q-r**2,q**2,q*r,r**2],p,q,r)
    ck('mutation','symbolic_not_ordinary',gb.reduce(q)[1] != 0)
    ck('singular_control','valuation_q_two_r_one',
       equal((p*q-r**2).subs(q,r**2/p),0))

    # Residue degree and multiple maximal-pole factors are load-bearing.
    W = sp.Matrix([[0,2],[1,0]])/u
    ck('mutation','residue_degree_two_cancellation',sp.trace(W) == 0)
    ck('mutation','residue_degree_two_detected',equal(sp.trace(W**2),4/u**2))
    M1,M2 = companion(2,1),companion(2,-1)
    ck('mutation','tied_factor_cancellation',equal(sp.trace(M1**(-2))+sp.trace(M2**(-2)),0))
    ck('mutation','tied_factor_fourth_detects',equal(sp.trace(M1**(-4))+sp.trace(M2**(-4)),4/u**2))
    ck('mutation','not_earliest_moment',equal(trace_laurent((t**(-2)+t**(-1))**2,3),6/u))
    ck('missing_one_cycle','J_zero_pole_nonzero',equal(trace_laurent(t**(-1),1),1/u))

    for a in range(2,6):
        P = -x**(-a)/a
        Q = x**(a+1)*y
        J = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
        ck('rational_control',f'jacobian_{a}',equal(J,1))
        ck('rational_control',f'not_whole_plane_{a}',sp.denom(sp.cancel(P)).has(x))
        ck('rational_control',f'trace_x_a_{a}',equal(trace_laurent(t**(-a),a,-a),-1/u))
        for N in (2,3,5):
            QN=Q.subs(y,y-x**N)
            JN=sp.diff(P,x)*sp.diff(QN,y)-sp.diff(P,y)*sp.diff(QN,x)
            ck('source_shear',f'volume_{a}_{N}',equal(JN,1))
            z = t**(a+1)*v+t**(-N)
            order, coeff=leading(trace_laurent(z**a,a,-a))
            ck('source_shear',f'pole_order_{a}_{N}',order == -N)
            ck('source_shear',f'pole_coefficient_{a}_{N}',equal(coeff,a*sp.Rational(-a)**(-N)))

    result = {'status':'PASS_FINITE_CONTROLS_ONLY','python':platform.python_version(),
              'sympy':sp.__version__, 'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
              'assertions':len(checks),'categories':dict(Counter(c['category'] for c in checks)),
              'independent_review':'NOT_PERFORMED','repository_gate':'NOT_RUN_NO_FULL_CHECKOUT',
              'checks':checks}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))

if __name__ == '__main__':
    main()

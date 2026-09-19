#!/usr/bin/env python3
"""Supplemental exact identities for the maximal-gap author-proof packet.

This does not verify the geometric source adapters, Picard--Lefschetz imports,
independent proof review, or the full repository gate. Run with Python/SymPy.
The JSON output is written only when --output PATH is supplied.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import platform
from pathlib import Path
import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    checks: list[str] = []

    def require(value: bool, name: str) -> None:
        if not value:
            raise AssertionError(name)
        checks.append(name)

    def zero(expr: sp.Expr, name: str) -> None:
        require(sp.cancel(expr) == 0, name)

    def in_semigroup(n: int, r: int, s: int) -> bool:
        return n >= 0 and any((n-i*r) % s == 0 for i in range(n//r + 1))

    for r in range(2, 11):
        for s in range(r+1, 16):
            if math.gcd(r, s) != 1:
                continue
            F = r*s-r-s
            gaps = [n for n in range(F+1) if not in_semigroup(n, r, s)]
            require(len(gaps) == (r-1)*(s-1)//2, f'{r},{s}: gap count')
            require(all(in_semigroup(F-n, r, s) for n in gaps),
                    f'{r},{s}: complementary gaps')
            require(not in_semigroup(F, r, s), f'{r},{s}: largest gap')
            require(all(in_semigroup(n, r, s) for n in range(F+1, F+r+s+1)),
                    f'{r},{s}: conductor window')
            require(r+s+F == r*s, f'{r},{s}: bracket stopping equality')

    sigma, lam = sp.symbols('sigma lam')
    T = sp.Matrix([[1, sigma], [-sigma, 1-sigma**2]])
    zero(T.det()-1, 'monodromy block determinant')
    zero(T.trace()-(2-sigma**2), 'monodromy block trace')
    N = T.subs(sigma, 2)+sp.eye(2)
    require(N != sp.zeros(2) and N**2 == sp.zeros(2), 'sigma=2 is not semisimple')

    def upper(n: int) -> sp.Matrix:
        return sp.Matrix(n-1, n-1,
                         lambda i,j: 1 if i==j else (-1 if j==i+1 else 0))

    matrix_controls = []
    for r,s in [(2,3), (2,5), (2,9), (3,4), (3,5), (3,7), (4,5)]:
        L = sp.kronecker_product(upper(r), upper(s))
        Q = L+L.T
        minors = [Q[:k,:k].det(method='domain-ge') for k in range(1,Q.rows+1)]
        positive = all(v > 0 for v in minors)
        expected = 2*(r+s) > r*s
        require(positive == expected, f'{r},{s}: exact Sylvester threshold')
        matrix_controls.append({'r':r,'s':s,'rank':Q.rows,
                                'positive_definite':positive,
                                'leading_principal_minors':[str(v) for v in minors]})

    x,u,v,r0,s0,beta,U = sp.symbols('x u v r0 s0 beta U')
    h=u*x+v
    p=s0+h**2
    q=beta*h*(h**2+s0-r0)
    g=beta**2*(U-r0)**2*(U-s0)
    zero(q**2-g.subs(U,p), 'nodal normalization identity')
    factor=beta*(h**2+s0-r0)/u
    zero(2*q-factor*sp.diff(p,x), 'source-line first derivative identity')
    zero(sp.diff(g,U).subs(U,p)-factor*sp.diff(q,x),
         'source-line second derivative identity')

    # E6: all reductions are in the explicitly displayed finite quotient.
    A,V,Z = sp.symbols('A V Z')
    W=V**3+U**4+A*V*U**2-3*V-A**3*U**2/24
    WU,WV=sp.diff(W,U),sp.diff(W,V)
    Hess=sp.hessian(W,(U,V)).det()
    constraints=sp.groebner([A**4-1728, Z**2-1,
        U**2+(A*(Z+A**2/12)-A**3/24)/2],U,Z,A,order='lex')
    def red(expr: sp.Expr) -> sp.Expr:
        return constraints.reduce(sp.expand(expr))[1]
    for expression,label in [(WU,'first derivative'),(WV,'second derivative')]:
        zero(red(expression.subs(V,Z+A**2/12)), f'E6 nonzero-U: {label}')
    zero(red((W+2*Z).subs(V,Z+A**2/12)), 'E6 nonzero-U critical values')
    zero(red((Hess-48*Z*U**2).subs(V,Z+A**2/12)), 'E6 nonzero-U Hessian')
    for sign in [-1,1]:
        zero(WU.subs({U:0,V:sign}), f'E6 U=0,V={sign}: first derivative')
        zero(WV.subs({U:0,V:sign}), f'E6 U=0,V={sign}: second derivative')
        zero(W.subs({U:0,V:sign})+2*sign, f'E6 U=0,V={sign}: value')
    zero(sp.rem((A**2/24)**2-3,A**4-1728,A), 'E6 nonzero discriminating coefficient')

    t,Y=sp.symbols('t Y')
    f=t**2-1
    B=sp.integrate(f,(t,0,t))
    res=sp.resultant(f,B-Y,t)
    require(sp.Poly(Y*res,Y).sqf_part().degree()==3,
            'marked source-line value excludes f=t^2-1 at ell=1,F=1')
    for F in [1,3,5,7]:
        for n in range(1,5):
            f=(t-1)**n
            B=sp.integrate(f**F,(t,0,t))
            require(B.subs(t,1)!=0, f'F={F},n={n}: scalar critical value nonzero')
            res=sp.resultant(f,B-Y,t)
            require(sp.Poly(Y*res,Y).sqf_part().degree()==2,
                    f'F={F},n={n}: scalar two-value survivor')

    result = {'status':'PASS_SCOPED_ALGEBRA_ONLY',
              'python':platform.python_version(), 'sympy':sp.__version__,
              'checks_passed':len(checks), 'checks':checks,
              'matrix_controls':matrix_controls,
              'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'limitations':[
                  'Finite algebra identities only; not a proof of all parameter statements.',
                  'No source-to-pencil, Milnor-tube, distinguished-basis, or Seifert import audit.',
                  'No independent mathematical review, full repository gate, or Lean build.',
                  'No unrestricted JC2 proof or polynomial Keller counterexample.']}
    if args.output:
        args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'],len(checks),'checks')

if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Exact checks for the JC2 all-branch period author note.

These checks do not prove Newton-Puiseux branch coverage, audit the author's
proof, or run the itpplasma/jc2 repository gate. Requires Python 3 and SymPy.
"""
from __future__ import annotations
import json
import math
import platform
from pathlib import Path
import sympy as s

x, y, t, z, w, u = s.symbols('x y t z w u')
a = s.Rational(4, 27)
b = t * (t - 1)**2
f = s.diff(b, t)
P = s.expand(x * f.subs(t, x*x*y))
checks: list[str] = []

def require(condition: bool, name: str) -> None:
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def zero(expr: s.Expr, name: str) -> None:
    require(s.cancel(expr) == 0, name)

def period(poly: s.Expr, c: s.Expr) -> s.Expr:
    """m=1, phi=c*z^2: period of a polynomial source two-form."""
    answer = s.S.Zero
    for (i, j), coeff in s.Poly(s.expand(poly), x, y).terms():
        if i == 2*j + 1:
            answer += coeff * c**(j + 1) / (j + 1)
    return s.factor(answer)

def semigroup_witness(c: int, d: int, e: int) -> tuple[int, int] | None:
    if c < 0 or d <= 0 or e <= 0:
        return None
    for i in range(c // d + 1):
        remainder = c - i*d
        if remainder % e == 0:
            return i, remainder // e
    return None

zero(b*(b-a) - t*f*f*(t-s.Rational(4,3))/9,
     'factorization shared by the two endpoint clusters')
zero(period(P, s.S.One), 'selected endpoint: period(P)=0')
zero(period(P, s.Rational(1,3))-a, 'companion endpoint: period(P)=4/27')

family = []
previous_H = previous_h = None
for K in range(1, 5):
    CK = s.Integer((-1)**(K+1)) * s.factorial(2*K+1) / (
        a**(2*K) * s.factorial(K)**2)
    Hp = 1 + CK*(u*(u-a))**K
    HK = s.integrate(Hp, (u, 0, u))
    zero(HK.subs(u, 0), f'K={K}: H(0)=0')
    zero(HK.subs(u, a), f'K={K}: H(a)=0')
    hK, remainder = s.div(s.Poly(HK.subs(u,b),t), s.Poly(t*f*f,t))
    require(remainder.is_zero, f'K={K}: h is polynomial')
    hK = hK.as_expr()
    JK = (f + 2*t*s.diff(f,t))*hK + t*f*s.diff(hK,t)
    zero(JK-Hp.subs(u,b), f'K={K}: exact Jacobian formula')
    zero(Hp.subs(u,b)-1-CK*(t*f*f*(t-s.Rational(4,3))/9)**K,
         f'K={K}: full-source P^(2K) error factorization')
    zero(hK.subs(t,1)-s.Rational(1,4), f'K={K}: first boundary coefficient')
    zero(hK.subs(t,s.Rational(1,3))+s.Rational(3,4),
         f'K={K}: companion boundary coefficient')
    if previous_H is not None:
        _, remainder = s.div(s.Poly(HK-previous_H,u), s.Poly((u*(u-a))**K,u))
        require(remainder.is_zero, f'K={K}: coherent parameter primitives')
        _, remainder = s.div(s.Poly(hK-previous_h,t), s.Poly((t*f*f)**(K-1),t))
        require(remainder.is_zero, f'K={K}: coherent source congruence')
    for j in range(4):
        moment = s.integrate(s.expand(f * HK.subs(u,b)**j), (t,0,1))
        zero(moment, f'K={K},j={j}: mixed moment with i=2j+1')
    family.append({'K':K, 'degree_Q':1+3*s.degree(hK,t),
                   'normal_error_depth':2*K, 'C_K':str(CK)})
    if K == 1:
        Q1 = s.expand(y*hK.subs(t,x*x*y))
        J1 = s.det(s.Matrix([P,Q1]).jacobian([x,y]))
        zero(J1-1-s.Rational(243,8)*P**2*y*(x*x*y-s.Rational(4,3)),
             'K=1: independent native two-variable differentiation')
        zero(s.gcd(s.Poly(hK,t),s.Poly(s.diff(hK,t),t)).as_expr()-1,
             'K=1: h is squarefree')
        zero(s.gcd(s.Poly(f,t),s.Poly(hK,t)).as_expr()-1,
             'K=1: f and h are coprime')
    previous_H, previous_h = HK, hK

P_face = (x**4*y-x)**2+x
face = sum(coef*x**i*y**j for (i,j),coef in s.Poly(P_face,x,y).terms()
           if i-3*j == 2)
zero(face-x*x*(x**3*y-1)**2, 'signed face (1,-3), degree 2')
B_face = s.integrate((t-1)**2, (t,0,t))
zero(B_face.subs(t,1)-s.Rational(1,3), 'all-branch residue witness 1/3')
require(semigroup_witness(1,2,3) is None, 'the (2,3) gap 1 is NOT excluded')
require(semigroup_witness(5,2,3) == (1,1), 'semigroup witness 5=2+3')

result = {
    'status':'PASS_SCOPED_EXACT_IDENTITIES_ONLY',
    'python':platform.python_version(), 'sympy':s.__version__,
    'checks_passed':len(checks), 'checks':checks, 'family':family,
    'P':str(P), 'Q1_factored':'(81/8)*y*(t-4/3)*(t*(t-1)**2-2/27), t=x**2*y',
    'limitations':[
        'No independent mathematical review.',
        'No repository gate or Lean proof was run.',
        'Finite checks do not establish the all-parameter theorems.',
        'No unrestricted JC2 proof or Keller counterexample is claimed.'
    ]
}
out = Path(__file__).with_name('all-branch-period-verification.json')
out.write_text(json.dumps(result, indent=2, default=str)+'\n')
print(result['status'], len(checks), 'checks')
print('Wrote', out)

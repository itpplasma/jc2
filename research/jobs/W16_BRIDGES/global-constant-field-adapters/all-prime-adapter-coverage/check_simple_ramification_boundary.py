#!/usr/bin/env python3
"""Exact algebraic tests, not an independent proof or W16 closure.
Requires Python 3 and SymPy. No network or floating point calculations.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

u, c, x, s, t, X, Y = sp.symbols('u c x s t X Y')
checks: list[str] = []

def eq(name: str, expression: sp.Expr) -> None:
    if sp.simplify(sp.expand(expression)) != 0:
        raise AssertionError(name + ': ' + str(expression))
    checks.append(name)

def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def jac(A: sp.Expr, B: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(A,u)*sp.diff(B,c)-sp.diff(A,c)*sp.diff(B,u))

# Universal coefficient identities retain formal functions of c.
p,q,a,b,D,H,A1,B1,A2,B2,A3,B3 = [sp.Function(n)(c) for n in
    ['p','q','a','b','D','H','A1','B1','A2','B2','A3','B3']]
AA=p+u*A1+u**2*A2+u**3*A3
BB=q+u*B1+u**2*B2+u**3*B3
JJ=jac(AA,BB)
eq('exact determinant row zero',JJ.coeff(u,0)-(A1*sp.diff(q,c)-sp.diff(p,c)*B1))
row=JJ.coeff(u,1)
expected=2*A2*sp.diff(q,c)-2*sp.diff(p,c)*B2+A1*sp.diff(B1,c)-sp.diff(A1,c)*B1
eq('exact determinant row one',row-expected)
sub={A1:H*a,B1:H*b,sp.diff(A1,c):sp.diff(H*a,c),sp.diff(B1,c):sp.diff(H*b,c),
     sp.diff(p,c):D*a,sp.diff(q,c):D*b}
W=a*sp.diff(b,c)-sp.diff(a,c)*b
eq('primitive derivative Bezout identity',row.subs(sub,simultaneous=True)-(2*D*(A2*b-a*B2)+H**2*W))

# A second, purely polynomial implementation checks composed parametrizations.
for h in (c**2,c**3-c,c**4+c):
    pp=h**2; qq=h**3
    dd=sp.gcd(sp.diff(pp,c),sp.diff(qq,c))
    aa=sp.cancel(sp.diff(pp,c)/dd); bb=sp.cancel(sp.diff(qq,c)/dd)
    ww=sp.expand(aa*sp.diff(bb,c)-sp.diff(aa,c)*bb)
    check('composite derivative shares a finite root: '+str(h), sp.degree(sp.gcd(dd,ww),c)>0)
    eq('h-prime divides D: '+str(h),sp.rem(dd,sp.diff(h,c),c))
    eq('h-prime divides W: '+str(h),sp.rem(ww,sp.diff(h,c),c))

# Complete finite tangent maps, not truncated determinant rows.
for f in (c,c**2,c**3-c,c**5+2*c**2+1):
    anti=sp.integrate(f,c)
    A=u+f; B=u*c+c*f-anti
    eq('full tangent determinant: '+str(f),jac(A,B)-u)
    eq('finite integral equation: '+str(f),anti-c*A+B)
    dd=sp.gcd(sp.diff(f,c),sp.diff(c*f-anti,c))
    aa=sp.cancel(sp.diff(f,c)/dd); bb=sp.cancel(sp.diff(c*f-anti,c)/dd)
    ww=sp.expand(aa*sp.diff(bb,c)-sp.diff(aa,c)*bb)
    check('gcd(D,W)=1 on tangent control: '+str(f),sp.degree(sp.gcd(dd,ww),c)==0)

A=u+c**3-c; B=u*c+sp.Rational(3,4)*c**4-sp.Rational(1,2)*c**2
for z in (-1,1):
    eq('node A at '+str(z),A.subs({u:0,c:z}))
    eq('node B at '+str(z),B.subs({u:0,c:z})-sp.Rational(1,4))
eq('two node tangents are different',sp.diff(B,c).subs({u:0,c:1})-sp.diff(B,c).subs({u:0,c:-1})-4)
source_A=sp.expand(A.subs({u:1/s,c:s**3*t+s},simultaneous=True))
check('e2 control fails source membership',not source_A.is_polynomial(s,t))
eq('e2 retained pole is exactly 1/s',source_A-(1/s+(s**3*t+s)**3-(s**3*t+s)))

# The attempted universal extension fails on this complete finite map.
A=c**4+u*c
B=c**6+sp.Rational(3,2)*u*c**3+sp.Rational(3,8)*u**2
eq('e3 full determinant',jac(A,B)+sp.Rational(3,4)*u**2)
eq('e3 full branch factorization',B**2-A**3-u**3*(8*c**3+9*u)/64)
eq('e3 monic c equation',c**8-6*A*c**4+8*B*c**2-3*A**2)
eq('e3 monic u equation',u**2+4*c**3*u+sp.Rational(8,3)*c**6-sp.Rational(8,3)*B)
eq('e3 boundary A',A.subs(u,0)-c**4)
eq('e3 boundary B',B.subs(u,0)-c**6)
eq('e3 boundary field generator B/A',sp.cancel(B.subs(u,0)/A.subs(u,0))-c**2)
check('e3 origin is rank zero',all(v.subs({u:0,c:0})==0 for v in [sp.diff(A,u),sp.diff(A,c),sp.diff(B,u),sp.diff(B,c)]))
# Exact elimination is an independent check of the hand monic relation.
res=sp.resultant(X-A,Y-B,u)
R=c**8-6*X*c**4+8*Y*c**2-3*X**2
eq('resultant matches degree-eight monic equation',res-R/8)
check('degree-eight polynomial is primitive linear in Y',sp.degree(sp.gcd(8*c**2,c**8-6*X*c**4-3*X**2),c)==0)
source_B=sp.expand(B.subs({u:1/x,c:x**4*t+x},simultaneous=True))
check('e3 control fails source membership',not source_B.is_polynomial(x,t))
check('subtracting the retained pole restores polynomiality',(source_B-sp.Rational(3,8)/x**2).is_polynomial(x,t))

report={'status':'PASS','checks_passed':len(checks),'sympy':sp.__version__,
        'scope':'Exact identities and countercontrols only; no W16 closure or independent review.',
        'checks':checks}
Path(__file__).with_suffix('.checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k!='checks'},indent=2))

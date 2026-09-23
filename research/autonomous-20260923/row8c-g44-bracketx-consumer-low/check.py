#!/usr/bin/env python3
"""Exact independent bracket oracle and finite auxiliary endpoint census.
The decisive control is verified directly in Q[r]/(h), not by trusting
Singular's Groebner basis or asserting patch/repository agreement.
"""
import json
from math import gcd
from pathlib import Path
import sympy as s
r,z,X,Y,x,y=s.symbols('r z X Y x y')
h=1291756832812537*r**2-314828451840*r+150994944

def red(v):
    return s.rem(s.Poly(s.expand(v),r),s.Poly(h,r),domain=s.QQ).as_expr()
a=[s.Integer(1),s.Integer(1),(7084757953*r+21585920)/61274752,
   (3334979739*r+2945024)/45956064,(23873143*r+6144)/1436127,r]
b=[s.Integer(1)]
for n in range(1,9):
    b.append(red(-sum((2*(n-i)-3*i-1)*a[i]*b[n-i]
                     for i in range(1,min(n,5)+1))/(2*n-1)))
A=sum(v*z**i for i,v in enumerate(a)); B=sum(v*z**i for i,v in enumerate(b))
p=x*y*A.subs(z,x*y**3); q=x*B.subs(z,x*y**3)
J=s.Poly(s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)+x),x,y)
assert all(red(c)==0 for c in J.coeffs())
assert red(b[-1])!=0
assert s.gcd(h,s.Poly(b[-1],r).as_expr())==1
assert s.discriminant(h,r)<0 and h.subs(r,0)!=0
# Deliberately wrong sign and changed constant term must fail.
assert red(s.Poly(s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x)-x),x,y).coeff_monomial(x))!=0
badq=q+x
badJ=s.Poly(s.expand(s.diff(p,x)*s.diff(badq,y)-s.diff(p,y)*s.diff(badq,x)+x),x,y)
assert any(red(c)!=0 for c in badJ.coeffs())
# Independent direct Laurent auxiliary oracle, c0=1.
t=X**3*Y; R=X**-6*(t-1)**16; S=X**-9*(t-1)**24
F=-s.Rational(1,26)*X**-2*(t-1)
br=lambda f,g:s.diff(f,X)*s.diff(g,Y)-s.diff(f,Y)*s.diff(g,X)
assert s.cancel(br(F,R)-R)==0
assert s.cancel(br(F,S)-s.Rational(3,2)*S)==0
assert s.cancel(br(R,S))==0
aligned=[]
for bb in range(8):
    for aa in range(4*bb-10,(21*bb-1)//8+1):
        D=21*bb-8*aa; g=gcd(21-aa,8-bb)
        if aa!=bb and 13*g%D==0: aligned.append((aa,bb))
assert aligned==[(5,2),(13,5)]
for aa,bb in aligned:
    subsequent=[]
    for b2 in range(bb):
        for a2 in range((8*b2-1)//3+1,(aa*b2-1)//bb+1):
            subsequent.append((a2,b2))
    assert not subsequent
result={'field_polynomial':str(h),'a':[str(v) for v in a],
        'b':[str(v) for v in b],'bracket':'-x',
        'degrees':[22,33],'x_degrees':[6,9],
        'top_forms':['a5*x^6*y^16','b8*x^9*y^24'],
        'aligned_start_auxiliary_candidates':aligned,
        'extra_start_XY_candidate':[-3,0],
        'oracle':'direct bivariate differentiation over Q[r]/h',
        'mutated_controls':'wrong bracket sign and q+x rejected'}
Path(__file__).with_name('control.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS: exact quadratic-field polynomial bracket -x; degrees (22,33), columns (6,9); both mutations rejected; auxiliary and endpoint checks passed.')

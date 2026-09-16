#!/usr/bin/env python3
"""Exact calibrations for R14-P2. They do not prove unrestricted JC2.
Prediction: the normal sextic cover branches only on y^2-x^3;
the monogenic order has an extra discriminant factor y^4.
"""
import hashlib
import json
import platform
from pathlib import Path
import sympy as s

x,y,u,v,t,z=s.symbols('x y u v t z')
checks=[]
def zero(label, expression):
    value=s.cancel(s.expand(expression))
    if value != 0:
        raise AssertionError((label,str(value)))
    checks.append(label)

X=u**2+2*v**2
Y=u**3+3*u*v**2
Delta=y**2-x**3
f=v**6+s.Rational(3,2)*x*v**4+Delta/2
zero('sextic equation', f.subs({x:X,y:Y}))
zero('mixed pullback', Y**2-X**3+v**4*(3*u**2+8*v**2))
zero('cover Jacobian',s.det(s.Matrix([X,Y]).jacobian([u,v]))+12*v**3)
zero('recover u',Y-u*(X+v**2))

B=[s.Integer(1),u,u**2,v,u*v,u**2*v]
G=s.groebner([v**2-(x-u**2)/2,u**3-3*x*u+2*y],v,u,domain=s.QQ[x,y])
def reduce_g(expr):
    return G.reduce(s.expand(expr))[1]
def vector(expr):
    p=s.Poly(reduce_g(expr),u,v)
    return s.Matrix([p.coeff_monomial(b) for b in B])
def mult(expr):
    return s.Matrix.hstack(*[vector(expr*b) for b in B])
U=mult(u); T=mult(v); I=s.eye(6)
for label,M in [('commuting',U*T-T*U),('cubic',U**3-3*x*U+2*y*I),('quadratic',2*T**2+U**2-x*I)]:
    for a in M:
        zero('matrix '+label,a)
M=[I,U,U**2,T,U*T,U**2*T]
tr=s.Matrix([[s.trace(a*b) for b in M] for a in M])
disc_normal=s.factor(tr.det())
disc_power=s.factor(s.discriminant(f,v))
transition=s.Matrix.hstack(*[vector(v**i) for i in range(6)])
index=s.factor(transition.det())
zero('discriminant index identity',disc_power-disc_normal*index**2)
zero('normal discriminant',disc_normal-373248*(x**3-y**2)**3)
zero('power discriminant',disc_power-1458*y**4*(x**3-y**2)**3)
# Independent reduction oracle: first eliminate powers v^2, then monic u^3.
def reduce_direct(expr):
    p=s.Poly(s.expand(expr),v)
    acc=0
    for (j,),c in p.terms():
        acc += c*v**(j%2)*((x-u**2)/2)**(j//2)
    return s.rem(s.expand(acc),u**3-3*x*u+2*y,u)
for a in B:
    for b in B:
        zero('independent multiplication reduction',reduce_g(a*b)-reduce_direct(a*b))

DP=lambda F:s.diff(F,u)*(-u/(2*v**2))+s.diff(F,v)*(u**2+v**2)/(4*v**3)
DQ=lambda F:s.diff(F,u)/(3*v**2)-s.diff(F,v)*u/(6*v**3)
for name,actual,expected in [('DP X',DP(X),1),('DP Y',DP(Y),0),('DQ X',DQ(X),0),('DQ Y',DQ(Y),1)]:
    zero(name,actual-expected)
for w in [u,v]:
    zero('extended commutator',DP(DQ(w))-DQ(DP(w)))
    zero('Euler extension',2*X*DP(w)+3*Y*DQ(w)-w)
zero('negative eigenfunction',2*X*DP(1/v)+3*Y*DQ(1/v)+1/v)
# Negative controls at poles use reduced numerators, not numerical samples.
assert s.cancel(DQ(v)) == -u/(6*v**3)
checks.append('DQ normalization pole order three')
h=z**2+2; k=z**3+3*z
zero('Wronskian',3*s.diff(h,z)*k-2*h*s.diff(k,z)+12)
zero('contact defect',k**2-h**3+3*z**2+8)

# Mandatory two formal charts: equal coefficients do not remove mixed branch.
rootjet=sum(s.binomial(s.Rational(1,2),j)*(x*y)**j for j in range(8))
zero('x-adic square root jet',s.series(rootjet**2-1-x*y,x,0,8).removeO())
zero('y-adic square root jet',s.series(rootjet**2-1-x*y,y,0,8).removeO())
# For theta^2=1+xy, 2theta D_x(theta)=y and 2theta D_y(theta)=x.

# Current characteristic-zero dimension-three discriminator, source in note.
a,b,c=s.symbols('a b c')
F=s.Matrix([(1+a*b)**3*c+b**2*(1+a*b)*(4+3*a*b),
            b+3*a*(1+a*b)**2*c+3*a*b**2*(4+3*a*b),
            2*a-3*a*a*b-a**3*c])
JF=F.jacobian([a,b,c])
zero('3D Keller determinant',JF.det()+2)
points=[(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),(-1,s.Rational(3,2),s.Rational(13,2))]
for p in points:
    for value,expected in zip(F.subs(dict(zip([a,b,c],p))),[-s.Rational(1,4),0,0]):
        zero('3D exact collision',value-expected)
# The adjugate formula gives a polynomial frame and its dual identities.
frame=-JF.adjugate()/2
for value in JF*frame-s.eye(3):
    zero('3D polynomial dual frame',value)
for i in range(3):
    for j in range(i+1,3):
        bracket=frame[:,j].jacobian([a,b,c])*frame[:,i]-frame[:,i].jacobian([a,b,c])*frame[:,j]
        for value in bracket:
            zero('3D commuting frame',value)

result={'status':'PASS','scope':'finite exact controls, not a universal JC2 proof',
        'python':platform.python_version(),'sympy':s.__version__,
        'assertions':len(checks),'normal_discriminant':str(disc_normal),
        'power_basis_discriminant':str(disc_power),'basis_change_determinant':str(index),
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(result,indent=2))

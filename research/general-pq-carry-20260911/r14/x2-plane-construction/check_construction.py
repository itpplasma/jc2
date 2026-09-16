#!/usr/bin/env python3
"""Exact identities for the nonlinear-fibre and rational-plane construction."""
import hashlib
import json
from pathlib import Path
import sympy as s

X,Y,T,lam,C,t,v,x,y,z=s.symbols('X Y T lam C t v x y z')
checks=[]
def zero(name,e):
    assert s.cancel(s.expand(e))==0,(name,e)
    checks.append(name)
P=X*((X+lam)*Y-X)/(3*Y**2)
Q=(2*X*Y*(Y+2)-lam*Y**2)/(3*X**2)
zero('all-lambda constant Jacobian',s.det(s.Matrix([P,Q]).jacobian([X,Y]))-s.Rational(2,3))
# The relative density must be transported, not assumed constant natively.
chart=s.Matrix([1/x,1/(1+x*y)])
zero('relative-volume coordinate Jacobian',chart.jacobian([x,y]).det()-1/(x*(1+x*y)**2))
native=s.Matrix([1/X,X/Y-X,5*X**2-3*X**2/Y-Q*X**3])
u=1+x*y
F=s.Matrix([u**3*z+y**2*u*(4+3*x*y),y+3*x*u**2*z+3*x*y**2*(4+3*x*y),2*x-3*x*x*y-x**3*z])
for i,want in enumerate([P,lam,Q]):
    zero(f'native lift component {i}',F[i].subs(dict(zip([x,y,z],native)),simultaneous=True)-want)
for i,want in enumerate([X,Y]):
    zero(f'native chart inverse {i}',chart[i].subs(dict(zip([x,y,z],native)),simultaneous=True)-want)
# Arbitrary-H proof identities, checked with a formal value and derivative.
H,Hprime=s.symbols('H Hprime')
Delta=16-12*lam*C+12*C*H
zero('repeated-root value identity',Delta.subs(lam,H+C*Hprime)-(16-12*C**2*Hprime))
zero('quadratic discriminant',s.discriminant(3*C*t*t-4*t+lam-H,t)-Delta)
zero('shear graph equation',4*t+2*v-3*C*t*t+H-lam-(2*v-(lam-H-4*t+3*C*t*t)))
P0=s.cancel(P.subs(lam,0));Q0=s.cancel(Q.subs(lam,0))
zero('cubic field-degree identity',27*P0*Q0**2-4*(Y-1)*(Y+2)**2)
zero('field chart inverse',2*Y*(Y+2)/(3*Q0)-X)
A=s.Rational(4,27)*(Y-1)*(Y+2)**2
B=s.Rational(2,9)*T*(Y-1)*(Y+2)
zero('polynomialised first component',(P0*Q0**2).subs(X,T*Y)-A)
zero('polynomialised second component',(P0*Q0).subs(X,T*Y)-B)
zero('polynomialised determinant',s.det(s.Matrix([A,B]).jacobian([T,Y]))+s.Rational(8,81)*Y*(Y-1)*(Y+2)**2)
zero('polynomialisation Jacobian chain',s.det(s.Matrix([A,B]).jacobian([T,Y]))+s.Rational(2,3)*Y*A)
f=s.Rational(4,27)*(Y**3+3*Y**2-4)
V=-1/Q0
zero('symplectic chart first coordinate',P0*Q0**2-f)
zero('symplectic chart second coordinate',-s.Rational(3,2)*V-X/s.diff(f,Y))
zero('triangular rational determinant',s.det(s.Matrix([f,X/s.diff(f,Y)]).jacobian([Y,X]))-1)
pts=[(-s.Rational(30,49),-s.Rational(9,7)),(s.Rational(48,49),-s.Rational(18,7)),(s.Rational(80,49),s.Rational(6,7))]
for i,pt in enumerate(pts):
    sub={X:pt[0],Y:pt[1]}
    zero(f'generic collision P {i}',P0.subs(sub)+s.Rational(1600,9261))
    zero(f'generic collision Q {i}',Q0.subs(sub)-1)
    assert all(g.subs(sub)!=0 for g in [X,Y,Y+2,P0,Q0])
    checks.append(f'all chart denominators survive {i}')
print(json.dumps({'status':'PASS','checks':len(checks),'names':checks,'sympy':s.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2))

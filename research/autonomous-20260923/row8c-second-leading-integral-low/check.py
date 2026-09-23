#!/usr/bin/env python3
"""Exact finite controls; rational-normalization residue is independent oracle."""
import sympy as s
x, y, t, B, w = s.symbols('x y t B w')
h0, h1, h2 = s.symbols('h0 h1 h2')
Bx = x**3*y**2
S = x*(1-Bx)+(x**2*y)**3*(Bx-1)**2
P = S**2-y
a = B**6*(B-1)**4
b = -2*B**4*(B-1)**3
chart = s.expand(P.subs({x:B/t**2,y:t**3/B}, simultaneous=True))
assert s.factor(chart.coeff(t,-6)-a)==0
assert s.factor(chart.coeff(t,-5)-b)==0
u = B*w**2
# In K=C(w), B=w^3+1.
norm = lambda e: s.factor(e.subs(B,w**3+1))
assert norm(u**6-a)==0
v2 = b*u**2/(6*a)
assert norm(v2+w/3)==0
# Root inversion: coefficient of z in P*(z^6)=1 after t=u*z+v*z^2.
z, U, V, aa, bb = s.symbols('z U V aa bb', nonzero=True)
first = s.diff(aa/(U+V*z)**6+z*bb/(U+V*z)**5,z).subs(z,0)
assert s.factor(first.subs(V,bb*U**2/(6*aa)))==0
corr = s.Rational(3,2)*x**4*y*(Bx-1)**4
ct = s.factor(corr.subs({x:B/t**2,y:t**3/B},simultaneous=True))
assert s.factor(ct-s.Rational(3,2)*B**3*(B-1)**4/t**5)==0
hnew=s.factor((b+ct*t**5)/(B**3*(B-1)**3))
assert s.factor(hnew+(B+3)/2)==0
assert 3*s.diff(hnew,B).subs(B,0)==hnew.subs(B,0)
svar, W = s.symbols('s W')
ce=s.factor(ct.subs(B,1+t*svar))
cm=s.factor(ct.subs(B,1+t**2*W))
assert s.limit(t*ce,t,0)==s.Rational(3,2)*svar**4
assert s.limit(cm/t**3,t,0)==s.Rational(3,2)*W**4
# Independent oracle: rational differentials on the explicit w-line.
omega1=3*w**4
assert s.diff(3*w**5/5,w)==omega1
omega2=-w**3/(w**3+1)
assert s.residue(omega2,w,-1)==s.Rational(1,3)
general_h=h0+h1*B+h2*B**2
omega_general=norm(general_h*w/(6*B**2))*3*w**2
assert s.factor(s.residue(omega_general,w,-1)-(h0/18-h1/6))==0
omega_fixed=norm(hnew*w/(6*B**2))*3*w**2
primitive_fixed=-w**4/(4*(w**3+1))
assert s.factor(s.diff(primitive_fixed,w)-omega_fixed)==0
# A free higher coefficient satisfying GI2 still admits the explicit primitive.
hpass=h0*(1+B/3)+h2*B**2
omega_pass=norm(hpass*w/(6*B**2))*3*w**2
primitive_pass=h0*w**4/(6*(w**3+1))+h2*w**4/8
assert s.factor(s.diff(primitive_pass,w)-omega_pass)==0
print('PASS exact original layers and inverse coefficient')
print('PASS correction preserves E-leading and M restriction (orders -1,+3)')
print('PASS independent rational-normalization oracle: old residue=1/3')
print('PASS symbolic residue=h0/18-h1/6 and corrected primitives')

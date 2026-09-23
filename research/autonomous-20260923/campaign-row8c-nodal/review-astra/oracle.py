import sympy as s
c,u,z=s.symbols('c u z'); f=c+s.Rational(2,3)
P=u*u+f; Q=u**3+s.Rational(3,2)*c*u
J=s.det(s.Matrix([[s.diff(P,c),s.diff(P,u)],[s.diff(Q,c),s.diff(Q,u)]]))
H=s.cancel((Q**2-P*(P-1)**2)/f)
cz=(2-z*z)/3; uz=(2*z-2/z)/3
sub=lambda a:s.factor(a.subs({c:cz,u:uz}))
tz=s.cancel(sub(Q/(P-1))); fz=sub(f)
assert sub(H)==0
left=s.factor(sub(J)*(tz*tz-1)*s.diff(fz,z))
right=s.factor(fz*sub(s.diff(H,u))*s.diff(tz,z))
assert s.factor(left-right)==0
assert (left+right).subs(z,3)==s.Rational(560,81)
# Independent direct tangent evaluation, using the actual parametrization.
assert s.factor(sub(P)-tz**2)==0
assert s.factor(sub(Q)-(tz**3-tz))==0
print('PASS: direct polynomial determinant, pullback factorization, normalization, and differential sign for all z')
print('at z=3: left=right=',left.subs(z,3),'wrong-sign residual=',(left+right).subs(z,3))

# Exact checks for the controls in proof.md (sympy), plus a numeric cross-check.
import sympy as sp
from fractions import Fraction
x,y,z,w=sp.symbols('x y z w')
# Fold cusp W=(z^3+wz,w): residual component D of W^-1(disc) is {(-2z,-3z^2)}
W=lambda a,b:(a**3+b*a,b)
print('fold: W(-2z,-3z^2)-W(z,-3z^2) =',[sp.expand(p-q) for p,q in zip(W(-2*z,-3*z**2),W(z,-3*z**2))])
print('fold: crit 3z^2+w at D point (-2z,-3z^2):',sp.expand(3*(2*z)**2-3*z**2),'(zero only at z=0)')
# RK: G = tau2 o S o tau2, tau2(x,y)=(x^2, y/(2x)), S(u,v)=(u+v^2,v)
t2=lambda a,b:(a**2,b/(2*a)); S=lambda a,b:(a+b**2,b)
G=t2(*S(*t2(x,y)))
print('RK Jac =',sp.simplify(sp.Matrix(G).jacobian([x,y]).det()))
c=sp.I*sp.sqrt(2)
s_,t_=[sp.simplify(e.subs(y,c*x**2)) for e in G]
print('RK on D+={y=i sqrt2 x^2}: s=',s_,' t=',t_,' 16 s t^4 =',sp.simplify(16*s_*t_**4))
# numeric cross-check with exact rationals (Fraction) at x=3/7 on D-: y=-c x^2 is complex; use Gaussian check via sympy Rational
xv=sp.Rational(3,7); pt=[sp.nsimplify(e.subs({x:xv,y:-c*xv**2})) for e in G]
print('RK numeric D- point: 16 s t^4 =',sp.simplify(16*pt[0]*pt[1]**4))

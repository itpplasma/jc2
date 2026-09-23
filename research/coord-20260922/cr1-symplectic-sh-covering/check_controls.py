# Exact checks of the control facts used in proof.md (sympy; oracle 2 = finite differences
# replaced by exact Fraction evaluation of a hand-coded Jacobian at random rational points).
import sympy as sp, random
from fractions import Fraction as Fr
x,y,z,w,u,v=sp.symbols('x y z w u v')
ok=True
# PP: F(x,y)=(y^2-x^3, x) on C x C*_y
PP=sp.Matrix([y**2-x**3,x]); jPP=sp.expand(PP.jacobian([x,y]).det()); print('PP jac',jPP); ok&=(jPP==-2*y)
# fibre over (u,v): x=v, y^2=u+v^3 -> two points iff u+v^3 != 0
sol=sp.solve([y**2-x**3-u, x-v],[x,y],dict=True); print('PP fibre',sol); ok&=(len(sol)==2)
# fold W=(z^3+wz, w): jacobian 3z^2+w, discriminant 4w^3+27a^2
W=sp.Matrix([z**3+w*z,w]); jW=sp.expand(W.jacobian([z,w]).det()); print('fold jac',jW); ok&=(jW==3*z**2+w)
a=sp.symbols('a'); print('fold disc',sp.factor(sp.discriminant(z**3+w*z-a,z)))
# RK G1 (research/coord-20260922/r1-rk-controls-t123): Jacobian identically 1
s=(4*x**4+y**2)**2/(16*x**4); t=x*y/(4*x**4+y**2)
jG=sp.simplify(sp.Matrix([s,t]).jacobian([x,y]).det()); print('G1 jac',jG); ok&=(jG==1)
# oracle 2: hand Jacobians evaluated exactly at random rationals
random.seed(1)
for _ in range(5):
    X,Y=Fr(random.randint(1,9),random.randint(1,9)),Fr(random.randint(-9,9),random.randint(1,9))
    # G1 hand partials: s=(4X^4+Y^2)^2/(16X^4), t=XY/(4X^4+Y^2)
    q=4*X**4+Y**2
    s_x=(2*q*16*X**3*16*X**4-q*q*64*X**3)/(256*X**8); s_y=2*q*2*Y/(16*X**4)
    t_x=(Y*q-X*Y*16*X**3)/q**2; t_y=(X*q-X*Y*2*Y)/q**2
    ok&=(s_x*t_y-s_y*t_x==1)
    ok&=((-3*X**2)*0-2*Y*1==-2*Y)  # PP: det[[u_x,u_y],[v_x,v_y]]=(-3X^2)(0)-(2Y)(1)
# 3D control (docs/control-normalization.md Thm C): Jacobian -2, three points over (-1/4,0,0)
h=1+x*y; A=h**3*z+y**2*h*(4+3*x*y); B=y+3*x*h**2*z+3*x*y**2*(4+3*x*y); Cc=2*x-3*x**2*y-x**3*z
j3=sp.expand(sp.Matrix([A,B,Cc]).jacobian([x,y,z]).det()); print('3D jac',j3); ok&=(j3==-2)
for P in [(0,0,Fr(-1,4)),(1,Fr(-3,2),Fr(13,2)),(-1,Fr(3,2),Fr(13,2))]:
    X,Y,Z=P; H=1+X*Y
    img=(H**3*Z+Y**2*H*(4+3*X*Y), Y+3*X*H**2*Z+3*X*Y**2*(4+3*X*Y), 2*X-3*X**2*Y-X**3*Z)
    ok&=(img==(Fr(-1,4),0,0))
print('ALL OK' if ok else 'FAIL')

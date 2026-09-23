#!/usr/bin/env python3
"""C45 checks (exact, sympy). (i) Thm 2.20 clause (8) arithmetic for chain A0=(12,33)->A1=(11/3,8);
(ii) swapped-frame auxiliary: F in L(1)=C[X^+-1,Y] of eta=(-1,3)-weight 2 is c X^-2 + X Y h(X^3 Y); c=0 forced
and deg h=7 forced, for GENERIC face Y^2 q(X^3 Y) with q(0)!=0; (iii) E1 chart: Z=Y+b3 X^-2 has nu(Z)=3 and
residue of X^3 Z = L-b2-2 b3 lam (transcendental), given u=z^3 L - z^5 beta(1/z), deg beta<=3, X=1/z+lam."""
import sympy as sp
from fractions import Fraction as Fr
# (i)
A0=(Fr(12),Fr(33)); A1=(Fr(11,3),Fr(8)); m=2
d=(A0[0]-A1[0],A0[1]-A1[1]); assert d[1]==3*d[0]            # direction (3,-1)
rho,sig=3,-1; ml=A1[1]*m; k0=(A1[0]-(ml/m)*Fr(-sig,rho))*m
print("(i) m_lambda =",ml," k0 =",k0," l1 = lcm(3,1) = 3")
for b in range(0,67,3):
    st=(2+Fr(b,3),b)
    if st[0]-st[1]>0: print("    st candidate with v_(1,-1)>0:",st," A0' =",(st[0]/2,st[1]/2))
print("    face with m_lambda=22 would give A1 =",(1+Fr(22,2)*Fr(1,3),Fr(22,2)))
# (ii)
X,Y,t,c=sp.symbols('X Y t c'); qs=sp.symbols('q0:23')
q=sum(qs[i]*t**i for i in range(23)); R=Y**2*q.subs(t,X**3*Y)
for k in range(0,10):
    F=X*Y*(X**3*Y)**k
    br=sp.expand(sp.diff(F,X)*sp.diff(R,Y)-sp.diff(F,Y)*sp.diff(R,X))
    # coefficient of top monomial Y^2 t^(k+22) relative to q22
    top=sp.expand(br).coeff(X,66+3*k).coeff(Y,24+k)
    print(f"(ii) [X Y t^{k}, R] top coeff / q22 =",sp.simplify(top/qs[22])) 
brc=sp.expand(sp.diff(c*X**-2,X)*sp.diff(R,Y))
print("(ii) [c X^-2,R] lowest-t term (Y^2 t^-1 coeff):",sp.factor(sp.expand(brc*X**3/Y).subs(X,0)) if False else
      sp.factor(sp.expand(brc/(Y**2)).subs(Y,t/X**3).expand().coeff(t,-1)))
# (iii)
z,L,lam,b0,b1,b2,b3=sp.symbols('z L lam b0 b1 b2 b3')
u=z**3*L-z**5*(b0+b1/z+b2/z**2+b3/z**3); Xz=1/z+lam
Z=sp.series(u+b3/Xz**2,z,0,5).removeO()
print("(iii) Z low terms:",sp.collect(sp.expand(Z),z).coeff(z,2),"| z^3:",sp.expand(Z).coeff(z,3))
print("(iii) X^2 Y residue (unsheared):",sp.limit(sp.expand(u)*Xz**2,z,0))

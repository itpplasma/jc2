#!/usr/bin/env python3
"""Exact scoped replay for R27 note 17. Not a JC2 proof."""
import sympy as s

u,w,a,ss=s.symbols("u w a ss")
c0,c1,c2,d=s.symbols("c0 c1 c2 d")
C0,C1,C2=s.symbols("C0 C1 C2")

# Reconstruct packet-13 coefficients from A0=(u-a)^5(u-a-1).
Aglob=s.expand((u-a)**5*(u-a-1))
P=s.Poly(Aglob,u)
aa=[P.coeff_monomial(u**i) for i in range(7)]
a0,a1,a2,a3,a4,a5=aa[:6]

Cglob=s.expand(c0+c1*u+c2*u**2-2*a4*u**3-2*a5*u**4-2*u**5)
Eglob=s.expand(u**4+a5*u**3+a4*u**2-(c2+a3)*u-(c1+a2))

Cloc=s.Poly(s.expand(Cglob.subs(u,w+a)),w)
Eloc=s.Poly(s.expand(Eglob.subs(u,w+a)),w)

# Triangular reparameterization by the first three Taylor coefficients of C.
sol_c2=s.solve(s.Eq(Cloc.coeff_monomial(w**2),C2),c2)[0]
sol_c1=s.solve(s.Eq(Cloc.coeff_monomial(w),C1),c1)[0].subs(c2,sol_c2)
sol_c0=s.solve(s.Eq(Cloc.coeff_monomial(w**0),C0),c0)[0].subs({c2:sol_c2,c1:sol_c1})

Cl=s.expand(Cloc.as_expr().subs({c2:sol_c2,c1:sol_c1,c0:sol_c0}))
El=s.expand(Eloc.as_expr().subs({c2:sol_c2,c1:sol_c1,c0:sol_c0}))

targetC=(C0+C1*w+C2*w**2-2*a*(a+1)*w**3+2*(a+1)*w**4-2*w**5)
targetE=(-C1+a*C2+a**4)+(-C2-2*a**3-a**2)*w+a*(3*a+2)*w**2-(2*a+1)*w**3+w**4
assert s.expand(Cl-targetC)==0
assert s.expand(El-targetE)==0

# B0=0, so lambda=d is nonzero. After C0=C1=0 compute the exact resultant.
A=w**5*(w-1)
C=s.expand(targetC.subs({C0:0,C1:0}))
E=s.expand(targetE.subs({C0:0,C1:0}))
Psi=s.expand(A+ss**2*C+ss**3*d+ss**4*E)
F=s.diff(Psi,w)
G=s.expand(4*Psi-ss*s.diff(Psi,ss))
R=s.Poly(s.expand(s.resultant(F,G,w)),ss)
for k in range(12):
    assert s.expand(R.coeff_monomial(ss**k))==0
assert s.expand(R.coeff_monomial(ss**12)+12500*d**4)==0

print("PASS translated [5,1] B0=0 exclusion")
print("after C0=C1=0: Res_w(F,G)=-12500*d^4*s^12+O(s^13), d=lambda!=0")

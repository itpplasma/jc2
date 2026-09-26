"""Reviewer cross-checks for bb7 Thm OC (independent of check_o.py).
(1) OC(c): all monomials f^i u^j (i,j>=0) of v_N-weight -6 / -9 (weights 4,-19); generic Jacobian of such forms has no constant term.
(2) (T): twig thinness a=w1+w2 from toric rays, toric neighbour relations, and adjunction sum_nbrs a - #nbrs = k a - 2.
(3) OC(a) consistency with NON-constant A0(u): chart P=u^-2(A0+u^7 w^3), Q=u^-3, A0=1+b1 u+b0 u^2 (so P|M=t^2+b1 t+b0, Q|M=t^3, t=1/u).
    h=Res_t(P-(t^2+b1t+b0),Q-t^3) (equation of C_1). Checks: (2,3)-initial form of h, ord_u / ord_w of F^*h and F^*(e^6 h),
    predicted by the monomial (1,7) valuation in (e,h') at p (h'=e^6 h): ord_u F^*h' = 7, ord_w = 3 (e_M=3).
(4) (V) arithmetic: a(D) in {2,-1,-4,-15} vs -5*o."""
import random, sympy as sp
f,u,w,t,P,Q = sp.symbols('f u w t P Q')
# (1)
ok=True
for wt in (-6,-9):
    mons=[(i,j) for j in range(0,60) for i in range(0,400) if 4*i-19*j==wt]
    print("weight",wt,"monomials (first 4):",mons[:4],"contains f or u:",(1,0) in mons or (0,1) in mons)
    ok &= (1,0) not in mons and (0,1) not in mons
m6=[(i,j) for j in range(0,12) for i in range(0,80) if 4*i-19*j==-6]
m9=[(i,j) for j in range(0,12) for i in range(0,80) if 4*i-19*j==-9]
rnd=random.Random(7)
A=sum(rnd.randint(1,99)*f**i*u**j for i,j in m6); B=sum(rnd.randint(1,99)*f**i*u**j for i,j in m9)
J=sp.expand(sp.diff(A,f)*sp.diff(B,u)-sp.diff(A,u)*sp.diff(B,f))
c0=sp.Poly(J,f,u).coeff_monomial(1)
print("(1) generic J(in P,in Q) constant term:",c0," min u-degree:",min(m[1] for m in sp.Poly(J,f,u).monoms()))
ok &= (c0==0)
# (2)
rays={'E1':(-1,3),'E2':(0,-1),'E3':(1,-5),'N':(4,-19)}
a={k:v[0]+v[1] for k,v in rays.items()}
print("(2) toric thinness:",a)
add=lambda x,y:(x[0]+y[0],x[1]+y[1])
ok &= add(rays['E1'],rays['E3'])==(0,-2) and add(rays['E2'],rays['N'])==(4,-20)
aM=a['E1']*1-2-a['E2']+2   # E1(-1): a_M + a_E2 - 2 = 1*a_E1 - 2
chk=[a['E2']+a['N']-2==4*a['E3']-2, a['E1']+a['E3']-2==2*a['E2']-2, aM==3, a['E1']-1==1*aM-2]
print("(2) adjunction relations E3,E2,E1(a_M),Mbar:",chk,"a_M=",aM); ok &= all(chk)
# (3)
b1,b0=sp.Rational(3,7),sp.Rational(-5,2)
h=sp.resultant(P-(t**2+b1*t+b0),Q-t**3,t)
hp=sp.Poly(sp.expand(h),P,Q)
init=[(mm,c) for mm,c in zip(hp.monoms(),hp.coeffs()) if -2*mm[0]-3*mm[1]==min(-2*x-3*y for x,y in hp.monoms())]
print("(3) h (2,3)-initial form:",init)
A0=1+b1*u+b0*u**2
Fh=sp.together(h.subs({P:u**-2*(A0+u**7*w**3),Q:u**-3}))
num,den=sp.fraction(sp.factor(Fh))
nu=sp.Poly(sp.expand(num),u,w); du=sp.Poly(sp.expand(den),u,w)
ordu=min(m[0] for m in nu.monoms())-min(m[0] for m in du.monoms())
ordw=min(m[1] for m in nu.monoms())-min(m[1] for m in du.monoms())
print("(3) ord_u F^*h =",ordu," ord_w F^*h =",ordw," => ord_u F^*(e^6 h) =",ordu+6)
ok &= (ordu+6==7 and ordw==3)
# (4)
print("(4) twig a-values equal to -5o for o>=1:",[(d,x) for d,x in a.items() if x<0 and x%5==0 and d!='N'],
      " N: -15=-5o -> o=3, (p_N,q_N)=(6,9), p_N+q_N=15")
print("ALL", "PASS" if ok else "FAIL")

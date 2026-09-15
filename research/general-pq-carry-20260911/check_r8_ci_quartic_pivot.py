#!/usr/bin/env python3
"""Checker for r8-ci-quartic-pivot-gpt-5-6-sol-20260916.md.
Predictions frozen before the checks:
P1. Interior one-mode recurrence gives the displayed A1,A2,A3 and Gamma4.
P2. In strip variables x=2r-d, s=2d-3r, the interior conjugate norm has
    strictly positive coefficients after s=2+v.
P3. At s=1 the actual b pivot plus its source correction has a nonzero norm
    with the displayed positive degree-7 polynomial.
P4. At s=0 the prescribed a_(2d)=0 on c=0 must replace A3; its norm is
    positive after x=2+w.
No Groebner basis, floating point, or finite-degree extrapolation.
"""
import time
import sympy as sp

start=time.monotonic(); count=0

def check(ok,label):
    global count
    if not ok:
        raise AssertionError('FAIL: '+label)
    count+=1
    print('PASS:',label)

th,r,z=sp.symbols('th r z')
d=3*th**2
k=6-8*d
lam=1/(4*(1-2*th))
P=12*th**2-6*th
D=lambda n:(2*k+4*n)*lam-3
Q=1+z

# Interior recurrence from the exact c=0 coefficient equation.
def cz(poly,n):
    return sp.expand(poly).coeff(z,n)
H1=-3*cz(lam*Q**2,1)+sp.Rational(3,8)*cz(Q**4,1)
A1=sp.factor(-H1/D(r))
want1=-3*th/(P-r)
check(sp.cancel(A1-want1)==0,'P1 A1')

L1=lam+A1*z
H2=(k+4*r)*cz(L1**2,2)-3*cz(L1*Q**2,2)+sp.Rational(3,8)*cz(Q**4,2)
A2=sp.factor(-H2/D(2*r))
want2=3*(3*r**2*th-r**2-24*r*th**3+12*r*th**2+144*th**5-144*th**4+36*th**3)/(4*(r-P)**2*(r-P/2))
check(sp.cancel(A2-want2)==0,'P1 A2')

L2=lam+A1*z+A2*z**2
H3=(k+6*r)*cz(L2**2,3)-3*cz(L2*Q**2,3)+sp.Rational(3,8)*cz(Q**4,3)
A3=sp.factor(-H3/D(3*r))
want3=r**3*(2*th-1)*(r+12*th**2-12*th+3)/(2*(r-P)**3*(r-P/2)*(r-P/3))
check(sp.cancel(A3-want3)==0,'P1 A3')

L3=L2+A3*z**3
G4=sp.factor((k+8*r)*cz(L3**2,4)-3*cz(L3*Q**2,4)+sp.Rational(3,8)*cz(Q**4,4))
Phi=(r**4+172*r**3*th**2-138*r**3*th+26*r**3-384*r**2*th**4-48*r**2*th**3+468*r**2*th**2-240*r**2*th+33*r**2-5760*r*th**6+13824*r*th**5-12816*r*th**4+5688*r*th**3-1188*r*th**2+90*r*th+13824*th**8-34560*th**7+34560*th**6-17280*th**5+4320*th**4-432*th**3)
wantG4=3*r**3*Phi/(8*(r-P)**4*(r-P/2)**2*(r-P/3))
check(sp.cancel(G4-wantG4)==0,'P1 interior Gamma4 identity')

# Interior conjugate norm, strip variables.
x,s,v=sp.symbols('x s v', integer=True, nonnegative=True)
prod=sp.expand(Phi*Phi.subs(th,-th))
poly=sp.Poly(prod,th)
norm=sp.Integer(0)
for (m,),c in poly.terms():
    check(m%2==0,'conjugate product even in theta')
    norm += c*(sp.Symbol('dd')/3)**(m//2)
dd=sp.Symbol('dd')
norm=sp.expand(norm).subs(dd,3*x+2*s).subs(r,2*x+s)
shift=sp.Poly(sp.expand(9*norm.subs(s,v+2)),v,x)
check(all(c>0 for c in shift.coeffs()) and len(shift.coeffs())==45,
      'P2 interior norm has 45 strictly positive shifted coefficients')

# Resonance s=1: actual b pivot, not A3.
B3=sp.factor(-H3/(k*lam-sp.Rational(3,2)))
L3b=L2+B3*z**3
G4b=sp.factor((k+8*r)*cz(L3b**2,4)-3*cz(L3b*Q**2,4)+sp.Rational(3,8)*cz(Q**4,4)+B3*(-2*A1+3))
Psi=(63*r**3*th-4*r**3+144*r**2*th**3-492*r**2*th**2+226*r**2*th-12*r**2-5184*r*th**5+8352*r*th**4-4404*r*th**3+756*r*th**2+3*r*th+10368*th**7-17280*th**6+9216*th**5-864*th**4-648*th**3+144*th**2)
wantb=-3*r**3*Psi/(8*th*(r-P)**4*(r-P/2)**2)
check(sp.cancel(G4b-wantb)==0,'P3 source-corrected resonance identity')
xx=sp.symbols('xx', integer=True, positive=True)
ps=sp.expand(Psi.subs(r,2*xx+1)); pp=sp.Poly(sp.expand(ps*ps.subs(th,-th)),th)
nres=0
for (m,),c in pp.terms():
    check(m%2==0,'P3 resonance norm even')
    nres += c*(xx+sp.Rational(2,3))**(m//2)
Qres=218700*xx**7+827772*xx**6+1308879*xx**5+1115588*xx**4+550017*xx**3+155340*xx**2+22887*xx+1314
check(sp.expand(nres+sp.Rational(16,3)*Qres)==0,'P3 exact resonance norm')
check(all(c>0 for c in sp.Poly(Qres,xx).all_coeffs()),'P3 resonance norm polynomial positive')

# Top boundary s=0: a_(3r)=a_(2d)=0 on c=0.
G4top=sp.factor((k+8*r)*cz(L2**2,4)-3*cz(L2*Q**2,4)+sp.Rational(3,8)*cz(Q**4,4))
Xi=(r**3+48*r**2*th**2-60*r**2*th+18*r**2-576*r*th**4+864*r*th**3-396*r*th**2+36*r*th+9*r+3456*th**6-6912*th**5+5184*th**4-1728*th**3+216*th**2)
wanttop=3*r**3*Xi/(8*(r-P)**4*(r-P/2)**2)
check(sp.cancel(G4top-wanttop)==0,'P4 top-boundary identity')
xt=sp.symbols('xt', integer=True, positive=True)
xi=sp.expand(Xi.subs(r,2*xt)); px=sp.Poly(sp.expand(xi*xi.subs(th,-th)),th)
ntop=0
for (m,),c in px.terms():
    check(m%2==0,'P4 top norm even')
    ntop += c*xt**(m//2)
Qtop=1567504*xt**4-1766016*xt**3+783720*xt**2-163296*xt+13689
check(sp.expand(ntop-4*xt**2*Qtop)==0,'P4 exact top-boundary norm')
w=sp.symbols('w', nonnegative=True)
shift_top=sp.Poly(sp.expand(Qtop.subs(xt,w+2)),w)
check(shift_top.all_coeffs()==[1567504,10774016,27807720,31939520,13773913],
      'P4 x=2+w positivity certificate')

# Fixed exact root-factor smoke checks in every case, including resonance/top.
for Dd,Rr in [(7,4),(10,6),(11,7),(12,8),(13,8),(14,9),(16,10)]:
    ss=2*Dd-3*Rr
    if not (Dd/2 < Rr <= 2*Dd/3 and Rr<=Dd-2):
        continue
    for root in (sp.sqrt(sp.Rational(Dd,3)),-sp.sqrt(sp.Rational(Dd,3))):
        if ss==0:
            val=sp.simplify(wanttop.subs({th:root,r:Rr}))
        elif ss==1:
            val=sp.simplify(wantb.subs({th:root,r:Rr}))
        else:
            val=sp.simplify(wantG4.subs({th:root,r:Rr}))
        check(val!=0,f'fixed exact nonzero d={Dd}, r={Rr}, sign={sp.sign(root)}')

print(f'{count} PASS, 0 FAIL in {time.monotonic()-start:.3f} s')

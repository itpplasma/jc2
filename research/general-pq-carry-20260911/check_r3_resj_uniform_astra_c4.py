#!/usr/bin/env python3
"""C4 oracle. Predictions: variable lambda adds 18*y*lambda'/lambda;
the cleared modulus has coefficients 90,18; its value at 0 is nonzero.
The mixed structural control has nonconstant S and fails the original E.
No finite test is a universal solution-locus decision. No Groebner.
"""
import signal,time
import sympy as S
START=time.monotonic(); passed=failed=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
    signal.alarm(55)
def zero(e): return S.cancel(S.expand(e))==0
def check(label,ok):
    global passed,failed
    ok=bool(ok); passed+=ok; failed+=not ok
    print(('PASS ' if ok else 'FAIL ')+label,flush=True)
y,z,H,H1,U,U1,U2,nu,nu1,lam,lam1,b=S.symbols('y z H H1 U U1 U2 nu nu1 lam lam1 b')
V=3*z/4+H*U
V1=3*nu*z/(4*y)+H1*U+H*U1
F0=S.expand(H*(2*V**2-4*y*V*V1-3*z*V+3*z*z/8)-8*y*H1*V**2-2*b*U)
# Build original E using q^2=y*H^2*z; no use of the formula for F0.
A=y*H**2*V
Ap=H**2*V+2*y*H*H1*V+y*H**2*V1
q2=y*H**2*z
B=-b*y/6
E=S.expand(6*(A-q2/4+B)**2-4*y*A*Ap-6*B*B+b*y*q2)
check('F0 from independent original square',zero(E-y*y*H**3*F0))
# Compute eliminated expression from F0, not by copying C3's K formula.
Kraw=S.expand(S.cancel(4*U*F0.subs(H1,(lam*z/y-H*U1)/(3*U))))
check('constant block of Kraw',zero(Kraw.subs(H,0)+8*b*U*U+6*lam*z**3))
dK=S.expand(sum(S.diff(Kraw,var)*value for var,value in
 ((y,1),(z,nu*z/y),(H,H1),(U,U1),(U1,U2),(nu,nu1),(lam,lam1))))
reduced=dK.subs(H,0).subs({H1:lam*z/(3*y*U),b:-3*lam*z**3/(4*U**2)})
pred=lam*z**3/(3*y*U)*(42*y*U1-(63*nu+20*lam+3+18*y*lam1/lam)*U)
check('differentiation retains lambda derivative',zero(reduced-pred))
check('wrong constant-lambda shortcut detected',not zero(pred-pred.subs(lam1,0)))
check('no uncancelled nu derivative or U second derivative',not S.cancel(reduced).has(nu1,U2))
N,Q,Q1,S0,S1=S.symbols('N Q Q1 S0 S1')
nu_expr=N+2*y*Q1/Q; l_expr=S0/Q**2; lp_expr=S1/Q**2-2*S0*Q1/Q**3
bracket=42*y*U1-(63*nu+20*lam+3+18*y*lam1/lam)*U
clear=S.cancel(bracket.subs({nu:nu_expr,lam:l_expr,lam1:lp_expr})*Q**2*S0)
L=42*y*Q**2*S0*U1-((63*N+3)*Q**2*S0+90*y*Q*Q1*S0+18*y*Q**2*S1+20*S0**2)*U
check('cleared mixed modulus',zero(clear-L))
# Recompute origin row from E/y^2 with the first allowed coefficient.
w,FN,gN=S.symbols('w FN gN')
F=b+FN*w
original_reduced=2*F**2-4*F*N*FN*w-2*b*F-3*gN*w*F+S.Rational(3,8)*gN*gN*w*w+S.Rational(3,2)*b*gN*w
row=S.expand(original_reduced).coeff(w,1)
fn=S.cancel(-row.subs(FN,0)/S.diff(row,FN))
ratio=S.cancel(N*(fn/gN-S.Rational(3,4)))
check('origin S0/K0^2 from the full row',zero(ratio+3*N*N/(2*(2*N-1))))
check('nonzero constant factor',zero(63*N+3+20*ratio-3*(32*N*N-19*N-1)/(2*N-1)))
check('constant factor positivity for N>=3',zero(32*N*N-19*N-1-(230+173*(N-3)+32*(N-3)**2)))
n,t,k=S.symbols('n t k')
check('degree of S from full leading degree',zero((2*(k+n+t)-2)-(2*k-2+2*n)-2*t))
check('degree of L',zero((2*k-1-n+2*t)+4*t-(2*k-1-n+6*t)))
# Explicit mixed profile, both leading roots. These are non-solutions.
fd=lambda aa,dd:(6-8*dd)*aa*aa-3*aa+S.Rational(3,8)
def square(aa,qq,bb=1):
    BB=-bb*y/6
    return S.expand(6*(aa-qq**2/4+BB)**2-4*y*aa*S.diff(aa,y)-6*BB**2+bb*y*qq**2)
for sign in (-1,1):
    aa=(3+sign*2*S.sqrt(15))/(12-80)
    u=S.cancel(aa-S.Rational(3,4)); hh=y*y+1; qq=y-2
    uu=1-3*y*y+u*y**3; pp=y*y*hh*qq
    aa_poly=3*pp**2/4+y*hh**3*uu
    ss=3*u-24*y+9*u*y*y
    check(f'mixed derivative identity sign={sign}',zero(3*S.diff(hh,y)*uu+hh*S.diff(uu,y)-y*y*ss))
    check(f'S is genuinely nonconstant sign={sign}',S.degree(ss,y)==2)
    check(f'normalized origin data sign={sign}',aa_poly.subs(y,0)==0 and S.diff(aa_poly,y).subs(y,0)==1 and S.diff(aa_poly,y,2).subs(y,0)==0)
    check(f'leading root sign={sign}',zero(fd(S.Poly(aa_poly,y).LC(),5)))
    check(f'H contact quotient nonzero sign={sign}',zero(S.rem(S.cancel(aa_poly/hh**2),hh,y)-S.rem(3*y**4*qq**2/4,hh,y)))
    check(f'K root is regular for A sign={sign}',not zero(aa_poly.subs(y,2)))
    check(f'mixed profile fails E sign={sign}',not zero(square(aa_poly,pp)))
# Explicit nonemptiness of the integer bounds is not polynomial existence.
for kk in (2,3,10,100):
    NN=2*kk-1
    labels=[nn for nn in range(1,kk+5) if NN-1<=2*nn<=NN+6]
    check(f'one noncontact degree labels k={kk}',labels==[kk-1,kk,kk+1,kk+2])
print(f'SUMMARY {passed} PASS, {failed} FAIL, {time.monotonic()-START:.3f} seconds')
print('Mixed-contact modulus: AUTHOR PROOF, unreviewed. Full C_d/Res_j: OPEN.')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
raise SystemExit(bool(failed))

#!/usr/bin/env python3
"""Exact checker for the m=0 quadratic-cover norm factorization.
Predictions fixed before execution: original square equals -y^3/8 times
the complementary residual; the cover norm factorization is exact for
symbolic b,c; P and P(-z) have no common nonzero root; if P(0)=0 then
P'(0)=2b so the branch root is simple; the leading-degree identity holds
at both leading roots. No spectral-factor nonexistence or m!=0 statement
is asserted. <55 s.
"""
import signal,time
import sympy as s
START=time.monotonic(); N=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55s')))
    signal.alarm(55)
def ck(name,x):
    global N
    if not bool(x): raise AssertionError('FAIL '+name)
    N+=1; print('PASS '+name)
y,z,D,Dp,S,b,c=s.symbols('y z D Dp S b c', nonzero=True)
A=y*D; q=y*S; Ap=D+y*Dp; B=-b*y/6
E=s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q+2*b*c*y**3)
H=4*Dp-2*(D-b)/y+3*S**2
R=3*y*S**4+12*b*S**2+16*b*c
ck('original square to complement residual',s.factor(E+y**3*(8*D*H-R)/8)==0)
yz=s.Rational(3,4)*b/c*(1-z**2)
P=2*b+s.Rational(3,4)*b/c*(1-z)*S**2
Pm=2*b+s.Rational(3,4)*b/c*(1+z)*S**2
norm_rhs=(2*b/c)*(R/8)
ck('quadratic cover norm identity',s.factor((P*Pm-norm_rhs).subs(y,yz))==0)
ck('sheet difference',s.factor(P-Pm+s.Rational(3,2)*b*z*S**2/c)==0)
U=s.symbols('U')
PP=2*b+s.Rational(3,4)*b/c*(1-z)*U
DD=-s.Rational(3,2)*b*z*U/c
res=s.factor(s.resultant(PP,DD,U))
ck('common-sheet resultant is scalar times z',s.factor(res/(3*b*b*z/c))==1)
U0=-s.Rational(8,3)*c
diff_sheet=s.factor((PP-(2*b+s.Rational(3,4)*b/c*(1+z)*U)).subs(U,U0))
ck('branch common factor is at most simple in each sheet',s.factor(diff_sheet-4*b*z)==0)
# At z=0 the cover derivative dy/dz vanishes, so only the explicit (1-z)
# factor contributes to P'. Under P(0)=0, S^2=-8c/3 and P'(0)=2b.
Pz0=-s.Rational(3,4)*b*U/c
ck('branch zero of P is always simple',s.factor(Pz0.subs(U,U0)-2*b)==0)
d,a=s.symbols('d a')
Fd=(6-8*d)*a*a-3*a+s.Rational(3,8)
hlead=(8*d-6)*a+3
num=s.together(a*hlead-s.Rational(3,8)).as_numer_denom()[0]
ck('H leading coefficient identity modulo leading row',s.rem(num,s.Poly(Fd,a).as_expr(),a)==0)
ck('leading equation excludes a=0',Fd.subs(a,0)!=0)
x,Y=s.symbols('x Y');F=x+Y**3;G=Y+F**2
Jac=lambda P0,Q0:s.expand(s.diff(P0,x)*s.diff(Q0,Y)-s.diff(P0,Y)*s.diff(Q0,x))
ck('triangular automorphism control',Jac(F,G)==1)
ck('composition control',Jac(F**2,F**3)==0)
C0=x*x*Y*(Y+1)**3;D0=x*Y*(Y+1)
ck('Abhyankar control',s.expand(Jac(C0,D0)-C0)==0)
if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'SUMMARY: {N} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')

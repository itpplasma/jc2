#!/usr/bin/env python3
"""C3: pure-contact exclusion, exact independent algebraic oracle.
Predictions before computations:
1. The original square equation gives the delta identity and origin row.
2. Derivative-degree saturation gives Z'=lambda*y^(2k-2)*H^2; counts symbolic.
3. Direct substitution, then differentiation of its eliminated equation,
   gives H | 42*y*U'-(63*N+20*lambda+3)*U.
4. The forced leading coefficient has the nonzero value in note (15).
All d/k samples below are controls, not universal decisions. No Groebner.
"""
import signal
import time
import sympy as S
START=time.monotonic(); passed=failed=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
    signal.alarm(55)

def zero(e): return S.cancel(S.expand(e))==0

def check(label, condition):
    global passed,failed
    ok=bool(condition); passed+=ok; failed+=not ok
    print(('PASS ' if ok else 'FAIL ')+label,flush=True)

y,x,z=S.symbols('y x z')
m,b,c,q,qp,A,Ap,D,Dp=S.symbols('m b c q qp A Ap D Dp')

def square_jet(aa,aap,qq,mm,bb,cc=0):
    BB=mm*qq/4-bb*y/6
    return S.expand(6*(aa-qq**2/4+BB)**2-4*y*aa*aap-6*BB**2
                    +bb*y*qq**2+mm*cc*y*y*qq+2*bb*cc*y**3)

def square(aa,qq,mm,bb,cc=0):
    return square_jet(aa,S.diff(aa,y),qq,mm,bb,cc)

E=square_jet(A,Ap,q,0,b)
Ed=S.expand(E.subs({A:3*q*q/4+D,Ap:3*q*qp/2+Dp}))
pred=-2*b*y*D+S.Rational(3,2)*q**3*(q-3*y*qp)+6*D**2-4*y*D*Dp+(6*q*q-6*y*q*qp)*D-3*y*q*q*Dp
check('delta identity from original square',zero(Ed-pred))
F,Fp=S.symbols('F Fp')
check('m=0 product identity, all c retained',zero(square_jet(A,Ap,q,0,b,c)
      -(6*(A-q*q/4)*(A-q*q/4-b*y)-4*y*A*(Ap-b)+2*b*c*y**3)))
j,t=S.symbols('j t')
origin=S.expand(2*(b+t)**2-4*(b+t)*j*t-2*b*(b+t))
check('origin new coefficient (2-4j)b',zero(origin.coeff(t,1)-(2-4*j)*b))
k,n,s=S.symbols('k n s')
check('degree count reduces to n<=s',zero((2*k-2+4*n-2*s)-(2*(k+n)-2)-2*(n-s)))
check('saturated derivative degree',zero((2*k-2)+2*n-(2*(k+n)-2)))
check('low degree U',zero((2*(k+n)-1)-3*n-(2*k-1-n)))
# Contact source valuation and its nonzero coefficient, independent local q.
for e in (1,2,3,4):
    alpha=S.Integer(2); qloc=(y-alpha)**e*(3+y-alpha)
    source=S.Rational(3,2)*qloc**3*(qloc-3*y*S.diff(qloc,y))
    sp=S.Poly(S.expand(source.subs(y,z+alpha)),z)
    val=min(mon[0] for mon,coef in sp.terms() if coef)
    check(f'contact source exact order e={e}',val==4*e-1)
    check(f'contact source coefficient e={e}',zero(sp.nth(4*e-1)+S.Rational(9,2)*alpha*e*3**4))

# Original polynomial construction with generic H,U, Euler z'=N*z/y.
H,H1,U,U1,U2,N,lam=S.symbols('H H1 U U1 U2 N lam')
V=3*z/4+H*U
V1=3*N*z/(4*y)+H1*U+H*U1
FF=S.expand(H*(2*V**2-4*y*V*V1-3*z*V+3*z*z/8)-8*y*H1*V**2-2*b*U)
KK=S.expand(8*H**3*U**3+H**2*z*(-12*N*U**2-16*lam*U**2+8*y*U*U1)
   +H*z*z*(-9*N*U-20*lam*U-3*U+6*y*U1)-8*b*U**2-6*lam*z**3)
LL=3*H1*U+H*U1-lam*z/y
check('elimination without division by U',zero(KK-4*U*FF-2*y*(2*H*U+z)*(4*H*U+3*z)*LL))
check('modulus at H=0',zero(KK.subs(H,0)+2*(4*b*U**2+3*lam*z**3)))
# Differentiate K as a polynomial identity BEFORE reducing, retaining U''.
dK=S.expand(sum(S.diff(KK,var)*value for var,value in
               ((y,1),(z,N*z/y),(H,H1),(U,U1),(U1,U2))))
reduced=dK.subs(H,0).subs(H1,lam*z/(3*y*U)).subs(b,-3*lam*z**3/(4*U**2))
expected=lam*z**3/(3*y*U)*(42*y*U1-(63*N+20*lam+3)*U)
check('differentiated modulus from independent jets',zero(reduced-expected))
check('no discarded U second derivative',not S.cancel(reduced).has(U2))
forced_u=-(21*N+1)/(20*N)
forced_lam=3*N*forced_u
forced_a=S.Rational(3,4)+forced_u
check('constant U and lambda equation',zero(63*N+20*forced_lam+3))
check('forced leading coefficient',zero(forced_a+(6*N+1)/(20*N)))
fd=lambda a,d:(6-8*d)*a*a-3*a+S.Rational(3,8)
obstruction=-(9*N+1)*(24*N*N-27*N-1)/(200*N*N)
check('leading obstruction symbolic N',zero(fd(forced_a,(3*N+1)/2)-obstruction))
check('positivity polynomial for all N>=3',zero(24*N*N-27*N-1-(134+117*(N-3)+24*(N-3)**2)))
a,d=S.symbols('a d')
theta=S.Rational(1,2)-1/(8*a)
check('both-root infinity relation',zero(theta**2-d/3-fd(a,d)/(24*a*a)))
check('a=3/4 never a leading solution',zero(fd(S.Rational(3,4),d)-S.Rational(3,2)*(1-3*d)))
# Rebuild A,q, their derivatives and E in y, independent of FF construction.
for kk in (2,3,4,5):
    hh=y*y+2*y+3; uu=y+5; zz=y**(2*kk-1)
    qq=y**kk*hh; aa=3*qq**2/4+y*hh**3*uu
    ff=FF.subs({H:hh,H1:S.diff(hh,y),U:uu,U1:S.diff(uu,y),z:zz,N:2*kk-1})
    check(f'direct full square substitution k={kk}',zero(square(aa,qq,0,b)-y*y*hh**3*ff))
# The critical derivative equation by itself has exact non-solution controls.
for kk in (2,3,4):
    nn=2*kk-1; hh=y**nn+1; uu=S.Integer(1)
    qq=y**kk*hh; aa=3*qq**2/4+y*hh**3; bb=S.Integer(1)
    Z=hh**3
    check(f'derivative-only control k={kk}',zero(S.diff(Z,y)-3*nn*y**(2*kk-2)*hh**2))
    check(f'control all normalized origin data k={kk}',
          aa.subs(y,0)==0 and S.diff(aa,y).subs(y,0)==bb and S.diff(aa,y,2).subs(y,0)==0)
    check(f'control fails original E k={kk}',not zero(square(aa,qq,0,bb)))
# Surviving families, both embeddings, and original hostile controls.
for dd in (3,4,7,12,27):
    for sign in (-1,1):
        aa=(3+sign*2*S.sqrt(3*dd))/(12-16*dd)
        check(f'homogeneous b=0 d={dd} sign={sign}',zero(square(aa*y**(2*dd),y**dd,0,0)))
check('GGV d=3 arbitrary m survives',zero(square(-(y**3+m)**2/4,y**3+m,m,0)))
check('degree zero arbitrary b survives',zero(square(-m*m/4+b*y,m,m,b)))
C=x*x*y*(y+1)**3; Q=x*y*(y+1)
J=lambda P,Q:S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
check('Abhyankar bracket, not constant Keller',zero(J(C,Q)-C))
G=x*x+y
check('Jacobian-zero composition',zero(J(G**2,G**3)))
P=x+y**16
check('triangular automorphism',zero(J(P,y+P**2)-1))
print(f'SUMMARY {passed} PASS, {failed} FAIL, {time.monotonic()-START:.3f} seconds')
print('Pure-contact sector: AUTHOR PROOF, unreviewed. Full Res_j/C_d: OPEN.')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
raise SystemExit(bool(failed))

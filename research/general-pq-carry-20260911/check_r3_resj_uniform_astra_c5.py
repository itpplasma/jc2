#!/usr/bin/env python3
"""C5 predictions: E=C*E_R/(8R^3); P-(q-m)B_R=E_R; P=-4yJ(T).
The leading constant of J is 2b*theta*(2theta-1). On c!=0 the q' term
at q=m survives exactly as note (9). No fixed-d emptiness claim. The first oracle run used +q*J3 in the
off-solution reconstruction check; direct expansion gives -3*q*J3.
This failed check was corrected, and is recorded in the note.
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
y,q,qp,A,Ap,m,b,c,R,Rp,T,Tp=S.symbols('y q qp A Ap m b c R Rp T Tp')
BB=m*q/4-b*y/6
E=6*(A-q*q/4+BB)**2-4*y*A*Ap-6*BB**2+b*y*q*q
C=q*q-2*m*q+4*b*y; Cp=2*(q-m)*qp+4*b
L=3*q*q-3*m*q+2*b*y
ER=2*y*C*Rp-2*y*Cp*R+3*C*R-2*L*R*R+3*q*q*R**3
subst={A:C/(4*R),Ap:(Cp*R-C*Rp)/(4*R*R)}
check('ER from original square equation',zero(E.subs(subst)-C*ER/(8*R**3)))
P=2*y*(4*b*y-m*m)*Rp-R*(R-1)*(4*b*y-3*m*m*(R+1))
BR=4*y*qp*R-3*(q-m)*R+6*q*R*R-3*(q+m)*R**3-2*y*(q-m)*Rp
check('complete modulus identity, generic jets',zero(P-(q-m)*BR-ER))
JJ=m*m*(2*T-y*Tp-9*y*T*T+6*y*y*T**3)+2*b*y*(T+2*y*Tp+2*y*T*T)
check('P=-4yJ',zero(P.subs({R:1-2*y*T,Rp:-2*T-2*y*Tp})+4*y*JJ))
q2,q3,r3,r4=S.symbols('q2 q3 r3 r4')
qjet=m+q2*y*y+q3*y**3
rjet=1+r3*y**3+r4*y**4
brjet=S.expand(BR.subs({q:qjet,qp:S.diff(qjet,y),R:rjet,Rp:S.diff(rjet,y)}))
check('B_R has at least two zeros at origin',brjet.coeff(y,0)==0 and brjet.coeff(y,1)==0)
check('first B_R term retained',zero(brjet.coeff(y,2)-8*q2))
a,d,theta=S.symbols('a d theta')
fd=(6-8*d)*a*a-3*a+S.Rational(3,8)
th=S.Rational(1,2)-1/(8*a)
check('theta relation from original leading equation',zero(th**2-d/3-fd/(24*a*a)))
asym=S.expand(JJ.subs({T:theta/y,Tp:-theta/y**2}))
check('constant at infinity from direct substitution',zero(asym.coeff(y,0)-2*b*theta*(2*theta-1)))
check('theta=0 forbidden by leading equation',zero(fd.subs(a,S.Rational(1,4))+d/2))
check('contact residue closure is precisely the leading equation',zero(th+S.Rational(1,2)+2*(4*d-3)*a/3+fd/(3*a)))
# Actual reduced rational T with denominator degree 3 and required origin order.
# Divisibility is NOT asserted for this arbitrary non-solution control.
for ss in (1,2,3,4):
    den=(y-1)*(y-2)*(y-3)
    rat=ss*y*y/den
    expr=JJ.subs({T:rat,Tp:S.diff(rat,y)})
    cleared=S.cancel(den**3*expr)
    check(f'cleared J is polynomial, theta={ss}',not S.denom(cleared).has(y))
    poly=S.Poly(cleared,y)
    check(f'exact numerator degree theta={ss}',poly.degree()==9)
    check(f'exact numerator leading term theta={ss}',zero(poly.LC()-2*b*ss*(2*ss-1)))
# Correct general-c expression and the extension obstruction.
Cbar=C+S.Rational(8,3)*m*c*y*y/q+S.Rational(16,3)*b*c*y**3/q**2
V=3*q**4/8-3*m*q**3/4+3*b*y*q*q/2+m*c*y*y*q+2*b*c*y**3
check('general-c numerator from square factorization',zero(V-S.Rational(3,8)*q*q*Cbar))
check('qprime coefficient survives at q=m',zero(S.diff(Cbar,q).subs(q,m)+8*c*y*y*(m*m+4*b*y)/(3*m**3)))
check('coefficient vanishes on c=0 only as asserted',zero(S.diff(Cbar,q).subs({q:m,c:0})))
check('nonzero jet coefficient at m=b=c=y=1',S.diff(Cbar,q).subs({q:1,m:1,b:1,c:1,y:1})!=0)
critical=S.expand(3*q**3*S.diff(Cbar,q)/2)
check('different critical divisor after clearing denominators',zero(critical-(3*q**4-3*m*q**3-4*m*c*y*y*q-16*b*c*y**3)))
# Independently obtain M=(3/2)q^2 R from q0' reconstruction.
p,pp,r,rp=S.symbols('p pp r rp')
H0=(b-2*p*qp-r+q*pp+2*y*rp)/(3*y)
A0=y*r-q*p+3*q*q/4
A0p=r+y*rp-qp*p-q*pp+3*q*qp/2
M0=4*y*A0p-6*A0+L
T0=qp/q-2*y*H0/q**2
J3=3*y*qp+2*p-2*y*pp-q-m
check('reconstruction of M/R, all c strata',zero(M0-S.Rational(3,2)*q*q*(1-2*y*T0)-3*q*J3))
for ss in range(0,8):
    check(f'no-contact numerical bound control s={ss}',3*ss*ss+1>3*ss)
# A test preventing use of the degree formula without properness at infinity.
nonproper=S.expand(JJ.subs({T:y*y,Tp:2*y}))
check('origin-only control T=y^2 survives',nonproper!=0)
check('origin-only control fails proper-infinity hypothesis',S.limit(y*y,y,S.oo)==S.oo)
print(f'SUMMARY {passed} PASS, {failed} FAIL, {time.monotonic()-START:.3f} seconds')
print('Global c=0 pole-mass modulus: AUTHOR PROOF, unreviewed. Full C_d OPEN.')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
raise SystemExit(bool(failed))

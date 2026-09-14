#!/usr/bin/env python3
"""C2: contact principal parts and an all-degree binomial-profile exclusion.
Predictions BEFORE the computations:
1. The direct four-row bracket identity gives 4*A*R=q^2-2*m*q+4*b*y
   when the two lowest rows vanish; contact PP(T) is
   PP(-2*b/(3*q^2)+m/(y*q)-2*q'/q).
2. At m=c=0, ord_0(q)=k>=2 implies T=O(y^(2*k-2)).
3. For q=y^k(y^ell+h), b!=0 forces ell|(2*k-1). Pole counting
   leaves (2*k-1)/ell=1. Direct E then gives the two polynomials
   whose resultant is -18432*(3*ell+1)*(75*ell^2-30*ell-2).
This is not a full C_d decision. No Groebner computation.
"""
import signal
import time
import sympy as S
START=time.monotonic(); passed=failed=0
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55s cap')))
    signal.alarm(55)

def zero(e): return S.cancel(S.expand(e))==0

def check(label,condition):
    global passed,failed
    ok=bool(condition); passed+=ok; failed+=not ok
    print(('PASS ' if ok else 'FAIL ')+label,flush=True)

y,X,z=S.symbols('y X z')
p,r,q,pp,rp,qp,Q0p,P0p,m,b=S.symbols('p r q pp rp qp Q0p P0p m b')
# Differentiate the actual polynomials with independent y jets.
pf,rf,qf,Q0f,P0f=[S.Function(n)(y) for n in ('p','r','q','Q0','P0')]
P=X**3*y+X**2*pf+X*rf+P0f; Q=X**2*y+X*qf+Q0f
jet={pf:p,rf:r,qf:q,S.diff(pf,y):pp,S.diff(rf,y):rp,
     S.diff(qf,y):qp,S.diff(Q0f,y):Q0p,S.diff(P0f,y):P0p}
JJ=S.Poly(S.expand((S.diff(P,X)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,X)).subs(jet)),X)
A=y*r-q*p+S.Rational(3,4)*q*q
R=1-2*y*qp/q+4*y*y*Q0p/q**2; C=q*q-2*m*q+4*b*y
check('four-row rational identity from direct bracket',zero(q*q*(4*A*R-C)
      -8*y*y*(2*y*JJ.nth(0)-q*JJ.nth(1))
      -4*y*q*q*(JJ.nth(2)-b)+2*q**3*(JJ.nth(3)-m)))

def E(A,q,mm,bb):
    B=mm*q/4-bb*y/6
    return S.expand(6*(A-q*q/4+B)**2-4*y*A*S.diff(A,y)-6*B*B+bb*y*q*q)

# At a nonzero contact, generate the local A from the original E, not the PP formula.
# A starts at order 2*k: the contact branch, not the competing simple-root branch.
for k in (1,2,3):
    for mm in (0,2):
        bb=S.Integer(3); qloc=(y-1)**k*(1+2*(y-1))
        Aloc=S.Integer(0)
        for n in range(2*k,4*k):
            u=S.symbols('u')
            row=S.Poly(E(Aloc+u*(y-1)**n,qloc,mm,bb).subs(y,z+1).expand(),z).nth(n)
            slope=S.diff(row,u)
            check(f'contact recursion k={k},m={mm},n={n}',zero(slope+2*bb))
            Aloc += S.cancel(-row.subs(u,0)/slope)*(y-1)**n
        C=qloc**2-2*mm*qloc+4*bb*y
        T=(1-C/(4*Aloc))/(2*y)
        U=-2*bb/(3*qloc**2)+mm/(y*qloc)-2*S.diff(qloc,y)/qloc
        # A rational difference is regular iff its numerator valuation >= denominator's.
        diff=S.cancel((T-U).subs(y,z+1))
        numer,denom=S.fraction(diff)
        def valuation(poly):
            if poly==0: return 10**6
            return min(mon[0] for mon,coef in S.Poly(poly,z).terms() if coef)
        check(f'full principal part k={k},m={mm}',valuation(numer)>=valuation(denom))

# Independent origin-row coefficient; the q terms begin at y^(2*k-1) in E/y^2.
u,n=S.symbols('u n')
# Euler bookkeeping with formal exponent n: C=b+u*y^n.
Y=S.symbols('Y')
C=b+u*Y
origin=2*C*C-4*C*(n*u*Y)-2*b*C
check('origin recurrence coefficient (2-4n)b',zero(S.expand(origin).coeff(Y,1)-b*(2-4*n)*u))
a,d,theta=S.symbols('a d theta')
fd=(6-8*d)*a*a-3*a+S.Rational(3,8)
DD=(6-8*d)*a-S.Rational(3,2)
check('b support coefficient cannot degenerate',zero(DD**2-3*d-(6-8*d)*fd))
check('infinity theta^2=d/3 follows from leading equation',
      zero(S.together((S.Rational(1,2)-1/(8*a))**2-d/3-fd/(24*a*a))))

# Surviving s=1 profile, constructed in the original y system via Euler z=y^ell.
ell,h=S.symbols('ell h')
C=(z+h)**2*(a*z+h*(a-S.Rational(3,4)))
bb=h**3*(a-S.Rational(3,4)); Qred=z*(z+h)**2
res=S.expand(2*C*C-4*ell*z*C*S.diff(C,z)-3*Qred*C-2*bb*C
             +S.Rational(3,8)*Qred**2+S.Rational(3,2)*bb*Qred)
pol=S.Poly(S.cancel(-8*res/(z*(z+h)**3)),z)
p0=S.cancel(pol.nth(0)/h**2); p1=S.cancel(pol.nth(1)/h); p2=pol.nth(2)
check('only quadratic obstruction remains',pol.degree()==2)
check('top row is original leading equation',zero(p2+8*fd.subs(d,(3*ell+1)/2)))
check('middle/top resultant symbolic ell',zero(S.resultant(p2,p1,a)
      +18432*(3*ell+1)*(75*ell*ell-30*ell-2)))
for ll in (1,3,5,7,9):
    kk=(ll+1)//2
    qy=y**kk*(y**ll+h)
    Ay=y*(y**ll+h)**2*(a*y**ll+h*(a-S.Rational(3,4)))
    check(f'direct square oracle ell={ll}',zero(E(Ay,qy,0,bb)-y*y*res.subs({ell:ll,z:y**ll})))
    check(f'nonzero resultant ell={ll}',75*ll*ll-30*ll-2>0)
check('positivity proof remainder at ell>=1',
      zero((75*ell*ell-30*ell-2)-(43+120*(ell-1)+75*(ell-1)**2)))

# R4-A predictions, frozen BEFORE computation: at m=c=0 a contact of
# multiplicity e has Delta order 4e-1; the first marked-origin U coefficient
# is -3*h0^2/[4(4k-3)]; both leading roots lie in [-1/4,1/12]; the final
# all-contact comparison has positive difference 28k(k-1)+3.
k0,h0,un=S.symbols('k0 h0 un')
for kk in (2,3,4,5):
    nn=2*kk-1
    qtest=y**kk*(h0+2*y+3*y*y)
    Utest=b+un*y**nn
    originrow=S.Poly(E(y*Utest,qtest,0,b),y).nth(nn+2)
    expected=(2-4*nn)*b*un-S.Rational(3,2)*b*h0*h0
    check(f'R4 original square origin row k={kk}',zero(originrow-expected))
    solved=S.cancel(-originrow.subs(un,0)/S.diff(originrow,un))
    check(f'R4 first U coefficient k={kk}',zero(solved+3*h0*h0/(4*(4*kk-3))))
    fc=S.cancel(solved-S.Rational(3,4)*h0*h0)
    check(f'R4 forced kappa k={kk}',zero(nn*fc/h0**2+S.Rational(3*(2*kk-1)**2,2*(4*kk-3))))
# Directly solve the original contact E jets, then inspect Delta, NOT its formula.
for ee in (1,2,3):
    qtest=(y-1)**ee*(1+2*(y-1)+3*(y-1)**2)
    Ac=S.Integer(0)
    for nn in range(2*ee,4*ee):
        var=S.symbols('var')
        row=S.Poly(E(Ac+var*(y-1)**nn,qtest,0,S.Integer(3)).subs(y,z+1).expand(),z).nth(nn)
        Ac+=S.cancel(-row.subs(var,0)/S.diff(row,var))*(y-1)**nn
    dt=S.Poly(S.expand((Ac-S.Rational(3,4)*qtest*qtest).subs(y,z+1)),z)
    check(f'R4 exact Delta order e={ee}',min(mon[0] for mon,co in dt.terms() if co)==4*ee-1)
    check(f'R4 exact Delta coefficient e={ee}',zero(dt.nth(4*ee-1)+S.Rational(3,4)*ee))
check('R4 f_d at negative bound',zero(fd.subs(a,-S.Rational(1,4))-(3-d)/2))
check('R4 f_d at positive bound',zero(fd.subs(a,S.Rational(1,12))-(3-d)/18))
check('R4 uniform comparison difference',zero(4*(4*k0-1)*(4*k0-3)-9*(2*k0-1)**2-(28*k0*(k0-1)+3)))
hh,jj,tt=S.symbols('hh jj tt')
check('R4 mixed-contact quotient degree',zero(2*(k0+hh+jj)-2-(2*k0-2+4*hh-2*tt)-2*(jj-hh+tt)))
# Original b=0 family must not be excluded by the new b!=0 theorem.
check('R4 homogeneous d=3 survives',zero(E(-(y**3+m)**2/4,y**3+m,m,0)))
print(f'SUMMARY {passed} PASS, {failed} FAIL, {time.monotonic()-START:.3f} seconds')
print('Full C_d OPEN. Binomial-profile theorem and principal parts AUTHOR PROOF, unreviewed.')
if hasattr(signal,'SIGALRM'): signal.alarm(0)
raise SystemExit(bool(failed))

#!/usr/bin/env python3
"""R8 full-residual regression oracle (SymPy only; no Groebner bases).
Predictions frozen before execution:
  exact perturbation identity, E4=m^2(eta^2+5*b*tau2-m^2*tau3/2);
  first mismatches (4),(5) with nonzero coefficients; q2=0 stays a stratum;
  both homogeneous leading-root controls and the d=3 family survive.
Section-2 predictions frozen before its run:
  degree-11 CRT controls have first E row L+3 (m=0), L+2 (m!=0);
  a repaired degree-48 y^6 row fails at y^7 with -281664/125;
  full-polynomial CRT controls retain both m strata and every root type.
The finite-field controls are not characteristic-zero emptiness decisions.
The E oracle is always constructed from the original square definition.
Finite k,L,d checks are regressions, not proofs of uniform quantifiers.
"""
import signal
import time
import sympy as s

signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('55 s cap')))
signal.alarm(55)
START=time.perf_counter()
y=s.symbols('y')
COUNT=0

def check(label, value):
    global COUNT
    if not bool(value):
        raise AssertionError('FAIL '+label)
    COUNT += 1
    print('PASS '+label)

def zero(label, value):
    check(label, s.cancel(s.expand(value)) == 0)

def trunc(value, n):
    return s.series(value, y, 0, n).removeO().expand()

def E(A, q, b, m, Ap=None):
    if Ap is None:
        Ap=s.diff(A,y)
    B=m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q)

def first(poly):
    return min((j[0] for j,c in s.Poly(s.expand(poly),y).terms() if c != 0),default=s.oo)

# Independent jets: derive the change directly from the square.
A,Ap,q,qp,b,m,T,Tp,delta,dp=s.symbols('A Ap q qp b m T Tp delta dp')
R=1-2*y*T
C=q*q-2*m*q+4*b*y
A0=C/(4*R)
Ap0=(2*(q-m)*qp+4*b)/(4*R)-C*(-2*T-2*y*Tp)/(4*R**2)
DA=(2*(q-m)*delta+delta**2)/(4*R)
DAp=(2*qp*delta+2*(q-m)*dp+2*delta*dp)/(4*R)-(2*(q-m)*delta+delta**2)*(-2*T-2*y*Tp)/(4*R**2)
F=Ap0-6*y*T*T*A0-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
DF=DAp-6*y*T*T*DA+s.Rational(3,2)*m*T*delta
zero('exact difference all strata', E(A0+DA,q+delta,b,m,Ap0+DAp)-E(A0,q,b,m,Ap0)+4*y*((A0+DA)*DF+DA*F))

eta,t2,t3,t4,h=s.symbols('eta t2 t3 t4 h')
qq=m+eta*y**2
TT=t2*y**2+t3*y**3+t4*y**4
AA=trunc((qq*qq-2*m*qq+4*b*y)/(4*(1-2*y*TT)),6)
EE=E(AA,qq,b,m)
zero('m nonzero first row',EE.coeff(y,4)-m*m*(eta*eta+5*b*t2-m*m*t3/2))
for i in range(4):
    zero('m nonzero lower row '+str(i),EE.coeff(y,i))
zero('zero q2 retained in first row',EE.coeff(y,4).subs(eta,0)-m*m*(5*b*t2-m*m*t3/2))

# Differences of arbitrary germs validate leading sensitivity without using
# the note's F expression in the oracle. Lower terms agree even off solution.
for mm in [s.Integer(0),s.Integer(2),1+s.I]:
    for k in ([2,3,4] if mm==0 else [2]):
        for L in [k+1,k+3]:
            bv=s.Integer(3); et=2+s.I
            q0=mm+et*y**k+y**(k+1)
            q1=q0+h*y**L
            TT=y**(2*k-2)*(2+3*y+y*y)
            row=L+k+1 if mm==0 else L+2
            As=[trunc((v*v-2*mm*v+4*bv*y)/(4*(1-2*y*TT)),row+1) for v in (q0,q1)]
            diff=E(As[1],q1,bv,mm)-E(As[0],q0,bv,mm)
            expected=-2*bv*(L+k)*et*h if mm==0 else mm*mm*(L+2)*et*h/2
            check('first changed row '+str((mm,k,L)),first(diff)==row)
            zero('first changed coefficient '+str((mm,k,L)),diff.coeff(y,row)-expected)

# Formal m=0 germ constructed by the linear ODE, checked by ORIGINAL E.
for k in [2,3]:
    stop=2*k+8; bv=s.Integer(2)
    TT=y**(2*k-2)*(3+2*y)/(1-y)
    Ts=trunc(TT,stop)
    V=s.Integer(0)
    for n in range(stop):
        rhs=s.expand(6*y*Ts**2*V+1+3*y*Ts)
        V += rhs.coeff(y,n)*y**(n+1)/(n+1)
    sq=trunc(4*bv*(V*(1-2*y*Ts)-y),stop)
    lead=sq.coeff(y,2*k)
    zero('formal square leading '+str(k),lead+2*bv*(4*k-3)*3/k)
    # E depends only on q^2 at m=0, so direct substitution of sq is exact.
    AA=bv*V
    direct=6*(AA-sq/4-bv*y/6)**2-4*y*AA*s.diff(AA,y)-6*(-bv*y/6)**2+bv*y*sq
    check('formal full E prefix '+str(k),first(s.expand(direct))>=stop)

# Both roots and retained b=0 families.
for d in [3,4,8]:
    theta=s.sqrt(s.Rational(d,3))
    for sign in [-1,1]:
        a=1/(4*(1-2*sign*theta))
        zero('homogeneous both roots '+str((d,sign)),E(a*y**(2*d),y**d,s.Integer(0),s.Integer(0)))
mu=s.symbols('mu')
qq=y**3+mu
zero('d3 exception retained',E(-qq**2/4,qq,s.Integer(0),mu))
check('divisibility alone rejected',E(y**6,y**3,s.Integer(0),s.Integer(0)) != 0)

x=s.symbols('x')
def jac(P,Q):return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))
CC=x*x*y*(y+1)**3; DD=x*y*(y+1)
zero('Abhyankar out-of-class identity',jac(CC,DD)-CC)
P=x+y**3; Q=y+P**2
zero('triangular out-of-class identity',jac(P,Q)-1)
zero('Jacobian-zero composition',jac((x+y)**2,(x+y)**3))
# Appended exact finite-field calibrations of the CRT construction.
# These are CONTROL checks, not characteristic-zero ideal decisions.
FP_CASES = [
 dict(p=313,theta=185,beta=241,b=187,t=1,roots=[248,224,77],m=11,eta0=142,eta=10,v0=[123,23,50],v=[126,112,37]),
 dict(p=3727,theta=141,beta=125,b=3353,t=1,roots=[1116,674,398],m=3,eta0=691,eta=1647,v0=[1190,1374,1064],v=[1080,558,1820]),
]

def fp_control(data, nonzero_m, L):
    p=data['p']; inv=lambda a:pow(int(a)%p,-1,p)
    pol=lambda expr:s.Poly(expr,y,modulus=p)
    yy=pol(y); one=pol(1)
    th,be,bb,tt=[data[k] for k in ('theta','beta','b','t')]
    mm=data['m'] if nonzero_m else 0
    et=data['eta'] if nonzero_m else data['eta0']
    vv=data['v'] if nonzero_m else data['v0']
    P=(yy-one)**2*(yy-pol(be)); D=P-2*th*yy**3
    pole2=th*inv(1-be)%p
    rr=(mm-(th+1)*tt)*inv(pole2)%p
    def original(aa,qq,bv,mv):
        B=qq*(mv*inv(4))-yy*(bv*inv(6))
        return 6*(aa-qq**2*inv(4)+B)**2-4*yy*aa*aa.diff()-6*B**2+bv*yy*qq**2
    def reconstructed_jet(qq, row):
        mod=yy**(row+1)
        return ((qq**2-2*mm*qq+4*bb*yy)*P*s.invert(D,mod)*inv(4)).rem(mod)
    # Obtain the comparison germ from ORIGINAL E rows, not transfer formulas.
    germ=pol(mm)+et*yy**2
    for n in range(3,L+1):
        row=n+2 if nonzero_m else n+3
        value=int(original(reconstructed_jet(germ,row),germ,bb,mm).nth(row))%p
        test=germ+yy**n
        value1=int(original(reconstructed_jet(test,row),test,bb,mm).nth(row))%p
        multiplier=(value1-value)%p
        check('nonzero CRT germ pivot '+str((p,nonzero_m,L,n)),multiplier!=0)
        germ+=((-value*inv(multiplier))%p)*yy**n
    moduli=[yy**L,(yy-one)**3,yy-pol(be),D]
    vpoly=pol(0)
    for i,rho in enumerate(data['roots']):
        piece=pol(vv[i])
        for j,other in enumerate(data['roots']):
            if i!=j:piece*= (yy-pol(other))*inv(rho-other)
        vpoly+=piece
    check('CRT root square '+str((p,nonzero_m,L)),(vpoly**2-pol(mm*mm)+4*bb*yy).rem(D).is_zero)
    values=[germ.rem(yy**L),tt*(yy-one)+(rr*inv(2))*(yy-one)**2,pol(0),pol(mm)+vpoly]
    modulus=one
    for md in moduli:modulus*=md
    star=pol(0)
    for md,val in zip(moduli,values):
        co=modulus.exquo(md)
        star+=val*co*s.invert(co,md)
    star=star.rem(modulus)
    for i,(md,val) in enumerate(zip(moduli,values)):
        check('CRT defining congruence '+str((p,nonzero_m,L,i)),(star-val).rem(md).is_zero)
    # L=3: original fixed-b pencil, d=11, first varying row 6 or 5.
    # L=4: degree-11 borderline scaled pencil, row 6 or 5 now vanishes.
    row=L+2 if nonzero_m else L+3
    chosen=None
    for par in range(1,30):
        if L==3:
            qq=star+modulus*(yy*inv(D.LC())+pol(par))
            bv,mv=bb,mm
            compare=germ
        else:
            qq=par*star+modulus*inv(D.LC())
            bv,mv=par*par*bb%p,par*mm%p
            compare=par*germ
        cpoly=qq**2-2*mv*qq+4*bv*yy
        quotient,rem=cpoly.div(D)
        if not rem.is_zero:raise AssertionError('CRT polynomiality failed')
        aa=quotient*P*inv(4)
        ee=original(aa,qq,bv,mv)
        bare=qq if nonzero_m else qq.exquo(yy**2)
        if s.gcd(bare,bare.diff()).degree()!=0 or int(ee.nth(row))%p==0:continue
        chosen=(par,qq,aa,ee,bv,mv,compare);break
    check('nondegenerate CRT member '+str((p,nonzero_m,L)),chosen is not None)
    par,qq,aa,ee,bv,mv,compare=chosen
    prefix=f'CRT d11 p={p} m={int(nonzero_m)} L={L}'
    check(prefix+' monic degrees',qq.degree()==11 and int(qq.LC())%p==1 and aa.degree()==22)
    check(prefix+' leading root',(3*th*th-11)%p==0)
    check(prefix+' IC',(4*int(aa.nth(0))+mv*mv)%p==0 and (int(aa.nth(1))-bv)%p==0 and int(aa.nth(2))%p==0 and (int(qq.nth(0))-mv)%p==0 and int(qq.nth(1))%p==0)
    check(prefix+' source jet',(qq-compare).rem(yy**L).is_zero)
    check(prefix+' contact',(int(qq.eval(1))%p==0 and int(qq.diff().eval(1))%p!=0 and int(aa.eval(1))%p==0 and int(aa.diff().eval(1))%p==0 and int(aa.diff().diff().eval(1))%p!=0))
    check(prefix+' simple A',(int(qq.eval(be))%p==0 and int(aa.eval(be))%p==0 and (2*int(aa.diff().eval(be))+bv)%p==0))
    regular=qq.exquo((yy-one)*(yy-pol(be)))
    if not nonzero_m:regular=regular.exquo(yy**2)
    check(prefix+' all other roots regular',s.gcd(aa,regular).degree()==0 and regular.degree()>=2)
    check(prefix+' all earlier E rows',all(int(ee.nth(i))%p==0 for i in range(row)))
    check(prefix+' first nonzero E row',int(ee.nth(row))%p!=0)
    epsilon=int((qq-compare).nth(L))%p
    eta_cmp=et if L==3 else par*et%p
    predicted=mv*mv*(L+2)*eta_cmp*epsilon*inv(2)%p if nonzero_m else -2*bv*(L+2)*eta_cmp*epsilon%p
    check(prefix+' transfer coefficient',(int(ee.nth(row))-predicted)%p==0)
    print('CONTROL',prefix,'parameter',par,'first E coefficient',int(ee.nth(row))%p)

for _case in FP_CASES:
    for _mm in [False,True]:
        for _L in [3,4]:fp_control(_case,_mm,_L)

# Degree-48 R5 control and a repaired y^6 row, from the ORIGINAL square.
TT=4*y**2/((y-1)**2*(y+1))
bv=s.Integer(-3); et=2*s.sqrt(15)
for q3,expected_row,expected in [(s.Integer(0),6,s.Integer(-1008)),(28*s.sqrt(15)/25,7,-s.Rational(281664,125))]:
    qq=et*y**2+q3*y**3 # q4=0; higher terms cannot affect these rows.
    aa=trunc((qq**2+4*bv*y)/(4*(1-2*y*TT)),9)
    ee=E(aa,qq,bv,s.Integer(0))
    check('d48 first row '+str(expected_row),first(ee)==expected_row)
    zero('d48 exact coefficient '+str(expected_row),ee.coeff(y,expected_row)-expected)

signal.alarm(0)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} s')

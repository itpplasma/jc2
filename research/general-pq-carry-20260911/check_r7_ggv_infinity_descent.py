#!/usr/bin/env python3
"""R7 all-m infinity descent: exact independent oracles, no Groebner basis.
Predictions BEFORE execution:
(1) canonical horizontal jets determine q-m and m=-theta*h_d/(1-2theta);
(2) the constant coefficient of L(y/R)-(1+3yT) is -theta/(1-2theta);
(3) original-square high rows agree with the independently constructed jet;
(4) rational CRT profiles (48,4,-1), (243,9,1/4), (48,4,1/3) have
    reconstructed q'(0) congruent to 92,661,353 modulo 1009, respectively;
(5) the tempting inference A=C=0 => R=0 is FALSE (a 0/0 evaluation).
The uniform proof is in the accompanying note, not inferred from these tests.
"""
from fractions import Fraction
import time
import sympy as s

START = time.perf_counter()
COUNT = 0
x,y = s.symbols('x y')

def check(label, condition):
    global COUNT
    if not bool(condition):
        print('FAIL',label)
        raise AssertionError(label)
    COUNT += 1
    print('PASS',label)

def zero(label, value):
    check(label,s.cancel(value)==0)

def frac(v):
    v=s.Rational(v)
    return Fraction(int(v.p),int(v.q))

def poly_jet(P,t,n):
    """H(0)=1, M H'=L H; exact recurrence over the actual coefficient field."""
    P=s.Poly(P,x); t=s.Poly(t,x); theta=t.nth(0)/P.nth(0)
    D=P-2*t
    L=P*(D.diff()*P-D*P.diff())-6*D*(t*t-theta**2*P*P).exquo(s.Poly(x,x))
    M=2*D*P*P
    assert M.nth(0)!=0
    h=[s.Integer(1)]
    for k in range(1,n+1):
        v=sum(L.nth(j)*h[k-1-j] for j in range(min(L.degree()+1,k)))
        v-=sum(M.nth(j)*(k-j)*h[k-j] for j in range(1,min(M.degree()+1,k)))
        h.append(s.cancel(v/(k*M.nth(0))))
    return h

def independent_jet(theta,beta,n):
    """Independent series oracle: invert R and integrate H'/H, all over Q."""
    theta=frac(theta);beta=frac(beta)
    tau=[theta*sum(Fraction(j+1)*beta**(k-j) for j in range(k+1)) for k in range(n+1)]
    R=[1-2*tau[0]]+[-2*tau[k] for k in range(1,n+1)]
    inv=[1/R[0]]
    for k in range(1,n):
        inv.append(-sum(R[j]*inv[k-j] for j in range(1,k+1))/R[0])
    G=[]
    for k in range(n):
        logarithmic=sum(Fraction(j+1)*R[j+1]*inv[k-j] for j in range(k+1))/2
        quadratic=3*sum(tau[j]*tau[k+1-j] for j in range(k+2))
        G.append(logarithmic-quadratic)
    h=[Fraction(1)]
    for k in range(1,n+1):
        h.append(sum(G[j]*h[k-1-j] for j in range(k))/k)
    return h

def E_of(A,q,b,m):
    B=m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B*B+b*y*q*q)

# Original square typed independently of the connection.
A,Ap,q,m,b,T=s.symbols('A Ap q m b T')
R=1-2*y*T; C=q*q-2*m*q+4*b*y; B=m*q/4-b*y/6
E=6*(A-q*q/4+B)**2-4*y*A*Ap-6*B*B+b*y*q*q
F=Ap-6*y*T*T*A-b*(1+3*y*T)+s.Rational(3,2)*m*q*T
zero('original-square syzygy',E+4*A*y*F-(s.Rational(3,8)*q*q+s.Rational(3,2)*A*(R-2))*(C-4*A*R))

# Derive the canonical jet equation by the chain rule, with independent jets.
tau,taux,H,Hx=s.symbols('tau taux H Hx')
theta,dd=s.symbols('theta dd',nonzero=True)
r=1-2*tau; rx=-2*taux
# x^(2d-1) L_y(x^(-2d)*H^2/(4R)) after d=3 theta^2.
horizontal=(2*dd*H*H/r-x*(2*H*Hx/r-H*H*rx/r**2)-6*tau*tau*H*H/r)/4
G=rx/(2*r)-3*(tau*tau-theta*theta)/x
zero('horizontal half-section equation',horizontal.subs({Hx:G*H,dd:3*theta**2}))
zero('m formula from first sourced infinity row',
     (dd*s.Symbol('gamma')/(2*(1-2*theta))+s.Rational(3,2)*m*theta).subs({dd:3*theta**2,m:-theta*s.Symbol('gamma')/(1-2*theta)}))
zero('b pivot at infinity',(1-6*theta**2)/(1-2*theta)-(1+3*theta)+theta/(1-2*theta))
for D in (3,4,12,48):
    for ell in (1,D-1):
        check('uniqueness degree pivot %s,%s'%(D,ell),ell-D!=0)

# High rows of E directly, without reconstructing E from F.
# These are generic-m,b tests. The profiles need not meet the low rows.
for degree,th,beta in [(3,1,2),(3,-1,2),(3,1,s.I),(12,2,-1),(12,-2,-1)]:
    px=(1-x)**2*(1-beta*x)
    h=poly_jet(px,th,degree)
    z=sum(h[j]*y**(degree-j) for j in range(degree))
    mt=s.cancel(-th*h[degree]/(1-2*th))
    PP=(y-1)**2*(y-beta); NN=th*y*y; DD=s.expand(PP-2*y*NN)
    qq=z+m
    CC=s.expand(z*z-m*m+4*b*y)
    Apart=s.div(CC*PP,4*DD,y)[0]
    EE=s.Poly(E_of(Apart,qq,b,m),y)
    check('original E above first sourced row '+str((degree,th,beta)),
          all(s.cancel(EE.nth(j))==0 for j in range(3*degree+1,4*degree+1)))
    zero('original E first sourced row '+str((degree,th,beta)),
         EE.nth(3*degree)+s.Rational(3,2)*th/(1-2*th)*(m-mt))

# Construct b from the constant infinity coefficient, including complex data.
def infinity_constant(f):
    num,den=s.fraction(s.cancel(f))
    return s.Poly(s.div(num,den,y)[0],y).nth(0)
for th,beta in [(1,2),(-1,2),(1,s.I)]:
    h=poly_jet((1-x)**2*(1-beta*x),th,3)
    zz=sum(h[j]*y**(3-j) for j in range(3))
    mm=-th*h[3]/(1-2*th)
    TT=th*y*y/((y-1)**2*(y-beta));RR=1-2*y*TT
    A0=(zz*zz-mm*mm)/(4*RR)
    F0=s.diff(A0,y)-6*y*TT*TT*A0+s.Rational(3,2)*mm*(zz+mm)*TT
    bb=s.cancel((1-2*th)*infinity_constant(F0)/th)
    KK=s.diff(y/RR,y)-6*y*TT*TT*y/RR-(1+3*y*TT)
    zero('b fixes the constant row '+str((th,beta)),infinity_constant(F0+bb*KK))

# Universal first-nonzero-tail pivot used by the long-gap corollary.
n,cc=s.symbols('n cc',nonzero=True)
zero('first tail coefficient pivot',((2*dd-n)-2*dd)*(-cc/(2*(1-2*theta)))-n*cc/(2*(1-2*theta)))
zero('m=0 first-return b formula',
     (2*dd-1)*cc/(2*(1-2*theta))-theta/(1-2*theta)*((2*dd-1)*cc/(2*theta)))

# Cleared full residual from independent rational differentiation.
Pv,Nv,Pp,Np,z,zp=s.symbols('Pv Nv Pp Np z zp')
D=Pv-2*y*Nv; Dp=Pp-2*Nv-2*y*Np
C=z*z-m*m+4*b*y; Cp=2*z*zp+4*b
AA=C*Pv/(4*D)
AAp=((Cp*Pv+C*Pp)*D-C*Pv*Dp)/(4*D**2)
FF=AAp-6*y*(Nv/Pv)**2*AA-b*(1+3*y*Nv/Pv)+s.Rational(3,2)*m*(z+m)*Nv/Pv
J=Pv*((Cp*Pv+C*Pp)*D-C*Pv*Dp)-6*y*Nv**2*C*D-4*b*D**2*(Pv+3*y*Nv)+6*m*(z+m)*Nv*D**2
zero('cleared full connection residual',4*D**2*Pv*FF-J)

# Exact rational calculations, plus small published good-prime witnesses.
prime=1009
check('witness modulus is prime',s.isprime(prime))
for degree,th,beta,expected in [(48,4,-1,92),(243,9,s.Rational(1,4),661),(48,4,s.Rational(1,3),353)]:
    h=poly_jet((1-x)**2*(1-beta*x),th,degree)
    independent=independent_jet(th,beta,degree)
    check('all exact jet coefficients agree '+str((degree,beta)),
          all(frac(a)==v for a,v in zip(h,independent)))
    a=frac(h[degree-1]);gamma=frac(h[degree])
    check('good-prime denominator '+str((degree,beta)),a.denominator%prime!=0)
    witness=a.numerator*pow(a.denominator,-1,prime)%prime
    check('CRT marked-derivative obstruction '+str((degree,beta)),witness==expected and witness!=0)
    check('CRT nonzero m coefficient '+str((degree,beta)),gamma!=0)
    PP=(y-1)**2*(y-beta); NN=th*y*y
    zero('CRT simple-A residue '+str((degree,beta)),s.cancel(NN/(y-1)**2).subs(y,beta)-1)
    zero('CRT leading degree relation '+str((degree,beta)),3*th*th-degree)
    print('CERTIFICATE',degree,th,beta,'h[d-1] mod',prime,'=',witness)

# Explicit failure of the 0/0 shortcut, even on E=0 and 4AR=C.
AA=y-1;qq=2*s.I;bb=s.Integer(1);mm=s.Integer(0)
zero('0/0 hostile control solves original E',E_of(AA,qq,bb,mm))
RR=s.cancel((qq*qq+4*bb*y)/(4*AA))
zero('0/0 hostile R equals one, not zero',RR-1)
check('0/0 control is not a normalized GGV lift',qq!=mm)
# Do not confuse rational-kernel injectivity with inhomogeneous emptiness.
TT=-1/(2*(y-1));VV=y-1
zero('inhomogeneous connection control',s.diff(VV,y)-6*y*TT**2*VV-(1+3*y*TT))
check('inhomogeneous control fails marked origin',TT.subs(y,0)!=0)
for th in (s.Integer(1),s.Integer(-1)):
    zero('both homogeneous b=0 roots survive '+str(th),E_of(y**6/(4*(1-2*th)),y**3,s.Integer(0),s.Integer(0)))

X,Y=s.symbols('X Y')
def jac(p,q):return s.expand(s.diff(p,X)*s.diff(q,Y)-s.diff(p,Y)*s.diff(q,X))
cc=X**2*Y*(Y+1)**3;dd=X*Y*(Y+1)
zero('Abhyankar control, no perfect-power transfer',jac(cc,dd)-cc)
pp=X+Y**2
zero('triangular automorphism retained',jac(pp,Y+pp**3)-1)
zero('Jacobian-zero composition retained',jac(pp**2,pp**3))
check('under 60 seconds',time.perf_counter()-START<60)
print(f'{COUNT} PASS, 0 FAIL; {time.perf_counter()-START:.3f} seconds')

#!/usr/bin/env python3
"""R8 full-source field rigidity. Predictions, fixed before execution:
The depressed quartic equals 8E/3 from the original square; its odd
coefficient has degree <=2; the upper-half reconstruction recovers q-m/2;
the first negative radical coefficient is (3-4a)b/(3(1-4a)); the E4
square-class identity and the resonant E5 identity hold. Explicit forbidden
A families are squarefree at both tested leading roots. Fixed cases are
regressions of the all-degree proofs, never their substitute.
No Groebner bases, numerical roots, repository imports, or network access.
"""
from fractions import Fraction as F
import signal
import time
import sympy as s

START = time.monotonic()
COUNT = 0

def deadline(*_):
    raise TimeoutError('55-second cap')
if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(55)

def check(name, test):
    global COUNT
    if not bool(test):
        raise AssertionError('FAIL ' + name)
    COUNT += 1
    print('PASS ' + name)

def coeffprod(a, b, n):
    return sum((a[i] * b[n-i] for i in range(max(0,n-len(b)+1),min(n,len(a)-1)+1)), F(0))

def mul(a,b,n):
    return [coeffprod(a,b,j) for j in range(n+1)]

def high_solution(d, a, drops, m):
    q = [F(0)] * (d+1)
    q[0] = F(1)
    q[d] = F(m)
    for r,value in drops.items(): q[r] = F(value)
    n = 4*d
    q2 = mul(q,q,n); q3 = mul(q2,q,n); q4 = mul(q2,q2,n)
    L = [F(a)] + [F(0)]*(2*d)
    k = 6-8*d
    def at(a,j): return a[j] if 0<=j<len(a) else F(0)
    for r in range(1,2*d):
        H = (k+2*r)*coeffprod(L,L,r)-3*coeffprod(L,q2,r)
        H += 3*m*coeffprod(L,q,r-d)+F(3,8)*q4[r]-F(3,4)*m*at(q3,r-d)
        den = (2*k+4*r)*a-3 if r<2*d-1 else k*a-F(3,2)
        L[r] = -H/den
    L[2*d] = -F(m*m,4)
    return q,L

def radical_series(L,d,last):
    # Construct from A alone, by a different quartic recurrence.
    aa=mul(L,L,last)
    ad=[(2*d-r)*v for r,v in enumerate(L)]
    dad=mul(L,ad,last)
    z=[F(1)]+[F(0)]*last
    pivot=4-16*L[0]
    for r in range(1,last+1):
        zz=mul(z,z,r)
        residual=coeffprod(zz,zz,r)-8*coeffprod(L,zz,r)+16*aa[r]-F(32,3)*dad[r]
        z[r]=-residual/pivot
    return z

y,z,A,Ap,q,m,b,c=s.symbols('y z A Ap q m b c')
B=m*q/4-b*y/6
E=s.expand(6*(A-q*q/4+B)**2-4*y*A*Ap-6*B**2+b*y*q*q+m*c*y*y*q+2*b*c*y**3)
P=s.Poly(s.expand(s.Rational(8,3)*E.subs(q,z+m/2)),z)
U=-8*A+4*b*y-s.Rational(3,2)*m*m
W=m*(4*b*y+s.Rational(8,3)*c*y*y-m*m)
Z=16*A*A-s.Rational(32,3)*y*A*Ap-s.Rational(16,3)*A*b*y+2*A*m*m+s.Rational(16,3)*b*c*y**3+b*m*m*y+s.Rational(4,3)*c*m*m*y*y-s.Rational(3,16)*m**4
check('depressed quartic from original square',s.expand(P.as_expr()-z**4-U*z*z-W*z-Z)==0)
a,d=s.symbols('a d')
fd=(6-8*d)*a*a-3*a+s.Rational(3,8)
check('leading radical equation',s.expand((1-4*a)**2-s.Rational(64,3)*d*a*a-s.Rational(8,3)*fd)==0)
check('quartic pivot not lost at a=1/4',s.simplify(fd.subs(a,s.Rational(1,4))+d/2)==0)
check('b detector not lost at a=3/4',s.simplify(fd.subs(a,s.Rational(3,4))-(s.Rational(3,2)-s.Rational(9,2)*d))==0)
x1,x2=s.symbols('x1 x2')
check('two-root difference',s.expand((x1**4+U*x1*x1+W*x1+Z)-(x2**4+U*x2*x2+W*x2+Z)-(x1-x2)*((x1+x2)*(x1*x1+x2*x2+U)+W))==0)
X=s.symbols('X')
C=X**3+z*X*X+(z*z+U)*X+z**3+U*z+W
check('residual cubic division',s.expand(P.as_expr().subs({s.Symbol('z'):X})-(X-z)*C-P.as_expr())==0)
h=s.symbols('h')
check('low-degree norm equation',s.expand(C.subs(X,h-z)-(h**3-2*z*h*h+(2*z*z+U)*h+W))==0)
C0=C.subs({A:-m*m/4,y:0,z:m/2})
check('cubic is etale at origin',s.factor(s.discriminant(C0,X))==-16*m**6)

u,v,w4,A3,A4,A5=s.symbols('u v w4 A3 A4 A5')
Aj=-m*m/4+b*y+c*y*y+A3*y**3+A4*y**4+A5*y**5
qj=m+u*y*y+v*y**3+w4*y**4
jets=s.Poly(s.expand(E.subs({A:Aj,Ap:s.diff(Aj,y),q:qj})),y)
Omega=10*c*c+18*b*A3-3*m*m*A4
check('E4 square obstruction',(s.expand((3*m*u-4*c)**2-4*Omega-12*jets.nth(4)))==0)
E5res=s.factor(jets.nth(5).subs({u:4*c/(3*m),A4:(10*c*c+18*b*A3)/(3*m*m)}))
check('zero-discriminant E5 stratum',s.expand(m*m*E5res-2*(m**4*A5-(6*m*m*c+30*b*b)*A3-18*b*c*c))==0)

# Independent dense ascending-y original-square replay at both rational roots.
for a0 in (F(-1,12),F(1,20)):
    for m0 in (0,7):
        D=12
        qr,L=high_solution(D,a0,{1:2,4:3,9:5},m0)
        qs=sum(s.Rational(v.numerator,v.denominator)*y**(D-r) for r,v in enumerate(qr))
        As=sum(s.Rational(v.numerator,v.denominator)*y**(2*D-r) for r,v in enumerate(L))
        bs=L[2*D-1];cs=L[2*D-2]
        es=s.Poly(s.expand(E.subs({A:As,Ap:s.diff(As,y),q:qs,m:m0,b:bs,c:cs})),y)
        check(f'all high rows a={a0} m={m0}',all(es.nth(j)==0 for j in range(2*D+1,4*D+1)))
        rr=radical_series(L,D,2*D-1)
        check(f'upper-half q recovery a={a0} m={m0}',rr[:D]==qr[:D] and 2*rr[D]==m0)
        check(f'radical gap a={a0} m={m0}',all(rr[r]==0 for r in range(D+1,2*D-1)))
        check(f'first radical tail a={a0} m={m0}',rr[2*D-1]==bs*(3-4*a0)/(3*(1-4*a0)))
        check(f'control is not full a={a0} m={m0}',not es.is_zero)
        # A low-degree mutation is invisible to the upper-half reconstruction.
        L2=L[:];L2[2*D]+=F(1)
        check(f'no converse from upper half a={a0} m={m0}',radical_series(L2,D,D)==rr[:D+1])

for D in (4,5,6,8,12):
    root=s.sqrt(s.Rational(D,3))
    r=int(s.sqrt(D//6)) if D%6==0 else 0
    u0=3 if D==6*r*r else 2
    K=s.QQ.algebraic_field(root)
    for sign in (-1,1):
        a0=1/(4*(1-2*sign*root))
        As=a0*y**(2*D)+y*y+8*y-u0
        pp=s.Poly(As,y,domain=K)
        check(f'explicit etale A d={D} sign={sign}',s.gcd(pp,pp.diff()).degree()==0)
    # Finite checks only; the field classification has an integer proof.
    try:
        K.from_sympy(s.sqrt(u0)); absent=False
    except s.polys.polyerrors.CoercionFailed:
        absent=True
    check(f'explicit field obstruction d={D}',absent)

# Unchanged zero strata and original d=3 exception.
for a0 in (s.Rational(-1,4),s.Rational(1,12)):
    check(f'homogeneous d=3 a={a0}',s.expand(E.subs({A:a0*y**6,Ap:6*a0*y**5,q:y**3,m:0,b:0,c:0}))==0)
q3=y**3+m;AA=-q3*q3/4
check('d=3 exception retained',s.expand(E.subs({A:AA,Ap:s.diff(AA,y),q:q3,b:0,c:0}))==0)
x=s.symbols('x')
def jac(p,q): return s.expand(s.diff(p,x)*s.diff(q,y)-s.diff(p,y)*s.diff(q,x))
p=x+y**4
check('triangular automorphism control',jac(p,y+p**3)==1)
check('composition control',jac(p*p,p**3)==0)
ac=x*x*y*(y+1)**3;ad=x*y*(y+1)
check('Abhyankar control',s.expand(jac(ac,ad)-ac)==0)
print(f'{COUNT} PASS, 0 FAIL, {time.monotonic()-START:.3f} seconds')

#!/usr/bin/env python3
"""AUTHOR PROOF companion: minimal-pole-mass one-contact sector.
Predictions: 62 PASS, 0 FAIL; exact original-square identities; contact relation (9), W=NSK,
the quadratic (11), negative-conjugate sign certificates, residue (14).
Finite tests are regressions, not the all-k proof. No rational Groebner bases.
Requires SymPy; explicit failures work with python -O; 55-second cap.
"""
import signal
import time
import sympy as s

START = time.monotonic()
COUNT = 0
Q = s.Rational
y, z = s.symbols('y z')

def timeout_handler(_signum, _frame):
    raise TimeoutError('55-second checker cap')

if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(55)

def check(ok, label):
    global COUNT
    if not ok:
        raise AssertionError('FAIL ' + label)
    COUNT += 1
    print('PASS ' + label)

def zero(expr, label):
    value = s.cancel(s.expand(expr))
    check(value == 0, label)

def original_square(q, A, b):
    B0 = -b*y/6
    return s.expand(6*(A-q*q/4+B0)**2-4*y*A*s.diff(A,y)
                    -6*B0**2+b*y*q*q)

# Start from the complete original square, not a pre-reduced row.
q, qd, A, Ad, T, Td, b = s.symbols('q qd A Ad T Td b')
R = 1-2*y*T
Rd = -2*T-2*y*Td
C = q*q+4*b*y
B0 = -b*y/6
E = 6*(A-q*q/4+B0)**2-4*y*A*Ad-6*B0**2+b*y*q*q
F = Ad-6*y*T*T*A-b*(1+3*y*T)
Def = C-4*A*R
zero(E+4*A*y*F-(Q(3,8)*q*q+Q(3,2)*A*(R-2))*Def,
     'original-square reconstruction syzygy')
Defd = 2*q*qd+4*b-4*Ad*R-4*A*Rd
BT = Rd+6*y*R*T*T
JT = 2*y*Td+T+2*y*T*T
left = 2*R*q*qd-q*q*BT+4*b*y*JT
zero(left-(R*Defd-Def*BT+4*R*R*F),
     'full-residual identity underlying R6 bound')

k, th, delta = s.symbols('k theta delta')
ss = 2*k-3
H = y-1
L = (th-ss)*(y-1)+delta
K = (2*th-1)*y*y+2*(delta-th-2*k+2)*y+4*k-3
Sv, Sd, Nv = s.symbols('S Sd N')
P = H*H*Sv
Pd = 2*H*Sv+H*H*Sd
W = 2*y*((ss+1)*Nv*P/y-Nv*Pd)+Nv*P+2*y*Nv*Nv
zero(W-Nv*Sv*K-2*y*Nv*(Nv-H*H*Sd-L*Sv),
     'W from definition gives N S K on residue locus')
zero(s.expand((2*ss+3)*H*H-4*y*H+2*y*L)-K,
     'quadratic K coefficients')

# Derive both contact principal-part coefficients from q at the contact.
t, rjet = s.symbols('t rjet', nonzero=True)
qjet = t*z+rjet*z*z/2
pp = s.series(-2*b/(3*qjet*qjet)-2*s.diff(qjet,z)/qjet,z,0,0).removeO()
zero(pp.coeff(z,-2)+2*b/(3*t*t), 'contact double pole from q')
zero(pp.coeff(z,-1)-(2*b*rjet/(3*t**3)-2), 'contact residue from q')
f, g = s.symbols('f g')
contact = delta*(ss+1-f)+delta*(2*k+2*f+2*g)+2
aval = 2*k-1-th
M = 6*k-4
zero(contact.subs(f,ss+1-(th-ss)/delta)-(delta*(M+2*g)+aval),
     'contact equation delta(M+2g)+a')

# Finite coefficient-descent recurrence, arbitrary independent coefficients.
coeffs = s.symbols('a0:7')
Sbar = sum(coeffs[n]*z**n for n in range(7))
operator = s.expand(z*z*s.diff(Sbar,z)+(delta+(th-ss)*z)*Sbar)
for n in range(7):
    expected = delta*coeffs[n]
    if n:
        expected += (th-ss+n-1)*coeffs[n-1]
    zero(operator.coeff(z,n)-expected, f'finite recurrence row {n}')

# Degree v=1: eliminate delta without deleting repeated S locations.
r = s.Symbol('r')
Dr = (3*k-2)*r-(3*k-1)
delta_r = -aval*(r-1)/(2*Dr)
Qr = ((3*k-2)*(2*th-1)*r*r
      -3*(2*k-1)*(2*(k-1)+th)*r+(3*k-1)*(4*k-3))
zero((delta*(M+2/(1-r))+aval).subs(delta,delta_r),
     'v=1 delta solves undivided contact equation')
zero(Dr*K.subs({y:r,delta:delta_r})-(r-1)*Qr,
     'v=1 exact quadratic elimination')
# Negative embedding: A<0 and C>0, not a reality claim before descent.
u, v = s.symbols('u v', nonnegative=True)
negA = s.expand(-((3*k-2)*(2*th-1)).subs({k:2+u,th:-v}))
posC = s.expand(((3*k-1)*(4*k-3)).subs(k,2+u))
check(all(c > 0 for c in s.Poly(negA,u,v).coeffs()),
      'negative-embedding minus-leading coefficient positive')
check(all(c > 0 for c in s.Poly(posC,u).coeffs()),
      'negative-embedding constant coefficient positive')

# Degree v=2: equality forces the whole quadratic, not one of its roots.
zero(K.subs(y,1)-2*delta, 'K(1)=2 delta')
zero(s.diff(K,y).subs(y,1)-2*(delta-aval), 'K derivative at contact')
zero(delta*(M+2*s.diff(K,y).subs(y,1)/K.subs(y,1))+aval
     -(delta*(6*k-2)-aval), 'v=2 exact contact specialization')

# Direct polynomial recurrences at conjugate pairs, not a finite proof.
for kk in (2,3,5):
    for vv in (0,2):
        ss0=2*kk-3
        theta2=Q(3*kk-2+vv,3)
        den=6*kk-4 if vv==0 else 6*kk-2
        sign=-1 if vv==0 else 1
        de=sign*(2*kk-1-th)/den
        aa=[]
        for n in range(ss0+1):
            prev=aa[-1] if aa else 0
            an=s.cancel((th*s.binomial(ss0+1,n)-(th-ss0+n-1)*prev)/de)
            aa.append(an)
        poly=sum(aa[n]*z**n for n in range(ss0+1))
        expr=s.expand(z*z*s.diff(poly,z)+(de+(th-ss0)*z)*poly
                      -th*(1+z)**(ss0+1))
        # Lower rows vanish; the top row is the remaining obstruction.
        zero(sum(expr.coeff(z,n)*z**n for n in range(ss0+1)),
             f'descended recurrence lower rows k={kk} v={vv}')
        top=s.cancel(expr.coeff(z,ss0+1))
        numerator=s.fraction(top)[0]
        check(s.rem(numerator,th*th-theta2,th) != 0,
              f'finite conjugate obstruction k={kk} v={vv}')

# Integer theta residue, computed directly from the differentiated expression.
for rr in range(2,8):
    ss0=2*rr*rr-3
    de=Q(ss0+2-rr,6*rr*rr-2)
    ex=sum((-de/z)**ell/s.factorial(ell) for ell in range(rr+1))
    rhs=s.expand(rr*(1+z)**(ss0+1)*z**(rr-ss0-2)*ex)
    residue=rhs.coeff(z,-1)
    terms=[s.binomial(ss0+1,rr-ell)*de**ell/s.factorial(ell)
           for ell in range(rr+1)]
    predicted=rr*sum((-1)**ell*terms[ell] for ell in range(rr+1))
    zero(residue-predicted, f'direct integer residue r={rr}')
    check(residue>0, f'integer residue positive r={rr}')
    check(all(terms[ell+1]<terms[ell] for ell in range(rr)),
          f'strict alternating decrease r={rr}')

# Load-bearing assumption controls: neither may be rejected by Lemma 2.
Se=(y-1)**2+Q(1,3)
te=Q(-1,4)
Le=(te-2)*y+Q(3,2)
zero((y-1)**2*s.diff(Se,y)+Le*Se-te*y**3,
     'even-degree negative-theta control survives')
check(s.discriminant(Se,y)<0, 'even-degree control has no real roots')
beta=(1+s.sqrt(-2))/3
Sc=y-beta
Lc=-3*y+2-3*beta
zero((y-1)**2*s.diff(Sc,y)+Lc*Sc+2*y*y,
     'complex-coefficient negative-theta control survives')
check(s.simplify(s.im(Sc.subs(y,0))) != 0,
      'complex control fails required coefficient descent')

# Full scalar survivors and out-of-class chart checks.
zero(original_square(0,b*y,b), 'degree-zero arbitrary-b survivor')
for dd in (3,4,9):
    aa=s.Symbol('a')
    zero(original_square(y**dd,aa*y**(2*dd),0)
         -((6-8*dd)*aa*aa-3*aa+Q(3,8))*y**(4*dd),
         f'both homogeneous leading roots d={dd}')
x=s.Symbol('x')
def jac(F,G):
    return s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x)
AC=x*x*y*(y+1)**3
AD=x*y*(y+1)
zero(jac(AC,AD)-AC, 'Abhyankar bracket, no scalar transfer')
FF=x+y**3
zero(jac(FF,y+FF**4)-1, 'triangular automorphism, no scalar transfer')
ww=x+y*y
zero(jac(ww**2,ww**3), 'Jacobian-zero composition, no scalar transfer')
if hasattr(signal,'SIGALRM'):
    signal.alarm(0)
if COUNT != 62:
    raise AssertionError(f'FAIL check-count guard: {COUNT} != 62')
print(f'{COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
print('Scope: stated sector only; no arbitrary mixed-sector or B16 closure.')

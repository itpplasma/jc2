#!/usr/bin/env python3
"""R8-3 exact identity regressions; not an all-profile emptiness certificate.
Requires SymPy. No Groebner basis, networking, repository writes, or OCR.
The uniform claims are proved in the companion note, not inferred here.
Frozen predictions: 54 PASS, 0 FAIL; the full square syzygy, origin rows,
first-variation coefficients, CRT discriminant, integer-degree resultant,
its exact quadratic remainder, and degree-48 row cancellation agree.
The origin oracle retains arbitrary fourth- and fifth-order q jets.
No arbitrary-profile emptiness, fixed-degree unit ideal, or chart transfer
is certified. Each prediction is reported separately; failures raise even
when Python is run with optimization enabled.
"""
import math
import signal
import time
import sympy as s

started = time.monotonic()
if hasattr(signal, "SIGALRM"):
    def timeout_handler(_signum, _frame):
        raise TimeoutError("55-second checker limit")
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(55)

Q = s.Rational
y = s.Symbol("y")
passes = 0

def zero(expr, label):
    global passes
    value = s.cancel(s.expand(expr))
    if value != 0:
        raise AssertionError(f"FAIL {label}: {value}")
    passes += 1
    print(f"PASS {label}")

def trunc(expr, order):
    return s.series(expr, y, 0, order).removeO().expand()

def residual(q, A, m, b):
    B0 = m*q/4 - b*y/6
    return s.expand(6*(A-q*q/4+B0)**2 - 4*y*A*s.diff(A,y)
                    - 6*B0**2 + b*y*q*q)

def origin_E(q, T, m, b, order):
    C = q*q-2*m*q+4*b*y
    A = trunc(C/(4*(1-2*y*T)), order+1)
    return residual(q, A, m, b)

# Off-locus identity, with the original square and independent jets.
q, A, Ad, T, m, b = s.symbols("q A Ad T m b")
R = 1-2*y*T
C = q*q-2*m*q+4*b*y
B0 = m*q/4-b*y/6
E = 6*(A-q*q/4+B0)**2-4*y*A*Ad-6*B0**2+b*y*q*q
F = Ad-6*y*T*T*A-b*(1+3*y*T)+Q(3,2)*m*q*T
zero(E+4*A*y*F-(Q(3,8)*q*q+Q(3,2)*A*(R-2))*(C-4*A*R),
     "complete residual syzygy")

# Exact three-term equation used to test the abc approach.
pv,nv,bv,pd,bd = s.symbols("P N B Pd Bd")
Fabc = (pd*bv+pv*bd)/4-6*y*(nv/pv)**2*(pv*bv/4)-b*(1+3*y*nv/pv)
zero(4*pv*Fabc-(pv*(pd*bv+pv*bd)-6*y*nv*nv*bv-4*b*(pv+3*y*nv)),
     "three-term polynomial identity")

# Both leading roots are retained algebraically.
th, d = s.symbols("theta d")
a = 1/(4*(1-2*th))
fd = (6-8*d)*a*a-3*a+Q(3,8)
zero(fd-(3*th*th-d)/(2*(2*th-1)**2), "leading-root dictionary")

# All displayed origin rows come from the original square.
a2,a3,t2,t3,t4 = s.symbols("a2 a3 t2 t3 t4")
Tjet = t2*y*y+t3*y**3+t4*y**4
a4,a5 = s.symbols("a4 a5")
Ej = origin_E(m+a2*y*y+a3*y**3+a4*y**4+a5*y**5,Tjet,m,b,5)
zero(sum(Ej.coeff(y,j)*y**j for j in range(4)), "m!=0 lower origin rows")
E4 = m*m*(a2*a2+5*b*t2-m*m*t3/2)
E5 = (-8*a2*a2*b+5*a2*a3*m*m+3*a2*m**3*t2
      -40*b*b*t2+18*b*m*m*t3-2*m**4*t4)/2
zero(Ej.coeff(y,4)-E4, "m!=0 row 4")
zero(Ej.coeff(y,5)-E5, "m!=0 row 5")
zero(E5.subs({a2:0,b:m*m*t3/(10*t2)})
     -m**4*(7*t3*t3-10*t2*t4)/(10*t2), "zero-jet branch")
eta,u = s.symbols("eta u")
Ej0 = origin_E(eta*y*y+u*y**3,Tjet,0,b,6)
zero(sum(Ej0.coeff(y,j)*y**j for j in range(5)), "m=0 lower origin rows")
zero(Ej0.coeff(y,5)+b*(4*eta*eta+20*b*t2), "m=0 row 5")
zero(Ej0.coeff(y,6)+10*b*eta*u+28*b*b*t3, "m=0 row 6")

# Uniform first-variation formulas: finite regressions, not their proof.
eps = s.Symbol("eps")
for k in (2,3,4):
    for n in (k+1,k+2):
        base = eta*y**k
        Tloc = 2*y**(2*k-2)+3*y**(2*k-1)
        index = n+k+1
        diff = (origin_E(base+eps*y**n,Tloc,0,b,index)
                -origin_E(base,Tloc,0,b,index))
        zero(sum(diff.coeff(y,j)*y**j for j in range(index)),
             f"m=0 lower variations k={k} n={n}")
        zero(diff.coeff(y,index)+2*b*eta*(n+k)*eps,
             f"m=0 leading variation k={k} n={n}")
for n in (3,4,5):
    index = n+2
    base = m+a2*y*y
    diff = (origin_E(base+eps*y**n,Tjet,m,b,index)
            -origin_E(base,Tjet,m,b,index))
    zero(sum(diff.coeff(y,j)*y**j for j in range(index)),
         f"m!=0 lower variations n={n}")
    zero(diff.coeff(y,index)-m*m*(n+2)*a2*eps/2,
         f"m!=0 leading variation n={n}")

# CRT geometry without choosing either leading or beta root.
beta = s.Symbol("beta", nonzero=True)
theta = (beta-1)**2/beta**2
P = (y-1)**2*(y-beta)
N = theta*y*y
D = s.expand(P-2*y*N)
Tr = N/P
zero(s.limit((y-beta)*Tr,y,beta)-1, "simple-A residue")
zero(s.limit((y-1)**2*Tr,y,1)-theta/(1-beta), "contact double pole")
zero(s.limit(s.diff((y-1)**2*Tr,y),y,1)-(theta-1), "contact residue")
zero(s.discriminant(D,y)+4*(beta-1)**4*(2*beta+25)/beta**2,
     "CRT cubic discriminant")
zero(D.subs(y,0)+beta, "D(0)")
zero(D.subs(y,1)+2*theta, "D(1)")
zero(D.subs(y,beta)+2*theta*beta**3, "D(beta)")
zero(((y-1)**3*(y-beta)*D).subs(y,0)+beta**2,
     "origin coefficient of CRT variation")
tau2 = -theta/beta
zero(trunc(Tr,5)-(tau2*y*y+tau2*(2+1/beta)*y**3
                         +tau2*(3+2/beta+1/beta**2)*y**4),
     "CRT origin moments")
z = s.Symbol("z")
zero(7*(2+z)**2-10*(3+2*z+z*z)+(3*z*z-8*z+2),
     "zero-jet moment obstruction")
zero(s.rem(3*(1-z)**4,3*z*z-8*z+2,z)-(44*z-5)/9,
     "quadratic remainder for hand-proof of resultant")
res = s.resultant(3*z*z-8*z+2,d-3*(1-z)**4,z)
zero(res-3*(27*d*d-322*d+243), "all-degree integer obstruction")
discriminant = 322**2-4*27*243
if math.isqrt(discriminant)**2 == discriminant:
    raise AssertionError("FAIL nonsquare integer-degree discriminant")
passes += 1
print("PASS nonsquare integer-degree discriminant")
# d=11 calibration is exact over the full beta polynomial, not one root.
beta11 = 3*(beta-1)**4-11*beta**4
bad = beta*(beta-1)*(2*beta+25)*(beta**2-2*(beta-1)**2)
zero(s.gcd(beta11,bad)-1, "d=11 all roots, nondegenerate CRT moduli")

# Degree-48 hostile control and its canceled cubic row.
T48 = 4*y*y/((y-1)**2*(y+1))
eta48 = 2*s.sqrt(15)
E48 = origin_E(eta48*y*y+u*y**3,T48,0,-3,6)
zero(E48.coeff(y,6)-(60*s.sqrt(15)*u-1008), "d=48 hostile row")
zero(E48.coeff(y,6).subs(u,28*s.sqrt(15)/25), "d=48 row cancellation")

# Construct an actual formal m=0 lift by the linear A-equation.
order = 10
Ts = trunc(T48,order+1)
As = s.Integer(0)
for j in range(order):
    rhs = s.expand(6*y*Ts*Ts*As-3*(1+3*y*Ts))
    As += rhs.coeff(y,j)*y**(j+1)/Q(j+1)
Qs = trunc(4*(1-2*y*Ts)*As+12*y,order+1)
qhat = trunc(eta48*y*y*s.sqrt(trunc(Qs/(60*y**4),7)),8)
formalE = origin_E(qhat,T48,0,-3,10)
zero(sum(formalE.coeff(y,j)*y**j for j in range(11)), "formal lift m=0")
zero(qhat.coeff(y,3)-28*s.sqrt(15)/25, "lifted cubic coefficient")

# Construct the regular m!=0 lift by the proved triangular recurrence.
mval,bval = s.Integer(2),s.Integer(1)
a2val = 2*s.sqrt(-3)
qhat1 = mval+a2val*y*y
for n in range(3,7):
    en = origin_E(qhat1,T48,mval,bval,n+2).coeff(y,n+2)
    qhat1 += s.simplify(-2*en/(mval*mval*(n+2)*a2val))*y**n
formalE1 = origin_E(qhat1,T48,mval,bval,8)
zero(sum(formalE1.coeff(y,j)*y**j for j in range(9)), "formal lift m!=0")

# Surviving and out-of-class hostile controls.
zero(residual(m,-m*m/4+b*y,m,b), "degree-zero arbitrary-b survivor")
for degree in (3,4,8):
    aa = s.Symbol("a")
    zero(residual(y**degree,aa*y**(2*degree),0,0)
         -((6-8*degree)*aa*aa-3*aa+Q(3,8))*y**(4*degree),
         f"both homogeneous leading roots d={degree}")
x = s.Symbol("x")
def jac(f,g):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
AC = x*x*y*(y+1)**3
AD = x*y*(y+1)
zero(jac(AC,AD)-AC, "Abhyankar bracket, no scalar transfer")
f = x+y**3
g = y+f**4
zero(jac(f,g)-1, "triangular automorphism, no scalar transfer")
w = x+y*y
zero(jac(w*w,w**3), "Jacobian-zero composition, no scalar transfer")
if hasattr(signal, "SIGALRM"):
    signal.alarm(0)
if passes != 54:
    raise AssertionError(f"FAIL expected 54 checks, executed {passes}")
print(f"{passes} PASS, 0 FAIL; {time.monotonic()-started:.3f} s")
print("Scope: exact identities and finite regressions; no universal emptiness claim.")

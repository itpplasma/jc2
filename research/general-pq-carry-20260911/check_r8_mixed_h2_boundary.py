#!/usr/bin/env python3
"""AUTHOR PROOF checker for the fixed h=2,s=0,d=9 boundary.
Frozen predictions: 29 PASS, 0 FAIL; source b*lambda^2=-5*u*t^8; contact modulus F;
A1,A2 derivative factors; exact resultant; double-contact value.
All polynomials originate in W and the original square. A separately
constructed Sylvester determinant verifies the univariate resultant.
No rational Groebner basis; no arbitrary-profile emptiness claim.
"""
import signal
import time
import sympy as s

START=time.monotonic()
COUNT=0
Q=s.Rational
y,t,u,th=s.symbols('y t u theta')

def timeout_handler(_signum,_frame):
    raise TimeoutError('55-second checker cap')
if hasattr(signal,'SIGALRM'):
    signal.signal(signal.SIGALRM,timeout_handler)
    signal.alarm(55)

def check(ok,label):
    global COUNT
    if not ok:
        raise AssertionError('FAIL '+label)
    COUNT+=1
    print('PASS '+label)

def zero(expr,label):
    check(s.cancel(s.expand(expr))==0,label)

def square(q,A,b):
    B0=-b*y/6
    return s.expand(6*(A-q*q/4+B0)**2-4*y*A*s.diff(A,y)
                    -6*B0**2+b*y*q*q)

# Independent-jet original-square and full-residual identity.
qq,qd,AA,Ad,TT,Td,b=s.symbols('q qd A Ad T Td b')
R=1-2*y*TT
Rd=-2*TT-2*y*Td
C=qq*qq+4*b*y
B0=-b*y/6
E=6*(AA-qq*qq/4+B0)**2-4*y*AA*Ad-6*B0**2+b*y*qq*qq
FT=Ad-6*y*TT*TT*AA-b*(1+3*y*TT)
Def=C-4*AA*R
zero(E+4*AA*y*FT-(Q(3,8)*qq*qq+Q(3,2)*AA*(R-2))*Def,
     'original square syzygy')
Defd=2*qq*qd+4*b-4*Ad*R-4*AA*Rd
BT=Rd+6*y*R*TT*TT
JT=2*y*Td+TT+2*y*TT*TT
zero(2*R*qq*qd-qq*qq*BT+4*b*y*JT-(R*Defd-Def*BT+4*R*R*FT),
     'full-residual differentiated identity')

H=(y-1)*(y-t)
N=y*y*(th*y+u)
P=H*H
W=s.expand(2*y*(s.diff(N,y)*P-N*s.diff(P,y))+N*P+2*y*N*N)
lam=th*(2*th-1)
q=s.expand(H*W/lam)
zero(s.Poly(W,y).LC()-lam, 'W leading coefficient')
zero(q.coeff(y,9)-1, 'boundary q is monic degree nine')
zero(q.coeff(y,2)-5*u*t**3/lam, 'q origin coefficient from W')
zero(s.expand(N).coeff(y,2)/P.subs(y,0)-u/t**2, 'T origin coefficient')
eta,tau=s.symbols('eta tau')
Ajet=b*y+(eta*eta/4+2*b*tau)*y**4
Ejet=square(eta*y*y,Ajet,b)
zero(Ejet.coeff(y,5)+4*b*eta*eta+20*b*b*tau,
     'source row from original square')
bval=-5*u*t**8/lam**2
zero((4*b*eta*eta+20*b*b*tau).subs({eta:5*u*t**3/lam,tau:u/t**2,b:bval}),
     'source determines b')

U=N+2*H*s.diff(H,y)
F=6*y*y*N**4*(N-2*H*s.diff(H,y))-5*u*t**8
zero(s.rem(W-2*y*N*(N-2*H*s.diff(H,y)),H*H,y),
     'W contact remainder with multiplicities')
zero(s.rem((3*W*W*U-10*u*t**8)-2*F,H*H,y),
     'contact modulus from C1 congruence')
A1=17*th+12*u-2*(t-1)**2
A2=17*th*t*t+12*u*t-2*(t-1)**2
zero(s.diff(F,y).subs(y,1)-6*(th+u)**4*A1,
     'distinct first-contact derivative')
zero(s.diff(F,y).subs(y,t)-6*t**10*(th*t+u)**4*A2,
     'distinct second-contact derivative')
zero(A2-t*A1-(t-1)*(17*th*t+2*(t-1)**2),
     'two-contact compatibility factor')
uv=-17*th*(t+1)/12
zero(A1.subs(u,uv)+(17*th*t+2*(t-1)**2),
     'eliminated u without choosing theta sign')
p=4*(t-1)**4-867*t*t
g=32640*t**8*(t+1)-(17*t+5)**5
zero(289*t*t*((-2*(t-1)**2/(17*t))**2-3)-p,
     'leading equation gives p')
F1=s.expand(F.subs(y,1).subs(u,uv))
zero(s.rem(F1-th*g/4608,th*th-3,th), 'value row gives g')

# Two independent exact engines for this small, completely specified certificate.
expected=s.Integer('-1147522142554245979158448422995497833679616')
res=s.resultant(p,g,t)
zero(res-expected, 'exact univariate resultant')
pc=s.Poly(p,t).all_coeffs()
gc=s.Poly(g,t).all_coeffs()
n,m=len(pc)-1,len(gc)-1
rows=[]
for shift in range(m):
    rows.append([0]*shift+pc+[0]*(m-1-shift))
for shift in range(n):
    rows.append([0]*shift+gc+[0]*(n-1-shift))
mat=s.Matrix(rows)
check(mat.shape==(13,13), 'Sylvester matrix size')
zero(mat.det(method='bareiss')-expected, 'independent Sylvester determinant')
check(expected!=0, 'nonzero resultant rejects every complex common root')

# Collision: H=(y-1)^2, so do not divide by t-1.
zero(s.diff(F,y).subs({y:1,t:1})-6*(th+u)**4*(17*th+12*u),
     'double-contact derivative')
collision=s.expand(F.subs({y:1,t:1}).subs(u,-17*th/12))
zero(s.rem(collision,th*th-3,th)-Q(29515,4608)*th,
     'double-contact nonzero value')

# Scalar survivors and out-of-class hostile chart identities.
zero(square(0,b*y,b), 'degree-zero arbitrary-b survivor')
for dd in (3,4,9):
    aa=s.Symbol('a')
    zero(square(y**dd,aa*y**(2*dd),0)
         -((6-8*dd)*aa*aa-3*aa+Q(3,8))*y**(4*dd),
         f'both homogeneous roots d={dd}')
x=s.Symbol('x')
def jac(f,g):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)
CC=x*x*y*(y+1)**3
DD=x*y*(y+1)
zero(jac(CC,DD)-CC, 'Abhyankar bracket, no scalar transfer')
f=x+y**3
zero(jac(f,y+f**4)-1, 'triangular automorphism, no scalar transfer')
w=x+y*y
zero(jac(w*w,w**3), 'Jacobian-zero composition, no scalar transfer')
if hasattr(signal,'SIGALRM'):
    signal.alarm(0)
if COUNT != 29:
    raise AssertionError(f'FAIL check-count guard: {COUNT} != 29')
print(f'{COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
print('Scope: fixed d=9 h=2 s=0 certificate; all-degree corollary uses low-d inputs.')

#!/usr/bin/env python3
"""Exact companion for the h=1,s=2k-2 Laguerre collapse.

The finite k gcd checks are labelled regressions only.  The universal claims
checked here are algebraic identities proved separately in the note.
"""
import signal, time
import sympy as sp

START=time.monotonic()
signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('55 second cap')))
signal.alarm(55)
COUNT=0

def ck(name, expr):
    global COUNT
    z=sp.factor(sp.cancel(expr))
    if z != 0:
        raise AssertionError(f"{name}: {z}")
    COUNT += 1

def L(n,a,x):
    return sp.assoc_laguerre(n,a,x)

x,a=sp.symbols('x a')
# Universal Laguerre identities, replayed symbolically for a range of n;
# the note proves them directly from the explicit finite sum/recurrence.
for n in range(1,8):
    ck(f'derivative n={n}', sp.diff(L(n,a,x),x)+L(n-1,a+1,x))
    ck(f'contiguous n={n}', L(n,a+1,x)-L(n,a,x)-L(n-1,a+1,x))
    ck(f'recurrence n={n}',
       (n+1)*L(n+1,a,x)+(x-2*n-a-1)*L(n,a,x)+(n+a)*L(n-1,a,x))

# Reconstruct the complete divisor equation for three symbolic even degrees.
y,th,de=sp.symbols('y th de')
for ss in (2,4,6):
    alpha=th-ss-1
    A=L(ss,alpha,de)
    B=L(ss,alpha+1,de)
    gam=sp.cancel(de*B/A-th)
    S=sum(L(n,alpha,de)/A*y**n for n in range(ss+1))
    eq=(y-1)**2*sp.diff(S,y)+((th-ss)*(y-1)+de)*S-y**ss*(gam+th*y)
    ck(f'divisor reconstruction s={ss}', sp.together(eq))
    ck(f'monic s={ss}', sp.expand(S).coeff(y,ss)-1)
    ck(f'S0 s={ss}', S.subs(y,0)-1/A)
    ck(f'M1 s={ss}', gam+th-de*B/A)
    # Useful identity x B' = theta A-(theta-s)B at alpha=theta-s-1.
    ck(f'B derivative s={ss}', de*sp.diff(B,de)-th*A+(th-ss)*B)

# Abstract reductions for v=0 and v=3.
k,A,B=sp.symbols('k A B', nonzero=True)
M1=de*B/A
gam=M1-th
C0=(2*de*(3*k-2)+2*k-th)*B+2*th*A
O0=3*(4*k-3)*de*B**2*(de*B-th*A)-k
ck('v0 contact from general contact',
   A*B*(2*de*(3*k-2+th/M1)-(th-2*k))-A*C0)
# Compact v0 origin after using C0.
R0=2*de*(3*k-1)+2*k-th
ck('v0 compact origin',
   (2*O0*B).subs(th*A, -sp.Rational(1,2)*(2*de*(3*k-2)+2*k-th)*B)
   -(3*(4*k-3)*de*B**3*R0*2-2*k*B))

C3=(2*de*(3*k-1)-(2*k-th))*B+4*th*A
O3=k*(4*k-3)*(de*B-th*A)-12*de**5*B**4
R3=2*de*(3*k+1)-(2*k-th)
# Contact equation after v=3 saturation, in gamma/M1 form.
contact3=de-M1*(2*k-th)/(2*(gam*(3*k-1)+th*(3*k+1)))
ck('v3 contact reduction', sp.together(contact3*A*2*(gam*(3*k-1)+th*(3*k+1))-de*C3/B))
# At C3=0: delta B-theta A = B R3/4.
ck('v3 R3 reduction',
   (de*B-th*A).subs(th*A, -sp.Rational(1,4)*(2*de*(3*k-1)-(2*k-th))*B)
   -B*R3/4)

# Exact coprimality regressions, NOT the all-k proof.
def gcd_degree_v3(kk):
    ss=2*kk-2
    z=sp.symbols('z')
    tv=sp.sqrt(sp.Rational(3*kk+2,3))
    alpha=tv-ss-1
    AA=sp.expand(L(ss,alpha,z))
    BB=sp.expand(L(ss,alpha+1,z))
    CC=sp.expand((2*z*(3*kk-1)-(2*kk-tv))*BB+4*tv*AA)
    OO=sp.expand(kk*(4*kk-3)*(z*BB-tv*AA)-12*z**5*BB**4)
    return sp.Poly(CC,z,extension=tv).gcd(sp.Poly(OO,z,extension=tv)).degree()

def gcd_degree_v0(kk):
    ss=2*kk-2
    z=sp.symbols('z')
    tv=sp.sqrt(sp.Rational(3*kk-1,3))
    alpha=tv-ss-1
    AA=sp.expand(L(ss,alpha,z))
    BB=sp.expand(L(ss,alpha+1,z))
    CC=sp.expand((2*z*(3*kk-2)+2*kk-tv)*BB+2*tv*AA)
    OO=sp.expand(3*(4*kk-3)*z*BB**2*(z*BB-tv*AA)-kk)
    return sp.Poly(CC,z,extension=tv).gcd(sp.Poly(OO,z,extension=tv)).degree()

for kk in range(2,9):
    ck(f'v3 gcd regression k={kk}', gcd_degree_v3(kk))
    ck(f'v0 gcd regression k={kk}', gcd_degree_v0(kk))

signal.alarm(0)
print(f'{COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')
print('Finite gcd scope: k=2..8 regressions only; no all-k emptiness inference.')

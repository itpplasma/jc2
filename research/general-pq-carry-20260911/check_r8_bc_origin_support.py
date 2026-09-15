#!/usr/bin/env python3
"""R8-4 continuation: exact source-window and support-gap checks.

Predictions recorded before computation:
* The ORIGINAL corrected square with m=0, q=O(y^k) agrees through
  degree 2k with its q=0 specialization; no q term is dropped later.
* A/y has the universal coefficient recurrence in Theorem 1.
* Its normalized coefficients alternate strictly in sign, with no zero.
* A gap of weight 2d-j gives the stated NONZERO first failing row.
* For two active drops 4<=r<s, ONE OF THE FIRST THREE mandatory
  weights is absent, with no extra k bound. Exact test, not extrapolation.
* The concrete two-root d=12 high-row controls have squarefree A/y.
These tests are regressions of the paper's uniform proofs. No Groebner
basis, external CAS, network, or repository import is used. SIGALRM 55 s.
"""
from __future__ import annotations
import math
import signal
import time
from fractions import Fraction
import sympy as S

START = time.monotonic()
COUNT = 0

def timeout_handler(*_):
    raise TimeoutError('55-second checker cap')
if hasattr(signal, 'SIGALRM'):
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(55)

def check(name, ok):
    global COUNT
    if not bool(ok):
        print('FAIL', name)
        raise AssertionError(name)
    COUNT += 1
    print('PASS', name)

def zero(expr):
    return S.cancel(S.expand(expr)) == 0

y, t = S.symbols('y t')
b, c = S.symbols('b c', nonzero=True)

def original_square(q, A, m=0, Bpar=b, Cpar=c):
    B = m*q/4-Bpar*y/6
    return S.expand(6*(A-q*q/4+B)**2-4*y*A*S.diff(A,y)
                    -6*B**2+Bpar*y*q*q+m*Cpar*y*y*q+2*Bpar*Cpar*y**3)

def positive_coefficients(nmax):
    f = [Fraction(0), Fraction(1)]
    for n in range(2, nmax+1):
        f.append(Fraction(n-1,2*n-1)*sum(f[i]*f[n-i] for i in range(1,n)))
    return f

f = positive_coefficients(30)
check('positive rational recurrence through n=30', all(x>0 for x in f[1:]))
check('first universal coefficients', f[1:5] == [Fraction(1),Fraction(1,3),Fraction(4,15),Fraction(29,105)])

# Independent oracle: determine each new A coefficient by expanding the
# original square, not by evaluating the proposed recurrence.
A = b*y+c*y*y
for j in range(3,10):
    aj = S.Symbol('aj')
    row = original_square(S.Integer(0), A+aj*y**j).coeff(y,j+1)
    slope = S.diff(row,aj)
    check(f'original-square pivot j={j}', zero(slope+2*b*(2*j-3)))
    recovered = S.cancel(-row.subs(aj,0)/slope)
    expected = (-1)**(j-2)*S.Rational(f[j-1].numerator,f[j-1].denominator)*c**(j-1)/b**(j-2)
    check(f'original-square recurrence j={j}', zero(recovered-expected))
    # Omit precisely this next coefficient: this is the gap certificate.
    gap = 2*(2*j-3)*(-1)**(j-2)*S.Rational(f[j-1].numerator,f[j-1].denominator)*c**(j-1)*b**(3-j)
    check(f'first failing row j={j}', zero(row.subs(aj,0)-gap))
    A += recovered*y**j

# A generic order-k q is used in the actual square, including its first
# two nonzero jet coefficients. The first source term must survive.
h0,h1 = S.symbols('h0 h1', nonzero=True)
for k in range(2,8):
    q = y**k*(h0+h1*y)
    AA = b*y+c*y*y+S.Symbol('a3')*y**3
    diff = S.Poly(original_square(q,AA)-original_square(S.Integer(0),AA),y)
    check(f'exact untouched window k={k}', all(diff.nth(n)==0 for n in range(2*k+1)))
    check(f'first source row k={k}', zero(diff.nth(2*k+1)+S.Rational(3,2)*b*h0*h0))

# The recurrence itself is checked for a symbolic index by a generic
# coefficient convolution (the symmetrized derivative contributes n).
u0,u1,u2,u3 = S.symbols('u0 u1 u2 u3')
FF = 1+t+u0*t**2+u1*t**3+u2*t**4+u3*t**5
D = b*FF.subs(t,c*y/b)
E0 = original_square(S.Integer(0),y*D)
phi = FF**2-2*t*FF*S.diff(FF,t)-FF+t
check('universal differential identity from square', zero(E0-2*b*b*y*y*phi.subs(t,c*y/b)))

# Scalar pivots of the complete DESCENDING construction, both leading
# roots. This is a regression of the imported reviewed Theorem 2.
th,r = S.symbols('th r')
d = 3*th**2
a = 1/(4*(1-2*th))
check('leading root symbolic', zero((6-8*d)*a*a-3*a+S.Rational(3,8)))
check('descending a_j pivot symbolic', zero(((12-8*d-4*r)*a-3)-(r+6*th**2-6*th)/(2*th-1)))
check('b pivot symbolic', zero((6-8*d)*a-S.Rational(3,2)-3*th))

# Imported support mechanism independently replayed by ORIGINAL-square
# descending elimination over rational leading roots at d=3,12.
# This function uses a new symbol at every row; no residual row is imposed.
def descend(q, dval, aval):
    AA = aval*y**(2*dval)
    X = S.Symbol('X')
    for j in range(2*dval-1,1,-1):
        row = S.Poly(original_square(q,AA+X*y**j,0,S.Integer(0),S.Integer(0)),y).nth(2*dval+j)
        value = S.cancel(-row.subs(X,0)/S.diff(row,X))
        AA += value*y**j
    cv = S.Poly(AA,y).nth(2)
    row = S.Poly(original_square(q,AA+X*y,0,X,cv),y).nth(2*dval+1)
    bv = S.cancel(-row.subs(X,0)/S.diff(row,X))
    return S.Poly(AA+bv*y,y), bv, cv

# Bounded scouting (floats) in the parent run suggested alternating tails
# for q=y^d+y^(d-1); it is NOT a theorem or a load-bearing check here.
# The actual support examples below are exact at both d=12 rational roots.
for av in (S.Rational(-1,12),S.Rational(1,20)):
    dval=12; drops=(4,7); q=y**12+2*y**8+3*y**5
    AA,bv,cv=descend(q,dval,av)
    sem={0}
    for n in range(1,2*dval):
        if any(n-z in sem for z in drops): sem.add(n)
    check(f'complete high-row support, root {av}', all(AA.nth(j)==0 for j in range(1,2*dval+1) if 2*dval-j not in sem))
    check(f'weight-17 gap, root {av}', AA.nth(7)==0)
    DP=AA.exquo(S.Poly(y,y))
    check(f'many SIMPLE roots in high-row control, root {av}',S.gcd(DP,DP.diff()).degree()==0)
    check(f'high rows really vanish, root {av}', all(S.Poly(original_square(q,AA.as_expr(),0,bv,cv),y).nth(j)==0 for j in range(2*dval+1,4*dval+1)))
    check(f'bc open in exact control, root {av}', bv*cv != 0)
    check(f'control is NOT a full solution, root {av}', original_square(q,AA.as_expr(),0,bv,cv)!=0)

# All-complex semigroup consequences: the arithmetic here is finite
# regression; the interval and Frobenius arguments in the note are all-d.
for rr in range(4,16):
    for ss in range(rr+1,25):
        if math.gcd(rr,ss)!=1: continue
        kk=(rr+2)//2  # ceil((r+1)/2)
        lo=2*ss+1; hi=2*(ss+kk)-1
        F=rr*ss-rr-ss
        w=lo+(F-lo)%rr
        sem={0}
        for n in range(1,hi+1):
            if n-rr in sem or n-ss in sem: sem.add(n)
        assert lo<=w<=hi and w<=F and w not in sem
check('two-drop gap formula for all coprime 4<=r<=15, r<s<=24', True)

# Stronger proof: at these three weights an s-multiplicity >=3 is too
# large and multiplicity 2 leaves h=1,2,3, not divisible by r>=4.
for rr in range(4,101):
    for ss in range(rr+1,300):
        hh=next(h for h in (1,2,3) if (2*ss+h)%rr not in (0,ss%rr))
        w=2*ss+hh
        assert all((w-j*ss)<0 or (w-j*ss)%rr!=0 for j in range(3))
        assert w<3*ss
check('THREE-WEIGHT obstruction, no gcd or k restriction, r=4..100',True)
check('three-weight threshold r>=4 is genuine',all(any((n-j*4)>=0 and (n-j*4)%3==0 for j in range(n//4+1)) for n in (9,10,11)))

for ss in range(2,40):
    lower=(2*ss+1)//3+1
    sem={0}
    for n in range(1,2*ss+2):
        if any(n-z in sem for z in range(lower,ss+1)): sem.add(n)
    assert 2*ss+1 not in sem
check('upper-band support obstruction s=2..39',True)

# The new band theorem is not implied by b/c weight membership alone.
for dd in (8,9,12,20):
    sem={0}
    for n in range(1,2*dd):
        if n-4 in sem or n-5 in sem: sem.add(n)
    check(f'old endpoint support passes, new interval fails d={dd}', 2*dd-2 in sem and 2*dd-1 in sem and 11 not in sem)

# Hostile bracket controls, computed directly. No ODE image is asserted.
x=S.Symbol('x')
def jac(P,Q): return S.expand(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))
C=x*x*y*(y+1)**3; DD=x*y*(y+1)
check('Abhyankar bracket is C, not normalized GGV',zero(jac(C,DD)-C))
P=x+y**5;Q=y+P**3
check('triangular automorphism bracket',jac(P,Q)==1)
check('Jacobian-zero composition',jac(P**2,P**3)==0)
for dd in (3,12):
    for av in S.solve((6-8*dd)*S.Symbol('a')**2-3*S.Symbol('a')+S.Rational(3,8),S.Symbol('a')):
        check(f'b=c=0 homogeneous solution retained d={dd}, a={av}',original_square(y**dd,av*y**(2*dd),0,S.Integer(0),S.Integer(0))==0)
if hasattr(signal,'SIGALRM'): signal.alarm(0)
print(f'SUMMARY: {COUNT} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')

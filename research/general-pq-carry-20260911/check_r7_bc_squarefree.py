#!/usr/bin/env python3
"""R7-3 exact regressions; standard tier only, no Groebner bases.
Predictions frozen before execution:
1. The original square gives V-A*M, the four origin rows vanish, and the
   natural squarefree slope trace is F_d(a)/a^2 at BOTH leading roots.
2. A trace-only auxiliary-V control has all listed traces zero but a
   NONZERO slope defect. It is not a solution of the prescribed quartic V.
Independent oracles: original square; quotient multiplication matrices;
polynomial residue calculations. Finite tests are not all-d proofs.
"""
import signal
import time
import sympy as s

START = time.monotonic()
signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('55 s cap')))
signal.alarm(55)
y, z, a, b, c, m, d = s.symbols('y z a b c m d')
passed = 0

def check(name, condition):
    global passed
    if not bool(condition):
        raise AssertionError('FAIL ' + name)
    passed += 1
    print('PASS ' + name)

def square(A, q, mu=m, bb=b, cc=c):
    B = mu*q/4-bb*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A,y)-6*B**2
                    +bb*y*q*q+mu*cc*y*y*q+2*bb*cc*y**3)

def pieces(A, q, mu=m, bb=b, cc=c):
    L=3*q*q-3*mu*q+2*bb*y
    M=4*y*s.diff(A,y)-6*A+L
    V=s.Rational(3,8)*q**4-s.Rational(3,4)*mu*q**3+s.Rational(3,2)*bb*y*q*q+mu*cc*y*y*q+2*bb*cc*y**3
    return s.expand(L), s.expand(M), s.expand(V)

def reduced(expr, D):
    num, den=s.fraction(s.cancel(expr))
    return s.rem(s.rem(num,D,y)*s.invert(den,D,y),D,y)

def mult_matrix(expr, D):
    n=s.degree(D,y)
    h=reduced(expr,D)
    return s.Matrix(n,n,lambda i,j:s.expand(s.rem(h*y**j,D,y)).coeff(y,i))

A=s.Function('A')(y); q=s.Function('q')(y)
L,M,V=pieces(A,q)
check('original square factorization',s.expand(square(A,q)-(V-A*M))==0)
q2,q3,q4,A3,A4=s.symbols('q2 q3 q4 A3 A4')
qj=m+q2*y**2+q3*y**3+q4*y**4
Aj=-m*m/4+b*y+c*y*y+A3*y**3+A4*y**4
Ej=square(Aj,qj)
for k in range(4): check('origin row '+str(k),Ej.coeff(y,k)==0)
Lj,Mj,Vj=pieces(Aj,qj)
check('m!=0 residue V/(y A^2)',s.residue(Vj/(y*Aj**2),y,0)==-6)
check('m!=0 residue L/(y A)',s.residue(Lj/(y*Aj),y,0)==0)
check('m=0 residue V/(y A^2)',s.residue((Vj/(y*Aj**2)).subs(m,0),y,0)==0)
check('m=0 residue L/(y A)',s.residue((Lj/(y*Aj)).subs(m,0),y,0)==2)
Fd=(6-8*d)*a*a-3*a+s.Rational(3,8)
for eps, rv, rl in [(0,-6,0),(1,0,2)]:
    trace=s.Rational(3,8)/a**2-rv-3/a+rl-4*(2*d-eps)
    check('symbolic trace, epsilon='+str(eps),s.factor(trace-Fd/a**2)==0)
# Multiplication-matrix oracle: the auxiliary V is DEFINED from A(M+U),
# not from the stated trace. Its jets and top agree with the quartic V;
# its middle coefficients do not. No full-system control is asserted.
for aa in [s.Rational(-1,4),s.Rational(1,12)]:
    for mm,eps in [(s.Integer(1),0),(s.Integer(0),1)]:
        Ac=aa*y**6+y+y**2-mm**2/4
        qc=y**3+mm
        Dc=s.cancel(Ac/y**eps)
        Lc,Mc,Vc=pieces(Ac,qc,mm,s.Integer(1),s.Integer(1))
        U=y**(4-eps)
        Vaux=s.expand(Ac*(Mc+U))
        check('control squarefree D '+str((aa,mm)),s.degree(s.gcd(Dc,s.diff(Dc,y)),y)==0)
        check('control quartic genuinely omitted '+str((aa,mm)),s.expand(Vaux-Vc)!=0)
        check('control matching top '+str((aa,mm)),s.expand(Vaux-Vc).coeff(y,12)==0)
        check('control matching low jets '+str((aa,mm)),all(s.expand(Vaux-Vc).coeff(y,k)==0 for k in range(4)))
        defect=(s.diff(Vaux,y)-s.diff(Ac,y)*(4*y*s.diff(Ac,y)+Lc))/(y*s.diff(Ac,y)**2)
        h=reduced(defect,Dc)
        check('control nonzero slope '+str((aa,mm)),h!=0)
        for r in range(4-2*eps):
            check('matrix trace '+str((aa,mm,r)),mult_matrix(h/y**r,Dc).trace()==0)
D0=(y-1)*(y-2)
T=mult_matrix(2*y-3,D0)
check('traceless unit',T.trace()==0 and T*T==s.eye(2))
Gram=s.Matrix(2,2,lambda i,j:mult_matrix(y**(i+j),D0).trace())
check('trace pairing nondegenerate',Gram.det()!=0)
signal.alarm(0)
print(f'{passed} PASS, 0 FAIL; {time.monotonic()-START:.3f} s')

#!/usr/bin/env python3
"""R7-4 complete-lift regressions. Predictions frozen before execution.
P9: the two primitive (W,E,p)=(2,3,0) first faces have no source.
P10: for every staircase (k+1,k,k-1), a strict first face surviving the
     necessary source tests must have slope one and least vertex (1,0).
     After polynomial kernel subtraction its angular root is z(z-beta)^k.
P11: the k=2 contact filter is empty; k=3 leaves only 3m-2n=1.
     Exact (m,n)=(3,4) contact pairs at BOTH quadratic roots survive.
P12: full coordinate determinants give child states (2,3,0),(3,2,1),
     (4,3,2) for the r=2,3,4 binomial controls; negative modes remain
     regular at the nonzero root, not at all angular points.
No Groebner basis, all tests exact; 55 second cap. Finite tests are not
an all-degree proof. Source matrices come from differentiation.
"""
from __future__ import annotations
from fractions import Fraction
import math, signal, time
import sympy as s
START=time.monotonic(); COUNT=0
z,x,t,tau=s.symbols('z x t tau')

def check(test,label):
    global COUNT
    if not test: raise AssertionError('FAIL: '+label)
    COUNT+=1

def eq(expr,label): check(s.cancel(expr)==0,label)

def jac(F,G,x,t): return s.diff(F,x)*s.diff(G,t)-s.diff(F,t)*s.diff(G,x)

def source_image(h,d,T,p,cap):
    rad=s.Poly(h,z).sqf_part().as_expr()
    images=[]
    for j in range(max(0,cap-int(s.degree(rad,z))+1)):
        V=rad*z**j
        images.append(s.cancel(d*s.diff(V,z)-T*s.diff(h,z)*V/h))
    nrows=1+max([p]+[int(s.degree(f,z)) for f in images if f!=0])
    M=s.Matrix(nrows,len(images),lambda i,j:s.expand(images[j]).coeff(z,i))
    rhs=s.Matrix([s.Integer(i==p) for i in range(nrows)])
    return M.rank()==M.row_join(rhs).rank()

def endpoints(W,E):
    out=set()
    for L in range(1,W):
      for K in range(E):
        theta=Fraction(E-K,W-L)
        if theta>Fraction(E,W):
            a,b=theta.denominator,theta.numerator
            out.add((L,K,a,b,b*W-a*E))
    return out

def normals_oracle(W,E):
    out=set()
    for a in range(1,W):
      for b in range(1,E+1):
       if math.gcd(a,b)!=1: continue
       D=b*W-a*E
       if D<=0: continue
       for L in range(1,W):
        for K in range(E):
         if b*L-a*K==D: out.add((L,K,a,b,D))
    return out

def staircase_tests():
    for k in range(2,13):
        W,E,p=k+1,k,k-1
        points=endpoints(W,E)
        check(points==normals_oracle(W,E),'independent complete first-edge enumeration')
        survived=[]
        for L,K,a,b,D in points:
            T=(p+1)*b-a
            check(T>0,'source stays positive before initial pole vanishes')
            q=Fraction(T*L,D)
            if q.denominator==1 and 1<=q<=p:
                survived.append((L,K,a,b,D,T))
        check(survived==[(1,0,1,1,1,k-1)],f'staircase surviving zero-resonance k={k}')
        beta=s.symbols('beta',nonzero=True)
        h=z*(z-beta)**k; V=z**(k-1)*(z-beta)
        eq(s.diff(V,z)-(k-1)*s.diff(h,z)*V/h+(k*k-k-1)*z**(k-1),
           'symbolic all-position source primitive')
        check(math.gcd(k*k-k-1,k-1)==1,'endpoint divisor excludes D=k-1')
    check(endpoints(2,3)=={(1,0,1,3,3),(1,1,1,2,1)},'constant-source primitive first graph')
    check(not source_image(z*(z-1),3,2,0,2),'constant graph first source fails')
    check(not source_image(z*(z-1),1,1,0,2),'constant graph second source fails')
    print('PASS: two independent first-edge enumerations and direct primitives')

def partitions(n, minimum=1):
    if n==0: yield ();return
    for j in range(minimum,n+1):
        for tail in partitions(n-j,j): yield (j,)+tail

def root_partition_tests():
    for k in range(2,8):
      for part in partitions(k):
        h=z
        for root,mult in enumerate(part,1): h*= (z-root)**mult
        check(source_image(h,1,k-1,k-1,k)==(len(part)==1),
              f'complete normalized source matrix k={k},partition={part}')
    print('PASS: repeated-root, distinct-root and zero-coefficient source strata')

def contact_tests():
    matches=[]
    for k in (2,3):
      Z=k*k-k-1
      for m in range(2,21):
       for n in range(m+1,36):
        if math.gcd(m,n)!=1: continue
        valid=[]
        for D in range(1,k):
         if Z%D: continue
         q=Fraction(D*(k*(m+n)-1),Z)
         if q.denominator!=1: continue
         b=q.numerator; a=k*b-(m+n)*D
         if a>0 and math.gcd(a,b)==1 and math.gcd(D,b)==1 and (m%b==0 or n%b==0):
            valid.append((D,a,b))
        check(bool(valid)==(k==3 and 3*m-2*n==1),'complete small-index contact arithmetic')
        if valid: matches.append((m,n))
    check((3,4) in matches and (5,7) in matches,'surviving family not silently discarded')
    for sign in (-1,1):
        B=(6+sign*s.sqrt(6))/18
        C=s.Rational(4,3); D=s.Rational(2,9)+4*B/3
        E=-s.Rational(4,81)+4*B/9
        f=z*(z*z+z+B);g=z*(z**3+C*z*z+D*z+E)
        eq(3*f*s.diff(g,z)-4*s.diff(f,z)*g+B*E*z,'both-root angular contact')
        F=x**9*t**3+x**5*t**2+B*x*t
        G=x**12*t**4+C*x**8*t**3+D*x**4*t**2+E*t
        eq(jac(F,G,x,t)-B*E*t,'both-root complete degree-one contact')
        FF=F.subs(x,x*t);GG=G.subs(x,x*t)
        eq(jac(FF,GG,x,t)-B*E*t**2,'both-root complete staircase contact')
        check(s.simplify(B*E)!=0,'source genuinely nonzero at both roots')
        check(s.Poly(FF,t).degree()==12 and s.Poly(GG,t).degree()==16,'full staircase top degrees')
        check(GG.subs(x,0)==E*t,'control still violates marked toric descent')
    print('PASS: exact contact arithmetic and genuine controls at BOTH algebraic roots')

def transport_tests():
    for r in (2,3,4):
        H=x**r*t-1
        B=t*H**(3 if r==2 else r-1)
        pulled=B.subs({x:tau**-1,t:tau**r*z},simultaneous=True)
        A=z*(z-1)**(3 if r==2 else r-1)
        eq(pulled-tau**r*A,'binomial physical pullback')
        det=s.det(s.Matrix([[s.diff(tau**-1,z),s.diff(tau**-1,tau)],
                           [s.diff(tau**r*z,z),s.diff(tau**r*z,tau)]]))
        eq(det-tau**(r-2),'exact source determinant')
        child=(r,int(s.Poly(A,z).degree()-1),r-2)
        check(child=={2:(2,3,0),3:(3,2,1),4:(4,3,2)}[r],'child state from definitions')
        neg=(x**2*t**-3).subs({x:tau**-1,t:tau**r*z},simultaneous=True)
        eq(neg-tau**(-2-3*r)*z**-3,'negative row retained')
        check(s.cancel(neg).subs(z,1).is_finite is not False,'negative row regular at nonzero root')
    print('PASS: exact source transport and negative-mode controls')

def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55s cap')))
        signal.alarm(55)
    staircase_tests();root_partition_tests();contact_tests();transport_tests()
    print(f'PASS: {COUNT} exact checks in {time.monotonic()-START:.3f}s; NO UNIVERSAL MARKED EMPTINESS CLAIM')
if __name__=='__main__':main()

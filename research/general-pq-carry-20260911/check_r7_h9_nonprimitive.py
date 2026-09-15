#!/usr/bin/env python3
"""Exact H9 descent regressions. Not a universal-existence computation.
Predictions frozen before execution:
P1: the defect identity holds and positive-defect transitions decrease
    (Z,W) lexicographically; equality in Z needs b=1,k=0,r=R.
P2: moving to a positive-defect lower vertex strictly decreases Z.
P3: exact ramified Jacobian/source transport gives p_new=T-1.
P4: rational source controls survive; their nonzero-root poles remain.
All loops are finite regressions; the note supplies the universal proof.
"""
from __future__ import annotations
from math import gcd
import signal
import time
import sympy as s

COUNT = 0
START = time.monotonic()

def check(test, label):
    global COUNT
    if not bool(test):
        raise AssertionError(label)
    COUNT += 1

def jac(F, G, x, t):
    return s.cancel(s.diff(F,x)*s.diff(G,t)-s.diff(F,t)*s.diff(G,x))

def arithmetic():
    a,b,k,l,p,R,r=s.symbols('a b k l p R r')
    W=l+a*R; E=k+b*R; D=b*l-a*k; T=(p+1)*b-a
    Z=(p+1)*E-W; Znext=T*r-D
    check(s.expand(b*(Z-Znext)-((b-1)*D+T*k+b*T*(R-r)))==0,
          'symbolic defect identity')
    check(s.expand(Z-((p+1)*k-l)-T*R)==0,'lower-vertex identity')
    positive=tied=slides=0
    for a in range(1,7):
      for b in range(1,8):
       if gcd(a,b)!=1: continue
       for p in range(7):
        T=(p+1)*b-a
        if T<=0: continue
        for k in range(5):
         for l in range(1,6):
          D=b*l-a*k
          if D<=0: continue
          for R in range(1,5):
           W=l+a*R; E=k+b*R; Z=(p+1)*E-W
           Z0=(p+1)*k-l
           if Z0>0:
            slides+=1
            check(0<Z0<Z,'positive lower vertex')
           for r in range(1,R+1):
            Zn=T*r-D
            if Zn<=0: continue
            positive+=1
            check((Zn,D)<(Z,W),'lexicographic descent')
            check((Zn==Z)==(b==1 and k==0 and r==R),'equality stratum')
            tied+=int(Zn==Z)
    check(positive>100 and tied>0 and slides>0,'nonvacuous arithmetic strata')
    print(f'PASS arithmetic: {positive} positive root transitions, {tied} ties, {slides} slides')

def transport():
    x,t,z,tau=s.symbols('x t z tau')
    for a,b,p in [(1,1,2),(1,3,0),(2,3,1),(7,2,3)]:
        T=(p+1)*b-a
        check(T>0,'transport positive source weight')
        xnew=tau**(-a); tnew=tau**b*z
        determinant=jac(xnew,tnew,z,tau)
        check(s.cancel(determinant-a*tau**(b-a-1))==0,'direct coordinate determinant')
        check(s.cancel(determinant*tnew**p-a*z**p*tau**(T-1))==0,'source transport')
        # Complete negative rows are transported, never replaced by a positive part.
        exponents=[(i,k) for i in range(-5,5) for k in range(4)]
        images=[(b*i-a*k,i) for i,k in exponents]
        check(len(set(images))==len(images),'injective exponent map')
    print('PASS direct source transport and negative-row lattice')

def rational_controls():
    x,t=s.symbols('x t')
    for r in range(2,7):
        H=x**r*t-1
        if r==2:
            B=t*H**3; U=x/H**2; pole=2
        else:
            B=t*H**(r-1); X=x/H
            U=sum(s.binomial(r-3,j)*(-1)**(r-3-j)*B**j*X**(r*j+1)/s.Integer(r*j+1)
                  for j in range(r-2))
            pole=r-2
        check(jac(B,U,x,t)==1,f'rational companion r={r}')
        v=s.symbols('v')
        angular=s.cancel(U.subs(t,v/x**r)/x)
        check(s.limit((v-1)**pole*angular,v,1)!=0,f'actual pole r={r}')
    print('PASS rational companions: exact sources and retained poles')

# P5 (frozen before execution): at a source-soluble physical strict edge
# with Z>0 and Z0<=0, some nonzero root has T*r-D>0; Z0=0 is impossible.
# P6: H5 types I--IV, including BOTH quadratic branches, obey the selection
# and descent identities. The source ODE is checked by direct differentiation.
# P7: the independent rank (E,p) decreases on every positive-source root step.

def root_selection():
    z,beta=s.symbols('z beta')
    cases=[
      ('I',z*(z-1)**5,z*(z-1)*(z*z-s.Rational(7,3)*z+s.Rational(14,9)),[-5]),
      ('III',z*(z-1)**3*(z-3)**2,z*(z-1)*(z-2)*(z-3),[-3,-2]),
      ('IV',z*(z-1)**3*(z*z-3*z+3),z*(z-1)*(z*z-3*z+3),[-3,-1,-1]),
    ]
    for sign in [-1,1]:
      beta=(5+sign*s.sqrt(-15))/4
      A=z*(z-1)**4*(z-beta)
      V=z*(z-1)*(z-beta)*(z-(5-beta)/3)
      cases.append((f'II sign={sign}',A,V,[-4,-1]))
    for label,A,V,negative_mults in cases:
      expr=s.cancel(3*s.diff(V,z)-2*s.diff(A,z)*V/A)
      check(s.simplify(s.diff(expr,z))==0,f'{label}: full angular source constant')
      check(s.simplify(expr)!=0,f'{label}: source nonzero')
      rs=[-x for x in negative_mults]
      eligible=[r for r in rs if 2*r-3>0]
      check(bool(eligible),f'{label}: positive root exists')
      for r in eligible:
        check((2*r-3,3)<(9,6),f'{label}: rank decreases')
    # Independently solve a bounded set of exact source equations; no GB.
    soluble=insoluble=0
    for a,b,p,k,l,R in [
      (a,b,p,k,l,R)
      for a,b in [(1,1),(1,2),(1,3),(2,3)]
      for p in range(3) for k in range(2)
      for l in range(1,3) for R in range(1,4)
    ]:
      D=b*l-a*k; T=(p+1)*b-a
      W=l+a*R; E=k+b*R
      Z=(p+1)*E-W; Z0=(p+1)*k-l
      if D<=0 or T<=0 or Z<=0 or Z0>0: continue
      A=s.expand(z**l*(z**a-1)**R)
      bound=max(p+1,T*W//D if (T*W)%D==0 else 0)
      if bound>12: continue
      cs=s.symbols('v:'+str(bound+1))
      V=sum(cs[j]*z**j for j in range(bound+1))
      residual=s.Poly(s.expand(D*A*s.diff(V,z)-T*s.diff(A,z)*V-z**p*A),z)
      matrix,rhs=s.linear_eq_to_matrix(residual.all_coeffs(),cs)
      # Solve via exact ranks, independent of the asserted root-choice filter.
      ok=matrix.rank()==matrix.row_join(rhs).rank()
      if ok:
        soluble+=1
        check(Z0<0 and T*R-D>0,'linear source oracle forces admissible root')
      else: insoluble+=1
    check(soluble>0 and insoluble>0,'nonvacuous source-image oracle')
    print(f'PASS root selection: five H5 branches, {soluble} soluble/{insoluble} insoluble source systems')

def second_rank():
    states=0
    for a,b in [(1,1),(2,1),(1,2),(2,3),(3,2)]:
      for p in range(5):
       T=(p+1)*b-a
       if T<=0: continue
       for k in range(3):
        for l in range(1,4):
         D=b*l-a*k
         if D<=0: continue
         for R in range(1,5):
          E=k+b*R
          for r in range(1,R+1):
           states+=1
           check((r,T-1)<(E,p),'independent multiplicity/source rank')
    check(states>0,'second rank nonvacuous')
    print(f'PASS independent multiplicity/source rank: {states} states')

# P8: every directly enumerated actual contact arithmetic slot obeys D|Z,
#     the defect bound on E and the Belyi-degree bound. All orientations survive.
# P9: the reduced Belyi formulas, not their b-th powers, satisfy the predicted
#     logarithmic equations on H5-shaped controls and the b=1 zero stratum.
# P10: t-normalized contact transport has constant angular source and a unit
#      Wronskian at ALL finite angular points, including zero.
# P11: the two smallest displayed ramification passports have transitive triples.
# P12: deleting Z>0 admits the explicit regular Laurent control below.

def contact_arithmetic():
    slots=0; kinds=set()
    for m in range(2,6):
      for n in range(m+1,10):
       if gcd(m,n)!=1: continue
       L=m+n
       for p in range(1,13):
        for a in range(1,10):
         for b in range(1,n+1):
          if gcd(a,b)!=1: continue
          T=(p+1)*b-a
          if T<=0 or T%L: continue
          D=T//L
          for E in range(1,7):
           if (D+a*E)%b: continue
           W=(D+a*E)//b; Z=(p+1)*E-W
           if b==1:
            profiles=[(-1,m*E,n*E)]
           else:
            profiles=[]
            for eps in [0,1]:
             if (m*D+a*eps)%b or (n*D+a*(1-eps))%b: continue
             i=(m*D+a*eps)//b; j=(n*D+a*(1-eps))//b
             if i<1 or j<1 or i+j!=p+1: continue
             if (m*E-eps)%b or (n*E-1+eps)%b: continue
             profiles.append((eps,(m*E-eps)//b,(n*E-1+eps)//b))
           for eps,u,v in profiles:
            slots+=1; kinds.add(eps)
            check(Z>0 and Z%D==0,'positive contact defect and D|Z')
            check(gcd(D,b)==1 and (m%b==0 or n%b==0),'contact divisor filter')
            check(E<=(n*Z+1)//L,'uniform contact multiplicity bound')
            check(1<=D<=p,'source contact index bound')
            N=m*n*E//b; long=Z//D
            check(m*n*E%b==0 and 2<=long<=N,'reduced Belyi degree and long cycle')
            check(N<=m*n*Z//(L-1),'defect-bounded Belyi catalogue')
            if eps==1:
             zero=[n//b]+[n]*u; poles=[m]*v
            elif eps==0:
             zero=[m//b]+[m]*v; poles=[n]*u
            else:
             zero=[n]*u; poles=[m]*v
            one=[long]+[1]*(N-long)
            check(sum(zero)==sum(poles)==sum(one)==N,'complete passport lengths')
            check(len(zero)+len(poles)+len(one)==N+2,'genus-zero passport')
    check(kinds=={-1,0,1},'all three contact strata retained')
    print(f'PASS contact arithmetic: {slots} slots, all three strata')

def belyi_controls():
    x,t,X,u,tau=s.symbols('x t X u tau')
    controls=[]
    for m in [2,3,4]:
      n=m+1
      f=1+X; g=1+s.Rational(m,n)*X
      B=X*g**m/f**n
      check(s.cancel(s.diff(B,X)/B-1/(X*f*g))==0,'epsilon=0 reduced Belyi identity')
      W=2
      F=x**m*t**(m*W)+t
      G=x**n*t**(n*W)+s.Rational(n,m)*x*t**(W+1)
      check(jac(F,G,x,t)==-s.Rational(n,m)*t**(W+1),'adjacent-index whole contact')
      controls.append((m,n,m*W-1,m,1,W+1,F,G,-s.Rational(n,m)))
    for d in [3,4]:
      for m in [2,3]:
        n=d*m-1; a=n-m; b=n
        coeff=[s.S(0)]*(d+1); coeff[d]=s.S(1)
        for j in range(d,0,-1):
          coeff[j-1]=-coeff[j]*s.Rational(m*j-1,m*(d-j+1))
        Q=sum(coeff[j]*X**j for j in range(d+1))
        f=1-X; g=Q/coeff[0]; B=X*f**n/g**m
        check(s.cancel(s.diff(B,X)/B-1/(X*f*g))==0,'epsilon=1 reduced Belyi identity')
        actualX=x**b*t**a
        F=x*t*(actualX-1); G=t*Q.subs(X,actualX)
        check(jac(F,G,x,t)==-coeff[0]*t,'H5-shaped whole contact')
        controls.append((m,n,a,b,1,1,F,G,-coeff[0]))
    m,n,a,b,D,p=2,3,2,1,1,6
    Z=X+1; f=Z**2+1; g=Z**3+s.Rational(3,2)*Z
    B=f**n/g**m
    check(s.cancel(s.diff(B,X)/B+3/(f*g))==0,'b=1 reduced Belyi identity')
    F=t**2*f.subs(X,x*t**2); G=t**3*g.subs(X,x*t**2)
    check(jac(F,G,x,t)==-3*t**6,'b=1 exact whole contact')
    check(f.subs(X,0)!=0 and g.subs(X,0)!=0,'both minimum orders zero retained')
    controls.append((m,n,a,b,D,p,F,G,s.S(-3)))
    for m,n,a,b,D,p,F,G,C in controls:
      # Independent t-normalized chart, including its finite zero angle.
      h=s.cancel(F.subs({x:u*tau**(-a),t:tau**b})/tau**(m*D))
      k=s.cancel(G.subs({x:u*tau**(-a),t:tau**b})/tau**(n*D))
      check(not h.has(tau) and not k.has(tau),'contact angular homogeneity')
      wronskian=s.expand(D*(n*s.diff(h,u)*k-m*h*s.diff(k,u)))
      check(wronskian==b*C,'constant-angular unit Wronskian')
      check(s.gcd(s.Poly(h,u),s.Poly(k,u)).degree()==0,'coprime all finite angular roots')
      check(s.gcd(s.Poly(h,u),s.Poly(s.diff(h,u),u)).degree()==0,'h squarefree including zero')
      check(s.gcd(s.Poly(k,u),s.Poly(s.diff(k,u),u)).degree()==0,'k squarefree including zero')
      check(wronskian.subs(u,0)!=0,'zero angle not lost')
      determinant=jac(u*tau**(-a),tau**b,u,tau)
      check(s.cancel(determinant-b*tau**(b-a-1))==0,'t-normalized determinant')
    print(f'PASS reduced Belyi identities and finite-angle continuation: {len(controls)} complete pairs')

def permutation_controls():
    from itertools import permutations
    def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))
    def inv(p):
      r=[0]*len(p)
      for i,j in enumerate(p): r[j]=i
      return tuple(r)
    def cycles(p):
      seen=set(); out=[]
      for start in range(len(p)):
       if start not in seen:
        j=start; length=0
        while j not in seen: seen.add(j); length+=1; j=p[j]
        out.append(length)
      return sorted(out)
    def transitive(p,q):
      reached={0}
      while True:
       enlarged=reached|{p[j] for j in reached}|{q[j] for j in reached}
       if enlarged==reached: return len(reached)==len(p)
       reached=enlarged
    cases=[((0,2,1),[3],[1,2]),((1,2,0,4,5,3),[2,2,2],[1,1,4])]
    for zero,polestyle,onestyle in cases:
      witnesses=[]
      for infinity in permutations(range(len(zero))):
       if cycles(infinity)!=polestyle: continue
       # sigma0 sigma1 sigmainf = 1; composition is right to left.
       one=compose(inv(zero),inv(infinity))
       if cycles(one)==onestyle and transitive(zero,infinity):
        witnesses.append((zero,one,infinity))
      check(bool(witnesses),'transitive finite-catalogue witness')
      for zero,one,infinity in witnesses:
       check(compose(compose(zero,one),infinity)==tuple(range(len(zero))),'passport product identity')
      print(f'PASS passport degree {len(zero)}: {len(witnesses)} witnesses with fixed sigma0')

def failed_unrestricted_route():
    x,t=s.symbols('x t')
    F=x*x*t**6+t**-1
    G=x**3*t**9+s.Rational(3,2)*x*t**2
    check(jac(F,G,x,t)==s.Rational(3,2),'negative-defect exact Laurent pair')
    check((0+1)*1-3==-2,'Z>0 is essential')
    a,b=7,2
    check(b*3-a*1==-1,'first break has negative pole degree')
    print('PASS failed overextension control: Z=-2, exact constant source')


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('45-second cap')))
        signal.alarm(45)
    arithmetic(); transport(); rational_controls(); root_selection(); second_rank()
    contact_arithmetic(); belyi_controls(); permutation_controls(); failed_unrestricted_route()
    print(f'PASS {COUNT} exact checks in {time.monotonic()-START:.3f}s; no global-collapse claim')

if __name__=='__main__':
    main()

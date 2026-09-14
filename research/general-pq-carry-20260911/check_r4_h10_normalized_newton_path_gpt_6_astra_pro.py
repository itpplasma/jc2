#!/usr/bin/env python3
"""R4 H10 oracle: identities and a parameter-independent H5 Newton graph.
Predictions, recorded before execution:
1. Two independently enumerated edge sets agree without an (m+n) cutoff;
   the only terminal path from (6,15) is ((6,15),(1,0)).
2. The exact angular ODE gives the stated q^3 certificate when H is depressed.
3. Direct toric differentiation gives the equality operator and its resonances.
4. Source-soluble 8/3 and 13/5 faces survive: the first primitive alone is NOT
   an emptiness criterion. Source-zero and nonconstant-source controls survive.
5. All eighteen Laurent residue identities agree with direct differentiation,
   using independently constructed recurrence and binomial powers.
No Groebner basis. This is NOT a full marked-system emptiness certificate.
"""
from __future__ import annotations
from collections import deque
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
import signal, time
import sympy as s
COUNT=0
START=time.monotonic()
z, d=s.symbols('z d')
def require(test, label):
    global COUNT
    if not test: raise AssertionError(label)
    COUNT += 1
    print('PASS',label,flush=True)
def equal(a,b,label):
    require(s.cancel(s.expand(a-b))==0,label)
@lru_cache(None)
def partitions(n,minimum=1):
    if n==0:return ((),)
    return tuple((a,)+tail for a in range(minimum,n+1)
                 for tail in partitions(n-a,a))
@lru_cache(None)
def compositions(n):
    if n==0:return ((),)
    return tuple((a,)+tail for a in range(1,n+1)
                 for tail in compositions(n-a))
def edges_partition():
    out={}
    for L in range(2,7):
      for K in range(1,16):
       for l in range(1,L):
        for k in range(K):
         w=Q(K-k,L-l);p,q=w.numerator,w.denominator;D=L*p-K*q
         if w<=1 or D<=0:continue
         r=Q(L*(p-q),D)
         if r.denominator!=1 or (r.numerator-1)%q or (L-l)%q:continue
         root_parts=partitions((L-l)//q)
         if any(r*l!=L and all(r*a!=L for a in pp) and 1+q*len(pp)<=r for pp in root_parts):
          out[(L,K,l,k)]=(p,q,D,r.numerator)
    return out
def edges_composition():
    # Enumerate primitive normals and lattice edges independently of slopes.
    out={}
    for p in range(2,16):
     for q in range(1,min(p,6)):
      if gcd(p,q)!=1:continue
      for L in range(2,7):
       for K in range(1,16):
        D=L*p-K*q
        if D<=0:continue
        num=L*(p-q)
        if num%D:continue
        r=num//D
        if r%q!=1%q:continue
        for steps in range(1,L):
         l=L-q*steps;k=K-p*steps
         if l<1 or k<0:continue
         admissible=False
         for pp in compositions(steps):
          root_mult=(l,)+pp*q
          if len(root_mult)>r:continue
          if any(r*a==L for a in root_mult):continue
          admissible=True;break
         if admissible:out[(L,K,l,k)]=(p,q,D,r)
    return out
def graph_checks():
    A=edges_partition();B=edges_composition()
    require(A==B,'independent complete edge enumeration')
    @lru_cache(None)
    def dfs(L,K,previous):
        if K<=L:return (((L,K),),)
        found=[]
        for (LL,KK,l,k),(p,q,_,_) in A.items():
            w=Q(p,q)
            if (LL,KK)==(L,K) and w<previous:
                found.extend(((L,K),)+tail for tail in dfs(l,k,w))
        return tuple(sorted(found))
    forward=dfs(6,15,Q(1000))
    queue=deque([(((6,15),),1000,1)]);terminal=[]
    while queue:
        path,P,Qq=queue.popleft();L,K=path[-1]
        if K<=L:terminal.append(path);continue
        for (LL,KK,l,k),(p,q,_,_) in B.items():
            if (LL,KK)==(L,K) and p*Qq<P*q:
                queue.append((path+((l,k),),p,q))
    require(forward==tuple(sorted(terminal)),'independent DFS/BFS paths')
    require(forward==(((6,15),(1,0)),),'unique terminal normalized path')
    first=sorted((l,k,p,q,r) for (L,K,l,k),(p,q,D,r) in A.items() if (L,K)==(6,15))
    require(len(first)==9,'nine first edges before continuation test')
    print('FIRST EDGES',first)
    print('ALL EDGE COUNT',len(A))
    # First-source arithmetic separately enumerates all 28 original labels.
    labels=[];integral=[];survive=[]
    for q in range(1,6):
      for p in range(1,16):
       if gcd(p,q)!=1 or not 15*q<6*p or p>15:continue
       if min(5//q,15//p)<1:continue
       labels.append((p,q));D=6*p-15*q;r=Q(6*(p-q),D)
       if r.denominator==1 and (int(r)-1)%q==0:
        integral.append((p,q))
        # At theta=1, a simple zero of H makes the constant source impossible.
        if Q(p-q,D)==1 and min(5//q,15//p)==1:continue
        survive.append((p,q))
    require(len(labels)==28,'original labels derived from bounds')
    require(set(integral)=={(3,1),(4,1),(8,3),(13,5),(14,5)},'integrality and character filters')
    require(set(survive)=={(3,1),(4,1),(8,3),(13,5)},'source-only four-label superset')

def certificate_checks():
    p,q=s.symbols('p q');t0,t1,t2,t3=s.symbols('t0 t1 t2 t3')
    T=z**5+t3*z**3+t2*z**2+t1*z+t0
    R=z**4+p*z**2+q*z;H=z*T
    raw=s.expand((z**3+p*z+q)*s.diff(T,z)-(5*z**2+2*p)*T)
    # Solve the coefficient equations, rather than import their solutions.
    rows=s.Poly(raw,z)
    sol=s.solve([rows.coeff_monomial(z**k) for k in range(2,6)],(t3,t2,t1,t0),dict=True)
    require(len(sol)==1,'four nonzero high-row pivots, every p,q stratum')
    expected={t3:3*p/2,t2:5*q/3,t1:3*p**2/8,t0:9*p*q/10}
    require(all(s.cancel(sol[0][a]-b)==0 for a,b in expected.items()),'definition-derived depressed coefficients')
    rem=s.Poly(raw.subs(sol[0]),z);E0=rem.coeff_monomial(1);E1=rem.coeff_monomial(z)
    equal(q**3,s.Rational(3,10)*q*E1-s.Rational(3,38)*p*E0,'q-cubed Nullstellensatz certificate')
    require(s.expand(q**3-s.Rational(3,10)*q*E1+s.Rational(3,37)*p*E0)!=0,'tampered cofactor rejected')
    equal((6*s.diff(R,z)-4*R*s.diff(H,z)/H-2*q)*T,-4*z*raw,'angular ODE gives high/low rows')
    h5,r3=s.symbols('h5 r3')
    # Laurent leading coefficient at infinity, directly differentiated.
    H0=z**6+h5*z**5+2*z**4;R0=z**4+r3*z**3+3*z**2+z
    coeff=s.Poly(s.expand(6*s.diff(R0,z)*H0-4*R0*s.diff(H0,z)),z).coeff_monomial(z**8)
    equal(coeff,4*h5-6*r3,'centroid coefficient forces r3=2h5/3')
    m,n=s.symbols('m n',integer=True,positive=True)
    equal(3*(6*m-1)-3*m,15*m-3,'exact upper-next-row valuation all m')
    equal((18*m-2)-(3*m+15*m-3),1,'marked remaining coefficient degree one all m')
    equal(-6*3*m,-18*m,'opposite-face leading coefficient all m')

def operator_checks():
    D,e=s.symbols('D e');H=z**3+2*z**2+z;f1=z**4+3*z+1;g1=z**5+z**2+2
    # Differentiate actual perturbed polynomials; the exponent e is sampled
    # while D stays symbolic. These are regression checks of a proof in text.
    for m,n in [(2,3),(3,5),(5,7)]:
      for e0 in [1,2,4]:
        F=H**m+d**e0*f1;G=H**n+d**e0*g1
        op=m*D*F*s.diff(G,z)-n*D*s.diff(F,z)*G-d*(s.diff(F,d)*s.diff(G,z)-s.diff(F,z)*s.diff(G,d))
        got=s.Poly(s.expand(op),d).coeff_monomial(d**e0)
        V=m*g1-n*H**(n-m)*f1
        want=H**(m-1)*(D*H*s.diff(V,z)+(e0-n*D)*s.diff(H,z)*V)
        equal(got,want,f'equality operator by differentiation {m},{n},e={e0}')
    # Exact chain-rule identities with independent jets, arbitrary m,n,e,D.
    M,N,D,E,F,Fd,Fz=s.symbols('M N D E F Fd Fz',nonzero=True)
    b=N/M-E/(M*D);g=F**b
    Gz=b*g*Fz/F;dGd=E*g+b*g*Fd/F # Fd denotes delta*d_delta F
    equal(M*D*F*Gz-N*D*Fz*g-(Fd*Gz-Fz*dGd),0,'all exact rational resonant modes')
    Hp,w,wp,Hv,q,h,k,a,p=s.symbols('Hp w wp Hv q h k a p')
    E0=(M+N)*D+q-p*a
    src=M*Hv**(M-1)*(D*Hv*wp+(E0-N*D)*Hp*w)
    # Strip the harmless common H^M symbol before simplifying exponents.
    equal(M*(D*Hv*wp+(E0-N*D)*Hp*w),D*M*(Hv*wp+(M-(p*a-q)/D)*Hp*w),'source primitive transformation arbitrary parameters')
    pole,theta,mu,cc=s.symbols('pole theta mu cc',positive=True)
    equal(-pole*cc-theta*mu*cc,-(pole+theta*mu)*cc,'noncancellation at a root pole')

def primitive_controls():
    beta=s.symbols('beta',nonzero=True)
    for L in (1,2):
      H=z**(6-L)*(z-beta)**L;C=3*z*(z-beta)/((3-L)*beta)
      equal(s.diff(C,z)-s.diff(H,z)*C/(3*H),1,f'slope-four primitive L={L}')
      equal(s.diff(C,z).subs(z,beta)*(1-s.Rational(L,3)),1,f'correct root derivative L={L}')
    hh=s.symbols('hh',nonzero=True)
    for H,C,theta,label in [
      (z**3*(z**3+hh),-z/4+5*z**4/(4*hh)+15*z**7/(4*hh**2)+9*z**10/(4*hh**3),s.Rational(5,3),'8/3'),
      (z*(z**5+hh),-3*z/5-12*z**6/(5*hh)-72*z**11/(25*hh**2)-27*z**16/(25*hh**3),s.Rational(8,3),'13/5')]:
        equal(s.diff(C,z)-theta*s.diff(H,z)*C/H,1,f'first-source soluble control {label}')
    H=z*(z-1)**5;R=z*(z-1)*(z**2-s.Rational(7,3)*z+s.Rational(14,9))
    equal(6*s.diff(R,z)-4*R*s.diff(H,z)/H,-s.Rational(28,9),'nondepressed surviving angular control')
    x,y=s.symbols('x y')
    def jac(F,G):return s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x)
    C=x*x*y*(y+1)**3;DD=x*y*(y+1)
    equal(jac(C,DD),C,'Abhyankar has nonconstant source')
    for n in (2,3):
      F=x+y**n;G=y+F**2
      equal(jac(F,G),1,f'triangular automorphism n={n}')
    K=x**2*y+y**3+1
    equal(jac(K**2,K**3),0,'common-power zero-source control survives')

# Exact first-order jets (value, derivative) independently differentiate moments.
zero=(Q(0),Q(0));one=(Q(1),Q(0))
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def scale(a,b):return(a[0]*b,a[1]*b)
def mul(a,b):return(a[0]*b[0],a[1]*b[0]+a[0]*b[1])
def inv(a):return(1/a[0],-a[1]/a[0]**2)
def lmul(A,B):
    out={}
    for i,a in A.items():
     for j,b in B.items():out[i+j]=add(out.get(i+j,zero),mul(a,b))
    return out
def power(U,b,cap,method):
    out=[one]+[zero]*cap
    if method=='recurrence':
      for k in range(1,cap+1):
       for i in range(1,min(k,len(U)-1)+1):
        out[k]=add(out[k],scale(mul(U[i],out[k-i]),((b+1)*i-k)/k))
    else:
      P={0:one};X={i:U[i] for i in range(1,len(U)) if U[i]!=zero};choose=Q(1)
      for k in range(1,cap+1):
        P={i:a for i,a in lmul(P,X).items() if i<=cap};choose*=Q(b-k+1,k)
        for i,a in P.items():out[i]=add(out[i],scale(a,choose))
    return out
def moment_checks():
    F={i:(Q((i*i+3)%7+1),Q(i+2)) for i in [-6,-3,0,1,5,7,11]};F[12]=(Q(1),Q(3))
    G={i:(Q((i*i+2)%11+1),Q(2*i-1)) for i in [-9,-5,0,1,4,9,17,18]}
    Ft={i-1:scale(c,i) for i,c in F.items() if i};A=lmul(G,Ft)
    J={}
    for i,fi in F.items():
     for k,gk in G.items():
      J[i+k-1]=J.get(i+k-1,Q(0))+k*fi[1]*gk[0]-i*fi[0]*gk[1]
    U=[one]+[mul(F.get(12-i,zero),inv(F[12])) for i in range(1,19)]
    for j in range(-6,12):
      b=-Q(j,12);cap=max(max(A)-j+1,max(J)-j+1,0)
      X=power(U,b,cap,'recurrence');Y=power(U,b,cap,'binomial')
      require(X==Y,f'independent binomial/recurrence j={j}')
      root=(Q(1),3*b);moment=zero
      for i,c in A.items():
       k=i-j+1
       if 0<=k<=cap:moment=add(moment,mul(c,mul(root,X[k])))
      rhs=Q(0)
      for i,c in J.items():
       k=i-j+1
       if 0<=k<=cap:rhs-=c*X[k][0]
      require(moment[1]==rhs,f'complete Laurent residue derivative j={j}')

def main():
    if hasattr(signal,'SIGALRM'):
      signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55-second cap')))
      signal.alarm(55)
    graph_checks();certificate_checks();operator_checks();primitive_controls();moment_checks()
    if hasattr(signal,'SIGALRM'):signal.alarm(0)
    print(f'PASS ALL {COUNT} checks in {time.monotonic()-START:.3f}s; SymPy {s.__version__}')
    print('SCOPE: uniform H5 necessary Newton/order theorem, identities, controls; NOT residual emptiness.')
if __name__=='__main__':main()

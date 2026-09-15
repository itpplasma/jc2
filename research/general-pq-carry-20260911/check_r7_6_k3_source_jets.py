"""Predictions before computation:
K=3 b=8 canonical z^3 central coefficient = 215925/3151253*x3 !=0.
K=3 b=4: after the unique second-order pole repair and third-order
constant-row repair, z^3 u^3 coefficient = -35/27*x3.
All corrected source rows through order 3 must hold. Finite-field regressions
only; no inference from finite profiles to arbitrary characteristic zero.
"""
from math import comb
from collections import defaultdict
from fractions import Fraction
P=101

def inv(a): return pow(int(a)%P,-1,P)
def rat(a,b=1): return int(a)%P*inv(b)%P

def add(*args):
 d=defaultdict(int)
 for A in args:
  for k,v in A.items():d[k]=(d[k]+v)%P
 return {k:v for k,v in d.items() if v}
def sc(A,c):return {k:v*c%P for k,v in A.items() if v*c%P}
def shift(A,i,j):return {(k[0]+i,k[1]+j):v for k,v in A.items()}
def mul(A,B):
 d=defaultdict(int)
 for (i,j),a in A.items():
  for (k,l),b in B.items():d[i+k,j+l]=(d[i+k,j+l]+a*b)%P
 return {k:v for k,v in d.items() if v}
def der(A,v):return {(i-(v==0),j-(v==1)):a*(i if v==0 else j)%P for (i,j),a in A.items() if a*(i if v==0 else j)%P}
def jac(A,B):return add(mul(der(A,0),der(B,1)),sc(mul(der(A,1),der(B,0)),-1))

def beta(nu,x,N=11):
 B=[1]
 for k in range(1,N+1):
  B.append(sum(((nu+1)*i-k)*x[i-1]*B[k-i] for i in range(1,min(3,k)+1))*inv(k)%P)
 return B

def profile(b,Q):
 m,n=(3*Q+1,8*Q+2) if b==4 else (3*Q+2,8*Q+5)
 nu=rat(n,m)
 for x2 in range(P):
  for x3 in range(1,P):
   B=beta(nu,[1,x2,x3])
   if B[9]==B[10]==0 and B[8]*B[11]%P:
    return m,n,[1,1,x2,x3],B[:9]
 raise ValueError('no profile')

def powcoeff(T,a,k):
 out=[0]*(k+1);power=[1]+[0]*k;choose=1
 for j in range(k+1):
  for h in range(k+1):out[h]=(out[h]+choose*power[h])%P
  power=[sum(power[h-i]*T[i] for i in range(1,min(h,len(T)-1)+1))%P for h in range(k+1)]
  choose=choose*(a-j)*inv(j+1)%P
 return out

def canon(b,Q,m,coeff):
 slope=1 if b==4 else 5
 R=b*Q+slope;C=b*(b-1)-1;s=b-2
 T=[rat(C*comb(s,k),C-(b+1)*k) for k in range(s+1)]
 out=[{} for _ in range(4)]
 for h,x in enumerate(coeff):
  terms=powcoeff(T,rat(h,11),3)
  for k,c in enumerate(terms):
   if x*c%P:out[k][m-k-h*Q,b*m+k-R*h]=x*c%P
 return out

def source_checks(F,G,b,chi):
 for k in range(4):
  J=add(*(jac(F[i],G[k-i]) for i in range(k+1)))
  expected={(b-2-k,k):chi*comb(b-2,k)%P} if k<=b-2 else {}
  expected={p:v for p,v in expected.items() if v}
  if J!=expected:
   print('SOURCE FAIL',b,k,add(J,sc(expected,-1)))
   return False
 return True

for b,Q in [(4,2),(8,1)]:
 for P in (103,):
  try:
   m,n,A,B=profile(b,Q)
   break
  except ValueError:
   continue
 else: raise ValueError('No profile in selected prime list')
 print('prime',P); print('profile',b,Q,m,n,A,B)
 F,G=canon(b,Q,m,A),canon(b,Q,n,B)
 J=jac(F[0],G[0]);chi=J[(b-2,0)]
 assert len(J)==1
 assert source_checks(F,G,b,chi); print('PASS: canonical source rows through order 3')
 if b==8:
  observed=F[3].get((-1,4),0)
  predicted=rat(215925,3151253)*A[3]%P
  print('b8 central',observed,predicted)
  assert observed==predicted!=0
 else:
  nu=rat(n,m);theta=(3-nu)%P;g=chi*inv(m)%P
  H2={(Q+1,4*Q+4):g,(1,3):g*theta*A[1]%P}
  H3={(0,4):g}
  V2=lambda f:sc(shift(jac(f,H2),-2,0),inv(chi))
  V3=lambda f:sc(shift(jac(f,H3),-2,0),inv(chi))
  l2=-rat(5,3)*inv(theta*(8-3*nu)*A[1])%P
  l3=l2*theta*A[1]*inv(3)%P
  FF=[F[0],F[1],add(F[2],sc(V2(F[0]),l2)),add(F[3],sc(add(V2(F[1]),sc(shift(V2(F[0]),-1,1),-2)),l2),sc(V3(F[0]),l3))]
  GG=[G[0],G[1],add(G[2],sc(V2(G[0]),l2)),add(G[3],sc(add(V2(G[1]),sc(shift(V2(G[0]),-1,1),-2)),l2),sc(V3(G[0]),l3))]
  assert all(i>=0 and j>=0 for i,j in FF[2]); assert all(i>=0 and j>=0 for i,j in GG[2]); print('PASS: genuine polynomial second-order shape repair')
  assert source_checks(FF,GG,b,chi); print('PASS: corrected source rows through order 3')
  observed=FF[3].get((-2,4),0);predicted=-rat(35,27)*A[3]%P
  print('b4 central',observed,predicted, 'F3constant', FF[3].get((m-3,4*m+3),0))
  assert observed==predicted!=0

  assert GG[3].get((-1,3),0)==-rat(70,27)*B[8]%P != 0
  assert FF[3].get((m-3,4*m+3),0)==0
  assert GG[3].get((n-3,4*n+3),0)==0

import sympy as S
zz=S.symbols('zz')
t8=[S.Rational(55*comb(6,k),55-9*k) for k in range(4)]
aa=S.Rational(3,11)
c3=aa*t8[3]+aa*(aa-1)*t8[1]*t8[2]+aa*(aa-1)*(aa-2)*t8[1]**3/6
assert c3==S.Rational(215925,3151253)
assert -S.Rational(140,27)+5-S.Rational(10,9)==-S.Rational(35,27)
assert -S.Rational(160,27)+S.Rational(50,9)-S.Rational(20,9)==-S.Rational(70,27)
print('PASS: exact rational nonzero source-jet obstructions')

for b,Q in [(4,2),(8,1)]:
 m,n,A,B=profile(b,Q)
 direct=powcoeff(A,rat(n,m),11)
 assert direct[:9]==B and direct[9]==direct[10]==0 and direct[11]!=0
 a,c=(1,2) if b==4 else (2,5)
 actual=jac({(a,2):1},{(c-1,0):1})
 assert actual=={(b-3,1):-2*(c-1)%P}
 slope=1 if b==4 else 5;R=b*Q+slope
 assert slope*m-R*a+2*Q==Q
 assert slope*n-R*(c-1)==R
print('PASS: binomial profile oracle and admissible mixed-weight source control')

for x in (rat(1,5),rat(2,5)):
 Q=2;b=3;m=5;n=7;R=7
 A=[1,1,x];B=powcoeff(A,rat(n,m),5)
 assert B[4]==0 and B[5]!=0
 f={(m-h*Q,b*m-h*R):v for h,v in enumerate(A) if v}
 g={(n-h*Q,b*n-h*R):v for h,v in enumerate(B[:4]) if v}
 J=jac(f,g);assert len(J)==1 and (1,0) in J
 chi=J[1,0]
 assert add(J,{(1,0):-chi%P,(0,1):-chi%P})=={(0,1):-chi%P}
print('PASS: both b=3 roots, face is not a full-source completion')

r,v=S.symbols('r v')
J=lambda f,g:S.expand(S.diff(f,r)*S.diff(g,v)-S.diff(f,v)*S.diff(g,r))
C=r**2*v*(v+1)**3;D=r*v*(v+1)
assert J(C,D)==S.expand(C)
H=r+v**2;assert J(H**2,H**3)==0
f=r+v**3;g=v+f**2;assert J(f,g)==1
print('PASS: Abhyankar, zero-Jacobian composition, and automorphism controls')
print('PASS: all tests; no full-completion or characteristic-zero finite-profile claim')

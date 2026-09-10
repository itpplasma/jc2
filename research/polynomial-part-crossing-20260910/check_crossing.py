#!/usr/bin/env python3
"""Exact first-crossing tail oracle, written independently for this packet."""
from fractions import Fraction as Q
import random,json,hashlib
from pathlib import Path
checks={}
def ck(g,c):
 if not c: raise AssertionError(g)
 checks[g]=checks.get(g,0)+1

def trim(a):
 a=list(map(Q,a))
 while len(a)>1 and not a[-1]:a.pop()
 return a

def add(a,b):
 z=[Q(0)]*max(len(a),len(b))
 for i,x in enumerate(a):z[i]+=x
 for i,x in enumerate(b):z[i]+=x
 return trim(z)
def sc(a,c):return trim([x*c for x in a])
def mul(a,b,N=None):
 n=len(a)+len(b)-1
 if N is not None:n=min(n,N+1)
 z=[Q(0)]*n
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b[:max(0,n-i)]):
    if y:z[i+j]+=x*y
 return trim(z)
def pw(a,n,N=None):
 z=[Q(1)]
 while n:
  if n&1:z=mul(z,a,N)
  a=mul(a,a,N);n//=2
 return z

def div(a,b):
 a=trim(a);b=trim(b);z=[Q(0)]*max(1,len(a)-len(b)+1)
 if b==[0]:raise ZeroDivisionError
 while a!=[0] and len(a)>=len(b):
  k=len(a)-len(b);c=a[-1]/b[-1];z[k]+=c
  for j,x in enumerate(b):a[k+j]-=c*x
  a=trim(a)
 return trim(z),a

def val(a,k):return a[k] if 0<=k<len(a) else Q(0)
def binom(x,n):
 z=Q(1)
 for j in range(n):z=z*(x-j)/(j+1)
 return z

def series(b,x,N,method='recurrence'):
 if N<0:return []
 if b[0]!=1:raise ValueError('constant term')
 h=[Q(1)]+[Q(0)]*N
 if method=='recurrence':
  nz=[(j,c) for j,c in enumerate(b) if j and c]
  for k in range(1,N+1):
   h[k]=sum((((x+1)*j-k)*c*h[k-j] for j,c in nz if j<=k),Q(0))/k
 else:
  u=b.copy();u[0]=Q(0);v=next((j for j,c in enumerate(u) if c),N+1);p=[Q(1)]
  for n in range(1,N//v+1):
   p=mul(p,u,N);c=binom(x,n)
   for j,r in enumerate(p):h[j]+=c*r
 return h

def tails(D,R,a,N,method='recurrence'):
 beta=len(D)-1;A=add(pw(D,6),R);rev=list(reversed(A));z=[Q(0)]*N
 for r,c in a.items():
  if not c or r in (0,6):continue
  h=series(rev,Q(r,6),N+r*beta,method)
  for l in range(1,N+1):z[l-1]+=c*val(h,l+r*beta)
 return z

def rat_tail(n,D,k,N):
 h=series(list(reversed(D)),Q(-k),N+len(n)-1-k*(len(D)-1))
 return [sum((c*val(h,l+i-k*(len(D)-1)) for i,c in enumerate(n)),Q(0)) for l in range(1,N+1)]

def blocks(L,E,a,last=8):
 F={k:[Q(0)] for k in range(1,last+1)}
 for r,c in a.items():
  if not c:continue
  for n in range((last+9)//5+1):
   for i in range(n+1):
    j=n-i;k=5*i+6*j-r
    if k in F:
     z=c*binom(Q(r,6),n)*binom(Q(n),i)
     if z:F[k]=add(F[k],sc(mul(pw(L,i),pw(E,j)),z))
 return F

def packet(D,R,a):
 L,E=div(R,D);F=blocks(L,E,a);C=div(F[1],D)[0]
 P=sc(mul(C,pw(D,8)),Q(-1))
 for k in F:P=add(P,mul(F[k],pw(D,8-k)))
 return L,E,F,C,P

def main():
 rng=random.Random(6102026)
 cases=[]
 for beta in (3,5,9,11):
  s=(beta+1)//2
  for ucase in range(2):
   D=[Q(rng.randint(-2,2)) for _ in range(beta)]+[Q(1)]
   L=[Q(rng.randint(-2,2)) for _ in range(s)]+[Q(2)]
   E=[Q(rng.randint(-2,2)) for _ in range(beta-1)]+[Q(3)]
   R=add(mul(L,D),E)
   a={r:Q(rng.randint(-2,2)) for r in range(-5,10)};a[9]=Q(1);a[5]=Q(ucase)
   _,_,F,C,P=packet(D,R,a)
   N=6*beta+2
   T=tails(D,R,a,N)
   ck('eight_block_full_tail',T==rat_tail(P,D,8,N))
   ck('linear_polynomial_part',len(C)==2 and C==sc(div(pw(L,2),D)[0],Q(3,8)))
   ck('sixth_syzygy',F[6]==sc(mul(L,F[1]),-Q(1,6)))
   ck('proper_numerator',len(P)-1<8*beta)
   if beta<=5:ck('independent_binomial',T==tails(D,R,a,N,'binomial'))
   cases.append({'beta':beta,'remainder_degree':len(R)-1,'a5':ucase})
 # Higher-degree polynomial part C in the proved general interval.
 for beta,ss in ((7,4),(17,10)):
  for uv in (0,2):
   D=[Q(1),Q(0),Q(1)]+[Q(0)]*(beta-3)+[Q(1)]
   L=[Q(2),Q(1)]+[Q(0)]*(ss-2)+[Q(1)]
   E=[Q(3),Q(0),Q(0),Q(1)]+[Q(0)]*(beta-5)+[Q(1)]
   R=add(mul(L,D),E);aa={r:Q((r*r+2*r)%5-2) for r in range(-5,10)};aa[9]=Q(1);aa[5]=Q(uv)
   _,_,F,C,P=packet(D,R,aa);N=6*beta+2
   ck('general_interval_series',tails(D,R,aa,N)==rat_tail(P,D,8,N))
   ck('general_interval_series',len(C)-1==2*ss-beta)
 # Exact monomial controls: a5=0 is allowed by many early tails.
 for beta in (5,9,11):
  s=(beta+1)//2;delta=3*s-1;D=[Q(0)]*beta+[Q(1)];R=[Q(0)]*delta+[Q(1)]
  a={9:Q(1)};L,E,F,C,P=packet(D,R,a);first=9*beta-3*delta
  T=tails(D,R,a,6*beta-1)
  ck('zero_a5_partial_control',T[:first-1]==[0]*(first-1) and T[first-1]==-Q(1,16))
  ck('zero_a5_partial_control',C==[Q(0),Q(3,8)] and E==[0])
  ck('zero_a5_partial_control',len(P)-1>2*beta+1)
 # Sharpness of the eight-block cutoff: block 9 begins at 6beta+3.
 beta=5;s=3;D=[Q(0)]*beta+[Q(1)];L=[Q(0)]*s+[Q(1)];E=[Q(0)]*(beta-1)+[Q(1)]
 R=add(mul(L,D),E);a={9:Q(1)};_,_,F,C,P=packet(D,R,a);N=6*beta+3
 T=tails(D,R,a,N);U=rat_tail(P,D,8,N)
 ck('cutoff_sharpness',T[:-1]==U[:-1] and T[-1]-U[-1]==-Q(1,16))
 # Retain the known genuine scalar point outside the strict three-power theorem.
 D=[Q(1),Q(0),Q(1)];R=[Q(0),Q(0),Q(0),Q(1)]
 a={9:Q(1),**{r:-Q(3,8*r) for r in range(1,6)},-1:Q(9,8),-2:-Q(9,8),-3:Q(3,8),-4:-Q(1,192),-5:Q(1,192)}
 T=tails(D,R,a,11)
 ck('known_scalar_survivor',T==[Q(0)]*10+[Q(1,16)])
 ck('known_scalar_survivor',T==tails(D,R,a,11,'binomial'))
 # Three-power branch: a square numerator cancels completely, the cubic does not.
 # D=t*(t+1)^2, R=t^2*(t+1)^3 -> R^2=t*D^3.
 D=[Q(0),Q(1),Q(2),Q(1)];R=[Q(0),Q(0),Q(1),Q(3),Q(3),Q(1)]
 T=tails(D,R,{9:Q(1)},17)
 ck('three_power_divisibility',div(pw(R,2),pw(D,3))==([Q(0),Q(1)],[Q(0)]))
 ck('three_power_cubic_obstruction',T[:11]==[0]*11 and T[11]==-Q(1,16))
 # Nonzero three-power parameters and arbitrary inner polynomial controls.
 for m in (1,2,4,5):
  inner=[Q(rng.randint(-2,2)) for _ in range(m)]+[Q(1)]
  D=mul([Q(0),Q(1)],pw(inner,2))
  shift=Q(2);Rp=mul([Q(0),Q(0),Q(1)],pw(inner,3));R=add(Rp,[-shift])
  lam=Q(3,2)*shift;mu=Q(3,8)*shift*shift
  U=add(add(sc(pw(R,2),Q(3,8)),sc(R,lam/2)),[mu])
  ck('three_power_all_parameter_controls',div(U,pw(D,3))==([Q(0),Q(3,8)],[Q(0)]))
  beta=len(D)-1;delta=len(R)-1;first=9*beta-3*delta
  T=tails(D,R,{9:Q(1),3:lam,-3:mu},6*beta-1)
  ck('three_power_all_parameter_controls',T[:first-1]==[0]*(first-1) and T[first-1]==-Q(1,16))
 # Complete first-beta-tail charts, including zero-a5 with a free kernel.
 for beta in (5,9,11):
  ss=(beta+1)//2
  for nonzero_u in (False,True):
   L=[Q(rng.randint(-2,2)) for _ in range(ss)]+[Q(2)]
   a={r:Q(rng.randint(-2,2)) for r in range(-5,10)};a[9]=Q(1);a[5]=Q(3 if nonzero_u else 0)
   AL=add(sc(L,Q(3,4)),[Q(2,3)*a[4]])
   BL=add(add(sc(pw(L,2),Q(2,9)*a[8]),sc(L,a[3]/2)),[a[-2]])
   Ubase=add(add(sc(pw(L,2),Q(3,8)),sc(L,Q(2,3)*a[4])),[a[-1]])
   if nonzero_u:
    D=[Q(rng.randint(-2,2)) for _ in range(beta)]+[Q(1)]
    C=div(Ubase,D)[0];kk=Q(6,5)/a[5]
    E0=sc(add(mul(C,D),sc(Ubase,-1)),kk)
    H0=div(add(mul(AL,E0),BL),D)[0]
    NH0=div(mul(AL,H0),D)[0]
    H=add(H0,sc(NH0,-kk));E=add(E0,sc(H,-kk))
    ck('initial_chart_classification',div(mul(AL,NH0),D)[0]==[0])
   else:
    C=[Q(0),Q(3,8)*L[-1]**2]
    H=[Q(rng.randint(-2,2)) for _ in range(ss)];H[0]=-Ubase[0]
    D,rem=div(add(Ubase,H),C)
    ck('initial_chart_classification',rem==[0] and len(D)==beta+1 and D[-1]==1)
    target=add(H,sc(div(BL,D)[0],-1))
    Epart=div(mul(D,target),AL)[0]
    free=[Q(rng.randint(-2,2)) for _ in range(beta-ss)]
    E=add(Epart,free)
   R=add(mul(L,D),E);F=blocks(L,E,a)
   ck('initial_chart_classification',len(E)<=beta)
   ck('initial_chart_classification',add(F[1],H)==mul(C,D))
   ck('initial_chart_classification',div(F[2],D)[0]==trim(H))
   T=tails(D,R,a,beta)
   ck('initial_chart_classification',T==[0]*beta)
   corr=add(div(F[6],D)[0],div(F[7],pw(D,2))[0])
   chi=-L[-1]**2*val(E,beta-1)/16
   ck('fifth_equation_correction',corr==add(sc(mul(C,L),-Q(1,6)),[chi]))
 # Integer cutoff proof audit; paper proof handles unbounded orders.
 for s in range(2,15):
  beta=2*s-1
  for r in range(-5,10):
   for n in range(13):
    for i in range(n+1):
     j=n-i;k=5*i+6*j-r
     if k>=9 and binom(Q(r,6),n):
      order=k*beta-i*s-j*(beta-1)
      ck('tail_bound_integer_controls',order>=6*beta+3)
 out={'status':'PASS','checks':sum(checks.values()),'groups':checks,'cases':cases,
      'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      'scope':'finite exact controls, not full first-crossing classification or independent review'}
 print(json.dumps(out,sort_keys=True,indent=2))
if __name__=='__main__':main()

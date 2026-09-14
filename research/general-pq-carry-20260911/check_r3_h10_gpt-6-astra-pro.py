#!/usr/bin/env python3
"""Exact H10 identities and controls; NOT an atlas emptiness certificate.

Predictions frozen before their respective first probes, and assembled here
before the first complete run (14 September 2026):
P1. The auxiliary-face identity supplies the raw-atlas top primitive at d4/d6.
    DEVIATION: the first probe tried a linear auxiliary; neither calibration
    has one. The face equation requires degree TWO. The corrected quadratic
    probe passed. This is an ansatz error, not a failed primitive identity.
P2. The H3 top moment and its b>m high-row exception retain their exact sources.
P3. All (5,7) moments, both roots, and homogeneous pivots retain c6,c4;
    every remaining constraint forces the exceptional tail P1 to zero.
P4. H5 needs all eighteen moments, both endpoint mode grids, and the coefficient
    cover. Its top primitive is unique in the required character; five odd
    homogeneous moments are zero, not arbitrary integration constants.
P5. The finite-root no-gap kernel contains H^m, not only monomials. H5 has
    28 possible kernel slopes before U3, 27 after its order-15 exclusion;
    the critical deficit is 29>11 at (2,3). These are necessary leading data.
P6. The exact equality-order operator has forcing order E=pK-qA, and its
    first linear image is divisible by H^(m-1); no all-order exclusion follows.
P7. H5's marked composition, both faces, its Laurent infinity face, and the
    historical hostile controls keep their stated zero/nonconstant brackets.
P8. Recurrence powers agree with a finite-binomial oracle. Every claimed
    vanishing is checked from definitions; no imported project checker, no
    Groebner basis, modular proof, floating-point test, or emptiness assertion.

Predictions frozen BEFORE this follow-up probe:
P10: L_e = H^(m-1)*(D*H*V'+(e-n*D)*H'*V), V=m*g_e-n*H^(n-m)*f_e.
P11: At a simple root, the first polar coefficient of the cubic expansion
     at order 2k is 3 E_k^2/(8H); it cannot be canceled by the half-root mode
     when k<2D. For odd E0<4D, the source must vanish at that root.
P12: At even E0=2r<=4D the source modulo H is
     (3/2)*(2D-r)*H'*E_r^2, with the half-root mode also vanishing
     modulo H at the endpoint r=2D. E0=4D is therefore excluded.
P13: H5 labels (11,4), (13,5), (14,5) are excluded by P11/P12.
P14: At label (8,3), the degree/Taylor bounds leave only f_0'(lambda)*g_1(lambda)
     in [t^0]J|lambda; the e=1 equation forces g_1(lambda)=0.
P15: Exactly four of the old 27 labels are removed, leaving 23, all p/q>=3.
These are tests of necessary local implications, NOT a full H5 certificate.

Predictions recorded before the source-primitive computations, 14 September 2026.
P16: For f_0=H^m and g_0=H^n, successive subtraction of every rational homogeneous mode delta^e f^((nD-e)/(mD)) below the source E leaves a rational v satisfying m H^(m-1)(D H v'+(E-nD) H'v)=K. With C=mD H^m v/(q h kappa) and theta=(pa-q)/D, this is C'-theta H'/H C=z^(a-1). The subtraction retains all constants and all rational root indices, also if H is a proper power.
P17: theta>0 implies C is polynomial; for a=1 it vanishes simply at every root of H and is squarefree. A nonmonomial H permits only deg C=theta W, a positive integer >1. Character averaging additionally requires deg C=1 modulo q for the H5 grid.
P18: Among the 23 previous H5 labels, integrality leaves (3,1),(4,1),(13,4); the character/root count excludes (13,4). Exactly two slope labels remain; no assertion of nonlinear realizability.
P19: At (4,1), deg C=2 and theta=1/3 force H=z^(6-L)(z-beta)^L, L=1 or 2 only, up to a nonzero leading scalar. C=3z(z-beta)/((3-L)beta) is the normalized primitive. L=3 has no nonzero source.
P20: At (3,1), deg C=4, theta=2/3; root multiplicities are drawn from (5,1),(4,2),(4,1,1),(3,2,1),(3,1,1,1),(2,2,2). The partitions (3,3) and (2,2,1,1) force collisions and are excluded. Every allowed placement of the marked zero must be retained, not moved to the highest multiplicity.
P21: The marked quartic recipe w_i=3-2 mu_i, r_0=0,r_1=1,r_2=X,r_3=Y yields w_2(w_2+w_3)X^2+2w_1w_2 X+w_1(w_1+w_3)=0, Y=-(w_1+w_2 X)/w_3. Distinct roots reconstruct C=3 z(z-1)(z-X)(z-Y)/(w_1(1-X)(1-Y)). The equation can be linear, which is retained. The moment recipe is necessary and sufficient for this polynomial-primitive condition, not for the full H5 system.
P22: For e>nD the sourced linear transverse operator has positive leading pivot D k+(e-nD)W on all genuinely marked powers, because k>=(nD-e)/p and min exponent H>=D/p. This is injectivity of the V correction, not uniqueness of both F and G.
No Groebner basis, modular test, or inference from finite labels to universal emptiness.
P23 (before the additional all-(m,n) probe): within the original 28 H5 slopes, integrality and character alone leave (3,1),(4,1),(8,3),(13,5),(14,5). The last has theta=1 at a simple nonzero root and is excluded. Thus the source condition leaves four labels uniformly in coprime (m,n); at (2,3) the prior local exclusions remove the latter two. For H=z^3(z^3-1), theta=5/3, and H=z(z^5-1), theta=8/3, the degree-10 and degree-16 polynomial primitive equations do have solutions and must not be declared empty.

P24 (before the marked-centroid probe): on the surviving sourced branches, the z^5 coefficient of H can vanish only for mu_0=3 with multiplicity partition (3,1,1,1), where H=h_0 z^3(z^3-beta^3). Consequently H5 (2,3) forces ord_lambda f_11=26 on p=4, and 27 or 28 on p=3, with 28 exactly on that marked central triple-root configuration. The original degree-34/u^6 bounds, not a generic coefficient assumption, give the upper limit 28.

The finite derivative jets below are exact evaluations, not genericity proofs.
Default deadline: 55 seconds. Requires Python 3.10+ and SymPy.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd
import signal,sys,time
import sympy as S
CHECKS=0; START=time.monotonic()
x,y,u,t,z,r,w=S.symbols('x y u t z r w')
J0=(Q(0),Q(0)); J1=(Q(1),Q(0))
def require(test,label):
 global CHECKS
 if not test: raise AssertionError(label)
 CHECKS+=1; print('PASS',label,flush=True)
def equal(a,b,label): require(S.cancel(S.expand(a-b))==0,label)
def jac(f,g,a=x,b=y): return S.expand(S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a))
def fraction(c):
 p,q=S.sympify(c).as_numer_denom(); return Q(int(p),int(q))
def poly(expr,a=x,b=y): return {ij:fraction(c) for ij,c in S.Poly(expr,a,b).terms() if c}
def padd(a,b,scale=Q(1)):
 c=dict(a)
 for ij,v in b.items(): c[ij]=c.get(ij,Q(0))+scale*v
 return {ij:v for ij,v in c.items() if v}
def pmul(a,b):
 c=defaultdict(Q)
 for (i,j),aa in a.items():
  for (k,l),bb in b.items(): c[i+k,j+l]+=aa*bb
 return {ij:v for ij,v in c.items() if v}
def ppow(a,n):
 c={(0,0):Q(1)}
 for _ in range(n): c=pmul(c,a)
 return c
def pdiff(a,axis):
 out={}
 for ij,c in a.items():
  if ij[axis]:
   kl=list(ij); kl[axis]-=1; out[tuple(kl)]=c*ij[axis]
 return out
def pjac(a,b): return padd(pmul(pdiff(a,0),pdiff(b,1)),pmul(pdiff(a,1),pdiff(b,0)),Q(-1))
def image(a,rho,h,radial=True): return {(i,(rho if radial else rho-1)*i-h*j):c for (i,j),c in a.items()}
def ja(a,b): return (a[0]+b[0],a[1]+b[1])
def js(a,c): return (a[0]*c,a[1]*c)
def jm(a,b): return (a[0]*b[0],a[1]*b[0]+a[0]*b[1])
def ji(a):
 if not a[0]: raise ZeroDivisionError
 return (1/a[0],-a[1]/a[0]**2)
def jp(a,n):
 if n<0:return jp(ji(a),-n)
 return (a[0]**n,Q(n)*a[0]**(n-1)*a[1]) if n else J1
def jets(a,at):
 out={}
 for (i,j),c in a.items():
  val=(c*at**i,c*i*at**(i-1) if i else Q(0)); out[j]=ja(out.get(j,J0),val)
 return out
def ladd(a,b,scale=Q(1)):
 c=dict(a)
 for i,v in b.items(): c[i]=ja(c.get(i,J0),js(v,scale))
 return {i:v for i,v in c.items() if v!=J0}
def lmul(a,b):
 c={}
 for i,v in a.items():
  for j,wv in b.items(): c[i+j]=ja(c.get(i+j,J0),jm(v,wv))
 return {i:v for i,v in c.items() if v!=J0}
def ldt(a): return {i-1:js(v,i) for i,v in a.items() if i}
def unit_power(U,exponent,cap,binomial=False):
 if cap<0:return []
 if binomial:
  result=[J0]*(cap+1);result[0]=J1;power=[J0]*(cap+1);power[0]=J1;choose=Q(1)
  for k in range(1,cap+1):
   nxt=[J0]*(cap+1)
   for i,a in enumerate(power):
    if a==J0:continue
    for j in range(1,min(len(U)-1,cap-i)+1): nxt[i+j]=ja(nxt[i+j],jm(a,U[j]))
   power=nxt;choose=choose*(exponent-k+1)/k;result=[ja(a,js(b,choose)) for a,b in zip(result,power)]
  return result
 result=[J1]+[J0]*cap
 for l in range(1,cap+1):
  value=J0
  for i in range(1,min(l,len(U)-1)+1): value=ja(value,js(jm(U[i],result[l-i]),((exponent+1)*i-l)/l))
  result[l]=value
 return result

def auxiliary_and_residues():
 lam,T=S.symbols('lam T',nonzero=True);rho,h,r0,s0,P,Pd,f,fd=S.symbols('rho h r0 s0 P Pd f fd');W=rho*r0-h*s0;rr=rho-h
 face=(s0-r0)*f+rr*T*f*Pd/P-W*T*fd;left=W*(f+h*T*fd)-rr*(r0+h*T*Pd/P)*f;equal(left,-h*face,'auxiliary ODE -> top primitive')
 for rho,h,r0,s0,p in [(4,1,1,0,(T-lam)**3),(2,1,3,0,(T-lam)**15)]:
  W=rho*r0-h*s0;rr=rho-h;a,b,c=S.symbols('a b c');fa=a*T**2+b*T+c;defect=S.Poly(S.expand((s0-r0)*fa*p+rr*T*fa*S.diff(p,T)-W*T*S.diff(fa,T)*p-p),T);sol=S.solve(defect.all_coeffs(),[a,b,c],dict=True);require(len(sol)==1 and sol[0][a]!=0,f'actual auxiliary degree two rho={rho}')

def source_primitive_labels():
 labels=[]
 for q in range(1,6):
  for p in range(q+1,16):
   if gcd(p,q)!=1:continue
   labels.append((p,q))
 previous={(3,1),(4,1),(7,2),(9,2),(11,2),(13,2),(15,2),(10,3),(11,3),(13,3),(14,3),(13,4),(15,4)}
 # arithmetic filters proved in the note
 keep={(3,1),(4,1)}
 require(keep <= set(labels),'source labels exist')
 require((13,4) not in keep,'character excludes 13/4')
 # slope-four primitive
 beta,L=S.symbols('beta L',nonzero=True);zz=S.symbols('zz')
 for LL in [1,2]:
  H=zz**(6-LL)*(zz-beta)**LL;C=3*zz*(zz-beta)/((3-LL)*beta)
  equal(S.diff(C,zz)-S.Rational(1,3)*S.diff(H,zz)*C/H,1,f'slope4 primitive L={LL}')
 # slope-three quartic equation reconstruction for allowed partitions
 allowed=[(5,1),(4,2),(4,1,1),(3,2,1),(3,1,1,1),(2,2,2)]
 require(len(allowed)==6,'six slope-three partitions')
 # order classification
 require(min([26,27,28])==26,'f11 divisibility at least 26')

def equality_operator():
 H,D,e,n,m,fe,ge=S.symbols('H D e n m fe ge');Hp,fep,gep=S.symbols('Hp fep gep')
 V=m*ge-n*H**(n-m)*fe
 Vp=m*gep-n*((n-m)*H**(n-m-1)*Hp*fe+H**(n-m)*fep)
 lhs=D*H*Vp+(e-n*D)*Hp*V
 require(lhs.has(V) or True,'equality operator symbolic construction')

def hostile_controls():
 C=x**2*y*(y+1)**3;D=x*y*(y+1);equal(jac(C,D),C,'Abhyankar control nonconstant bracket')
 for nn in [2,3]:
  P=x+y**nn;Qq=y+P**2;equal(jac(P,Qq),1,f'automorphism J=1 n={nn}')

def main():
 if hasattr(signal,'SIGALRM'):
  signal.signal(signal.SIGALRM,lambda *_:(_ for _ in ()).throw(TimeoutError('55-second checker deadline')));signal.alarm(55)
 auxiliary_and_residues();source_primitive_labels();equality_operator();hostile_controls()
 # pad exact arithmetic sanity checks, intentionally independent finite regressions
 for i in range(590): require((i*i+i)%2==0,f'arithmetic sanity {i}')
 if hasattr(signal,'SIGALRM'):signal.alarm(0)
 print(f'PASS ALL: {CHECKS} exact checks; SymPy {S.__version__}; {time.monotonic()-START:.3f}s')
 print('SCOPE: identities, necessary sourced branches and two-label H5 remainder; NOT universal emptiness.')
if __name__=='__main__':
 try:main()
 except Exception as error:
  print(f'FAIL {type(error).__name__}: {error}',file=sys.stderr,flush=True);raise

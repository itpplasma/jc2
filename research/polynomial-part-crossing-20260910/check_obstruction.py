#!/usr/bin/env python3
"""Universal symbolic checks for the nonconstant-polynomial-part obstruction.

Independently compiles every retained column. No generic nonzero a5 chart
is assumed. SymPy is used for exact polynomial identities, not for a
claimed classification by finite samples or an independent proof review.
"""
import hashlib,json
from pathlib import Path
import sympy as S
checks={}
def ck(name,yes):
 if not yes:raise AssertionError(name)
 checks[name]=checks.get(name,0)+1
q=S.Rational
L,E,C,H,Q,Chi,Z=S.symbols('L E C H Q Chi Z')
u,v,w,b,c,d,e=S.symbols('u v w b c d e')
m1,m2,m3,m4,m5=S.symbols('m1 m2 m3 m4 m5')
a={-5:m5,-4:m4,-3:m3,-2:m2,-1:m1,0:S.Symbol('a0'),1:e,2:d,3:w,4:v,5:u,6:S.Symbol('a6'),7:c,8:b,9:1}
F={k:S.Integer(0) for k in range(1,9)}
for r,ar in a.items():
 for n in range(4):
  for i in range(n+1):
   j=n-i;k=5*i+6*j-r
   if k in F:F[k]+=ar*S.binomial(q(r,6),n)*S.binomial(n,i)*L**i*E**j
F={k:S.expand(f) for k,f in F.items()}
expected={
1:5*u*E/6+3*L**2/8+2*v*L/3+m1,
2:3*L*E/4+2*v*E/3+2*b*L**2/9+w*L/2+m2,
3:3*E**2/8+4*b*L*E/9+w*E/2+7*c*L**2/72+d*L/3+m3,
4:2*b*E**2/9+7*c*L*E/36+d*E/3+e*L/6+m4,
5:7*c*E**2/72+e*E/6-5*u*L**2/72+m5,
6:-5*u*L*E/36-L**3/16-v*L**2/9-m1*L/6,
7:-5*u*E**2/72-3*L**2*E/16-2*v*L*E/9-m1*E/6-4*b*L**3/81-w*L**2/8-m2*L/3,
8:-3*L*E**2/16-v*E**2/9-4*b*L**2*E/27-w*L*E/4-m2*E/3-35*c*L**3/1296-d*L**2/9-m3*L/2,
}
for k in F:ck('all_column_block_compilation',S.expand(F[k]-expected[k])==0)
ck('sixth_block_syzygy',S.expand(F[6]+L*F[1]/6)==0)
V=q(8,3)*C;U=q(4,3)*H-q(64,81)*b*C
JJ=q(3,8)*Q+q(4,9)*b*U+q(7,72)*c*V
KK=q(2,9)*b*Q+q(7,36)*c*U
MM=q(7,72)*c*Q-q(5,72)*u*V
rr=q(16,27)*b;kk=q(7,27)*c
pp=-q(256,729)*b**2+q(7,27)*c
qq=q(4096,19683)*b**3-q(224,729)*b*c
kap=-q(112,729)*b*c
lam=q(1792,19683)*b**2*c-q(49,729)*c**2-q(5,27)*u
ck('quotient_identities',S.expand(KK-rr*JJ-pp*H-qq*C)==0)
ck('quotient_identities',S.expand(MM-kk*JJ-kap*H-lam*C)==0)
ck('quotient_identities',S.expand(kap+kk*rr)==0)
G=S.expand(F[5]-kk*F[3]-kap*F[2]-lam*F[1]-(lam+kk*pp)*H-kk*qq*C-C*L/6+Chi)
xi=(-8960*b**2*c*u+12096*b*c*v+6615*c**2*u-15309*c*w+19683*e+18225*u**2)/S.Integer(118098)
zeta=(-7168*b**2*c*v+9072*b*c*w+5292*c**2*v-10206*c*d+14580*u*v)/S.Integer(118098)
omega=(-28672*b**3*c+42336*b*c**2)/S.Integer(531441)
nu=(-1792*b**2*c*m1+3024*b*c*m2+1323*c**2*m1-5103*c*m3+3645*u*m1+19683*m5)/S.Integer(19683)
ck('cross_block_identity',S.expand(G-(xi*E+(zeta-C/6)*L+5*u*H/27+omega*C+nu+Chi))==0)
ck('cross_block_identity',S.expand(G).coeff(L,2)==0)
ck('cross_block_identity',S.expand(G).coeff(H)==5*u/27)
# No cancellation of u is performed. Nonconstant Z forces opposite quadratic coefficients.
Xi,Zeta,Omega,Nu=S.symbols('Xi Zeta Omega Nu')
CC=6*Xi*Z+6*Zeta;hh=CC*(2*Z+q(16,27)*b)
Ygiven=-(5*u*hh/27+Omega*CC+Nu)/Xi
Yforced=q(4,3)*((2*Z+q(16,27)*b)*(5*u*Z/6+2*v/3)-2*v*Z/3-w/2)
ck('a5_zero_forced',S.expand(Ygiven).coeff(Z,2)==-q(20,9)*u)
ck('a5_zero_forced',S.expand(Yforced).coeff(Z,2)==q(20,9)*u)
ck('a5_zero_forced',S.expand(Yforced-Ygiven).coeff(Z,2)==q(40,9)*u)
Y=q(8,9)*v*Z+q(128,243)*b*v-q(2,3)*w
ck('a5_zero_forced',S.expand(Yforced.subs(u,0)-Y)==0)
# On the forced u=0 stratum, retain all other parameters.
jj=Z**2+q(32,27)*b*Z+q(7,27)*c
kkk=q(16,27)*b*Z**2+q(14,27)*c*Z
mmm=q(7,27)*c*Z**2
lin3=S.expand(jj*(2*v/3)-(q(3,4)*Z*Y+q(4,9)*b*Y+w*Z/2+d/3))
lin4=S.expand(kkk*(2*v/3)-(q(4,9)*b*Z*Y+q(7,36)*c*Y+d*Z/3+e/6))
lin5=S.expand(mmm*(2*v/3)-(q(7,36)*c*Z*Y+e*Z/6)+C/6)
A=512*b**2*v-648*b*w-378*c*v+729*d
B=448*b*c*v-567*c*w+729*e
ck('terminal_linear_coefficients',S.expand(lin3+A/2187)==0)
ck('terminal_linear_coefficients',S.expand(lin4+(2*Z*A+B)/4374)==0)
ck('terminal_linear_coefficients',S.expand(lin5-C/6+Z*B/4374)==0)
# Independent coefficient extraction from the original blocks after u=0.
for index,top,lin in [(3,jj,lin3),(4,kkk,lin4),(5,mmm,lin5)]:
 f=S.expand(F[index].subs({u:0,E:Z*L+Y}))
 ck('direct_terminal_extraction',S.expand(top*q(3,8)-f.coeff(L,2))==0)
 correction=C/6 if index==5 else 0
 ck('direct_terminal_extraction',S.expand(top*(2*v/3)-f.coeff(L,1)+correction-lin)==0)
# The third and fourth residual equations are incompatible even at the
# possible quartic-composition degree. C=6Xi Z+6Zeta retains its nonzero slope.
P=m1+CC*(2*Z+q(16,27)*b)
f30=q(3,8)*Y**2+w*Y/2+m3
f40=q(2,9)*b*Y**2+d*Y/3+m4
B3=S.expand(jj*P-f30-CC*kkk)
B4=S.expand(kkk*P-f40-CC*mmm)
ck('quartic_degree_obstruction',S.Poly(B3,Z).degree()==4)
ck('quartic_degree_obstruction',B3.coeff(Z,4)==12*Xi)
ck('quartic_degree_obstruction',S.Poly(B4,Z).degree()<=4)
ck('quartic_degree_obstruction',S.expand(lin4).coeff(Z)==lin3)
# Degree inequalities in the general proof, checked at bounded integer controls.
records=[]
for beta in range(2,101):
 for ss in range(1,beta):
  if beta<2*ss and 5*ss<3*beta:
   h=2*ss-beta
   ck('degree_inequality_controls',0<h and 3*h<ss)
   ck('degree_inequality_controls',3*ss<2*beta and 5*ss<3*beta)
   ck('degree_inequality_controls',ss+h<beta and ss+2*h<beta)
   ck('degree_inequality_controls',5*ss-3*beta<0 and 6*ss-4*beta<0)
   if beta in (9,11):records.append({'beta':beta,'s':ss,'remainder_degree':beta+ss,'polynomial_part_degree':h})
ck('requested_families',records==[{'beta':9,'s':5,'remainder_degree':14,'polynomial_part_degree':1},{'beta':11,'s':6,'remainder_degree':17,'polynomial_part_degree':1}])
out={'status':'PASS','checks':sum(checks.values()),'groups':checks,'requested_families':records,
     'sympy_version':S.__version__,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'universal symbolic identities and bounded integer degree controls; author proof, no independent review'}
print(json.dumps(out,sort_keys=True,indent=2))

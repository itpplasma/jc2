#!/usr/bin/env python3
"""Half-degree section, from the original square, with a 58-second cap.
P1: for every s>=3, d=2s, the restricted prefix is the regular pair
    R_(4s),R_(5s) in K[u,c], weights(s,2s), length 10 and topweight 6s.
P2: the exact resultant is (4) in the note; its degree-16 numerator has
    positive shifted coefficients at theta=3/2+v and theta=-1-v.
P3: the canonical monic basis gives an exact scalar-only u^7 certificate.
P4: s=2 has an additional mu1 term and the same length-10 conclusion;
    treating it as the s>=3 equation is a forbidden simplification.
Finite checks do not prove the uniform claim; its resultant formula and
sign proof do. No Groebner bases and no free-variable divisions.
"""
import signal
import time
import sympy as sp
from sympy.polys.rings import ring

COUNT=0
HCOEFF=[412934760,-3582597357,13832979435,-31222739706,45250558834,
 -42983974046,25130270776,-5906177588,-3509611776,3923311232,
 -1603484496,197363136,112588192,-65593056,16131328,-2065728,112896]

def check(ok,label):
 global COUNT
 if not ok: raise AssertionError('FAIL: '+label)
 COUNT+=1; print('PASS:',label)

def cap(*_):raise TimeoutError('58-second cap')

def square_rows(s,lam,domain,jet=False):
 """Solve the z^7,z^6,z^5 coefficients of the ORIGINAL square.
 No H_r recurrence or displayed residual formula is used here.
 z=y^s; Q=z^2+u*z+c; A degree 4. For s=2 retain mu1=-c*A_z(0)/3.
 """
 P,u,c=ring('u,c',domain); Z=P.zero; O=P.one
 def cv(v):return P(v)
 def mul(a,b):
  out=[Z]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):
    if x and y:out[i+j]+=x*y
  return out
 def at(a,i):return a[i] if 0<=i<len(a) else Z
 def add(*aa):return [sum((at(a,i) for a in aa),Z) for i in range(max(map(len,aa)))]
 def sc(a,x):return [x*v for v in a]
 Q=[c,u,O]; Q2=mul(Q,Q)
 def error(A):
  # mu2=mu0=0 on this periodic section.
  inside=add(A,sc(Q2,cv(-sp.Rational(1,4))),sc(Q,c/4))
  small=sc(Q,c/4)
  Ap=[(i+1)*A[i+1] for i in range(4)]
  E=add(sc(mul(inside,inside),6),sc([Z]+mul(A,Ap),cv(-4*s)),sc(mul(small,small),-6))
  if jet:E=add(E,[Z]+sc(Q,c*A[1]))
  return E
 A=[-c*c/4,Z,Z,Z,cv(lam)]
 for h in (3,2,1):
  base=at(error(A),4+h); trial=A[:];trial[h]+=O
  pivot=at(error(trial),4+h)-base
  assert pivot.is_ground and pivot
  A[h]=-base/pivot
 E=error(A)
 assert all(not at(E,i) for i in range(5,9))
 F,G=at(E,4),at(E,3)
 assert all(sum(a*w for a,w in zip(ex,(1,2)))==4 for ex in F)
 assert all(sum(a*w for a,w in zip(ex,(1,2)))==5 for ex in G)
 assert all(ex[0]>=1 for ex in G)
 return P,u,c,A,E,F,G

def canonical_check(P,u,c,F,G):
 K=P.domain; a=F[(4,0)];b=F[(2,1)];eta=F[(0,2)]
 AA=G[(5,0)];BB=G[(3,1)];CC=G[(1,2)]
 delta=BB-CC*b/eta;eps=AA-CC*a/eta
 assert delta and eta
 kap=eps/delta;ell=b/eta-2*kap;beta=kap*kap-b*kap/eta+a/eta
 assert beta
 z=c+kap*u*u;phi=F/eta
 assert phi==z*z+ell*u*u*z+beta*u**4
 assert G==(CC/eta)*u*F+delta*u**3*z
 assert beta*u**7==u**3*phi-(z+ell*u*u)*u**3*z
 return delta

def resultant_from_rows(F,G):
 u,c=sp.symbols('u c')
 f=F.as_expr().subs(u,1);g=G.as_expr().subs(u,1)
 return sp.factor(sp.resultant(f,g,c))

def generic_proof():
 th,v=sp.symbols('th v');s=3*th**2/2
 K=sp.QQ.frac_field(th);lam=1/(4*(1-2*th))
 P,u,c,A,E,F,G=square_rows(s,lam,K)
 res=resultant_from_rows(F,G)
 H=sp.Poly.from_list(HCOEFF,th).as_expr()
 wanted=81*th**4*H/(256*(2*th-1)*(3*th-2)**4*(5*th-4)**3*(7*th-4)**10)
 check(sp.cancel(res-wanted)==0,'symbolic resultant from the original square')
 delta=canonical_check(P,u,c,F,G)
 D=sp.Poly.from_list([11475,-49287,83005,-67960,23689,2784,-5286,1704,-192],th).as_expr()
 dw=-3*th**2*D/(4*(th-1)*(3*th-2)*(5*th-4)**2*(7*th-4)**3*(9*th**3-8*th**2+1))
 check(sp.cancel(K.to_sympy(delta)-dw)==0,'exact canonical delta and scalar-only u^7 cofactor identity')
 for shift,sign in ((sp.Rational(3,2),1),(-1,-1)):
  cs=sp.Poly(D.subs(th,shift+sign*v).expand(),v).all_coeffs()
  check(all(x>0 for x in cs),f'canonical delta nonzero by positive shift {shift},{sign}')
 check(sp.rem(D*D.subs(th,-th),th*th-2,th)==-265357568,
       's=3: delta numerator nonzero at both embeddings')
 for shift,sign in ((sp.Rational(3,2),1),(-1,-1)):
  coeff=sp.Poly(H.subs(th,shift+sign*v).expand(),v).all_coeffs()
  check(all(x>0 for x in coeff),f'all 17 coefficients positive at theta={shift}+({sign})v')
 rem=sp.rem(H,th*th-2,th);conj=rem.subs(th,-th)
 norm=sp.rem(rem*conj,th*th-2,th)
 check(norm!=0 and not norm.has(th),'s=3: numerator nonzero at both roots of theta^2=2')
 print('H modulo theta^2-2:',rem)
 print('Norm at s=3:',norm)
 # Leading coefficients of the two quadratics are nonzero functions; the
 # resultant formula remains valid at degree drops, so no extra exclusion.
 check(F.get((0,2),K.zero)!=0,'first row has the required c^2 unit as a rational function')
 return H

def fixed_instances():
 # Both degree-four roots, computed with the load-bearing low jet.
 th=sp.sqrt(sp.Rational(4,3));K=sp.QQ.algebraic_field(th)
 resnorm=[];delnorm=[]
 for sg in (1,-1):
  lam=1/(4*(1-2*sg*th))
  P,u,c,A,E,F,G=square_rows(2,lam,K,jet=True)
  res=resultant_from_rows(F,G)
  check(res!=0,f'd=4, sign {sg}: corrected first and third prefix rows are coprime')
  delnorm.append(K.to_sympy(canonical_check(P,u,c,F,G)));resnorm.append(res)
  check(True,f'd=4, sign {sg}: canonical monic basis and exact u^7 identity')
  _,_,_,_,_,_,wrong=square_rows(2,lam,K,jet=False)
  check(G!=wrong,f'd=4, sign {sg}: omitting mu1 changes the retained row')
 check(sp.simplify(resnorm[0]*resnorm[1])==sp.Rational(2883549729996513,44310556274650573189414912),'d=4 exact displayed resultant norm')
 check(sp.simplify(delnorm[0]*delnorm[1])==sp.Rational(9641025,18690551776),'d=4 exact displayed delta norm')
 for s in (3,4,5,6,8,12):
  for sg in (1,-1):
   th=sg*sp.sqrt(sp.Rational(2*s,3));lam=1/(4*(1-2*th))
   K=sp.QQ if th.is_Rational else sp.QQ.algebraic_field(th)
   P,u,c,A,E,F,G=square_rows(s,lam,K)
   check(resultant_from_rows(F,G)!=0,f'd={2*s}, sign {sg}: exact two-row resultant nonzero')
   canonical_check(P,u,c,F,G)
   check(True,f'd={2*s}, sign {sg}: exact canonical basis and u^7 identity')
   check(F.get((0,2),K.zero)!=0,f'd={2*s}, sign {sg}: u=0 retains c=0, no axis discarded')
 # Explicit Hilbert polynomial of the proved regular pair, with t of weight s.
 t=sp.Symbol('t');h=1+t+2*t*t+2*t**3+2*t**4+t**5+t**6
 check(sp.expand(h*(1-t)*(1-t*t)-(1-t**4)*(1-t**5))==0,'length 10, top weight 6s Hilbert identity')
 check(h.subs(t,1)==10,'exact constant colength 10')

def controls():
 y,c=sp.symbols('y c');q=y**3+c;A=-q*q/4
 error=6*(A-q*q/4+c*q/4)**2-4*y*A*sp.diff(A,y)-6*(c*q/4)**2
 check(sp.expand(error)==0,'d=3 exception retained outside even-degree claim')
 x=sp.Symbol('x');q=x+y**4;g=y+q**3
 jac=lambda f,g:sp.expand(sp.diff(f,x)*sp.diff(g,y)-sp.diff(f,y)*sp.diff(g,x))
 check(jac(q,g)==1 and jac(q*q,q**3)==0,'automorphism and composition controls')
 C=x*x*y*(y+1)**3;D=x*y*(y+1)
 check(jac(C,D)==C.expand(),'Abhyankar control; no perfect-power inference')

def main():
 signal.signal(signal.SIGALRM,cap);signal.alarm(58);start=time.monotonic()
 generic_proof();fixed_instances();controls()
 signal.alarm(0);print(f'{COUNT} PASS, 0 FAIL in {time.monotonic()-start:.3f} s')

if __name__=='__main__':main()

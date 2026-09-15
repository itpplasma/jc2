#!/usr/bin/env python3
"""Runs all R8-5 endpoint, contact and rational-triangular audits (<60 s)."""
from __future__ import annotations
import time
import sympy as S
import check_r8_h9_general_corner_contact_gpt_6_astra_pro as C
import check_r8_h9_general_corner_gpt_6_astra_pro as B

require,equal,jac = B.require,B.equal,B.jac
u,t,d,v = B.u,B.t,B.d,B.z


def top_degree(expression, variable=t):
    expr=S.expand(expression)
    if expr == 0:
        return -S.oo
    return max(term.as_powers_dict().get(variable,0)
               for term in S.Add.make_args(expr))


def positive_evaluation(H,K,shear):
    HH=S.expand(H.subs(d,shear))
    KK=S.expand(K.subs(d,shear))
    require(max(top_degree(HH),top_degree(KK))>0,
            'At least one evaluated component has a positive Laurent power')
    return HH,KK


# Unit-normal resonance: retain BOTH component-zero strata and b=1.
for aa in [2,10]:
    Z=d*t**aa+1
    H=t*t*(Z*Z+1)
    K=t**3*(Z**3+S.Rational(3,2)*Z)
    pp=aa+4
    equal(jac(H,K,d,t),-3*t**pp,'Unit-normal source from definitions')
    require((pp+1)-(aa+1)>1,'All-normal Z>E bound')
    if aa==10:
        require((pp+1)-(aa+1)<aa+1,'Z>W is FALSE outside its a<b scope')
    HH,KK=positive_evaluation(H,K,-t**(-aa))
    equal(HH,t*t,'Unit resonance: surviving H')
    equal(KK,0,'Unit resonance: retain zero K')
    HH,KK=positive_evaluation(H,K,(-1+S.I)*t**(-aa))
    equal(HH,0,'Unit resonance: retain zero H')
    equal(KK,S.I*t**3/2,'Unit resonance: surviving K')
    for shear in [0,t**(-1),t**(-aa-1),t**(-aa)+t**(-aa-1)]:
        positive_evaluation(H,K,shear)

# Both R7 algebraic roots, at the a>b, b>=2 physical contact.
for beta in [(6+S.sqrt(6))/18,(6-S.sqrt(6))/18]:
    cc=S.Rational(4,3)
    dd=S.Rational(2,9)+4*beta/3
    ee=-S.Rational(4,81)+4*beta/9
    H=d**9*t**3+d**5*t*t+beta*d*t
    K=d**12*t**4+cc*d**8*t**3+dd*d**4*t*t+ee*t
    H=S.expand(H.subs(d,d*t))
    K=S.expand(K.subs(d,d*t))
    equal(jac(H,K,d,t),beta*ee*t*t,'Both-root R7 contact source')
    require(S.simplify(beta*ee)!=0,'Neither algebraic source is zero')
    for shear in [0,t**(-1),t**(-2)]:
        positive_evaluation(H,K,shear)

# Mixed negative shears: test the full transformed source and the u-poles.
H,K,nn,last=C.contact(1,2,2)
for U,V in [(u,1),(u-1,1),(u**3,1/u),(1/u,u)]:
    TV=V*v
    L=U+TV**(-1)+2*TV**(-2)
    F=S.expand(H.subs({d:L,t:TV},simultaneous=True))
    G=S.expand(K.subs({d:L,t:TV},simultaneous=True))
    source=S.diff(U,u)*V**2
    require(S.diff(source,u)==0 and source!=0,'Exact source-preserving factor')
    equal(jac(F,G,u,v),source*v,'Whole rational-triangular source')
    if V==1:
        F0=S.expand(F.subs(u,0))
        G0=S.expand(G.subs(u,0))
        require(max(top_degree(F0,v),top_degree(G0,v))>0,
                'Whole pair fails original-origin descent')
        equal(F.coeff(v,-6),16,'Full opposite polar row retained in H')
        equal(G.coeff(v,-9),S.Rational(512,3),
              'Full opposite polar row retained in K')
    else:
        bad=G if V==1/u else F
        _,den=S.fraction(S.cancel(bad))
        require(S.expand(den.subs(u,0))==0,'Rational coefficient pole is not canceled')

# Legacy hostile inputs copied as definitions from the main R3-H9 checker.
# Its stored residuals are NOT used to manufacture these Jacobians.
def legacy_controls():
    r,w,alpha,tau=S.symbols('r w alpha tau')
    F=r**8+alpha*w
    G=r**9+S.Rational(9,8)*alpha*r*w
    equal(jac(F,G,r,w),-S.Rational(9,8)*alpha**2*w,
          'Legacy completion f+alpha*w: exact source')
    require(S.rem(alpha,1+u,u)!=0,'Legacy completion descent divisor fails')
    for N in [0,2]:
        ss=w*(1-(-r*w)**(N+1))
        F=r**8+alpha*ss
        G=r**9+S.Rational(9,8)*alpha*r*ss
        expected=-S.Rational(9,8)*alpha**2*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)
                                                  +(N+2)*r**(2*N+2)*w**(2*N+3))
        equal(jac(F,G,r,w),expected,'Legacy finite-row full bracket')
        equal(S.expand(F).coeff(r,7).coeff(w,1),0,'Legacy finite-row missing top')
    root=r*(r-w)**3-(w-r)**2
    bb=r*(w-r)+S.Rational(1,3)
    F=root**2+bb
    G=root**5+S.Rational(5,2)*root**3*bb+S.Rational(15,8)*root*bb**2
    G-=S.Rational(5,16)*r*r+S.Rational(5,24)*root
    equal(jac(F,G,r,w),S.Rational(5,8)*r*r,'Legacy n=5 nonconstant source')
    HH=r**4-3*r**3*w+3*r*r*w*w-3*r*r-r*w**3+6*r*w-w*w+3
    hh=r**4-3*r*r+3
    ff,gg=hh**2,hh**3+r**3
    uu=S.cancel(S.diff(ff,r)/r)
    vv=S.cancel(S.diff(gg,r)/r)
    ac=S.expand((1-S.Rational(3,4)*r)*uu-S.expand(HH**2).coeff(w,1))
    bc=S.expand((1-S.Rational(3,4)*r)*vv-S.expand(HH**3).coeff(w,1))
    ee=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    dd=-S.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5
                             -9996*r**4-15552*r**3+9504*r*r+5169*r-3108)
    def lift1(z):
        return z*w+z.subs(r,0)*r*w*w
    def lift2(z):
        return z*w*w+(z.subs(r,0)*r+S.diff(z,r).subs(r,0)*r*r)*w**3
    F=HH**2+lift1(ac)+lift2(ee)
    G=HH**3+r**3+lift1(bc)+lift2(dd)
    J=S.Poly(S.expand(jac(F,G,r,w)),w)
    equal(J.nth(11),486*r**4,'Legacy (32,48) full-input row 11 defect')
    equal(J.nth(2).subs(r,0),-S.Rational(1683,8),'Legacy (32,48) row 2 defect')
    rel=6*tau*tau-5*tau+324
    cc=20*r**4-54*r*r+30+tau*uu
    dd=9*(r*r-1)*(6*r*r-11)*hh+tau*vv
    F=ff+uu*w+cc*w*w+((30-36*tau)*r+36*r*r)*w**3
    G=gg+vv*w+dd*w*w+((297-162*tau)*r+(162+3*tau)*r*r)*w**3
    J=S.Poly(S.expand(jac(F,G,r,w)),w)
    equal(J.nth(5),54*r*r*rel,'Extreme-row control: both quadratic roots retained')
    equal(J.nth(2).subs(r,0),36*(9*tau-5),'Extreme-row lower defect')
    require(S.gcd(rel,9*tau-5)==1,'Extreme-row defect survives both roots')

legacy_controls()

print(f'PASS ALL R8-5: {B.CHECKS} exact audits; {time.monotonic()-B.START:.3f} s.')
print('SCOPE: no all-pair triangular producer; universal adapted H9 remains unproved.')

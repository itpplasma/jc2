#!/usr/bin/env python3
"""R8-7 exact regressions; NOT a decision of H9, H10, or JC2.

Predictions recorded before execution:
1. The native d=4 R=x(xy^4-lambda)^3 and the reviewed (alpha,beta)=(3,5),
   d=6 R=x^3(xy^2-lambda)^15 have endpoints (4,12),(18,30), respectively.
   Their degree-two auxiliary f is obtained from the coefficient equation;
   direct partial differentiation independently verifies [xy f,R]=R.
2. The H6 multipliers are -w and -w^-1. The second fixture's distinct cubic
   cover has multiplier -3w and face z^3(z-lambda*w)^15, NOT in C[z^3,w^3].
3. The new A1/A2 arithmetic sieve at u+v<=20 leaves FIVE tuples, not just
   the exceptional d=4 triple root. Two independent integer enumerations agree.
4. Monomial reconstruction and inverse binomial translation retain all marks
   for rho,h=(4,1),(2,1),(3,2),(5,3), including zero coefficients.
5. Every hostile control is accepted/rejected only by its actual hypotheses:
   the automorphism has J=1; compositions have J=0; Abhyankar has J=C;
   the near-Keller input has nonzero row 11; finite-row controls have a later
   residual and fail the prescribed leading face.

Inputs: reviewed tables in ggv-literal-chart-corner-theorem.md and
  ggv-corner-tables-beyond-table-two.md; hostile input polynomials in
  check_r3_h9_gpt_6_astra_pro.py (hostile_controls).
No project checker is imported. No Groebner bases, numerical arithmetic,
external files, or assumed residual formulas are used as computation inputs.
The notes contain the universal proofs; these finite tests are regressions.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import gcd
from time import monotonic
import signal
import sympy as s

x,y,z,w,u,t,X,Y,L = s.symbols('x y z w u t X Y L')
COUNT=0
START=monotonic()

def check(ok, name):
    global COUNT
    if not bool(ok):
        raise AssertionError(name)
    COUNT+=1

def eq(a,b,name):
    check(s.cancel(s.expand(a-b))==0,name)

def jac(a,b,xx=x,yy=y):
    if a.is_polynomial(xx,yy) and b.is_polynomial(xx,yy):
        aa,bb=s.Poly(a,xx,yy),s.Poly(b,xx,yy)
        return (aa.diff(xx)*bb.diff(yy)-aa.diff(yy)*bb.diff(xx)).as_expr()
    return s.diff(a,xx)*s.diff(b,yy)-s.diff(a,yy)*s.diff(b,xx)

def coeffs(a,xx=x,yy=y):
    out={}
    for term in s.Add.make_args(s.expand(a)):
        if term==0: continue
        powers=term.as_powers_dict()
        i,j=powers.get(xx,s.S.Zero),powers.get(yy,s.S.Zero)
        if not i.is_Integer or not j.is_Integer:
            raise ValueError('nonintegral Laurent exponent')
        c=s.cancel(term/xx**i/yy**j)
        if c.has(xx,yy): raise ValueError('coordinate in coefficient')
        key=(int(i),int(j)); out[key]=out.get(key,0)+c
    return {k:s.expand(v) for k,v in out.items() if v!=0}

def weighted(a,rho,q):
    cc=coeffs(a); degree=max(rho*i-q*j for i,j in cc)
    face=sum(c*x**i*y**j for (i,j),c in cc.items() if rho*i-q*j==degree)
    return degree,s.expand(face)

def fixtures():
    for r,rho,q,power,end,ename in (
            (1,4,1,3,(4,12),'d4'),(3,2,1,15,(18,30),'alpha3beta5_d6')):
        pp=(w-L)**power
        cs=s.symbols('c0:3'); ff=sum(cs[i]*w**i for i in range(3))
        W=rho*r; h=rho-q
        equation=s.Poly(s.expand(-r*ff*(w-L)+h*power*w*ff-W*w*s.diff(ff,w)*(w-L)-(w-L)),w)
        solutions=s.solve(equation.all_coeffs(),cs,dict=True)
        check(len(solutions)==1,ename+' unique auxiliary coefficients')
        ff=s.factor(ff.subs(solutions[0]))
        R=x**r*(x**q*y**rho-L)**power
        E=x*y*ff.subs(w,x**q*y**rho)
        eq(jac(E,R),R,ename+' eigenidentity from partial derivatives')
        degree,face=weighted(R,rho,q)
        check(degree==W,ename+' source weight')
        cc=coeffs(face)
        check(max(cc,key=lambda k:k[1])==end,ename+' top endpoint')
        check(min(cc,key=lambda k:k[1])==(r,0),ename+' lower endpoint')
        check(set(cc)=={(r+q*k,rho*k) for k in range(power+1)},ename+' complete lattice face')
        pbin=(z**rho-L)**power; fbin=z*ff.subs(w,z**rho)
        eq(h*fbin*s.diff(pbin,z)-W*s.diff(fbin,z)*pbin,rho*pbin,ename+' binary Euler equation')
        check(s.degree(s.gcd(fbin.subs(L,1),s.diff(fbin.subs(L,1),z)),z)==0,ename+' all auxiliary roots simple')
        check(s.cancel(ff.subs(w,0))==-s.Rational(1,r),ename+' origin coefficient')
        P=s.expand(R**2+y+1); G=s.expand(R**3+x+1)
        eq(weighted(P,rho,q)[1],R**2,ename+' actual P-face')
        eq(weighted(G,rho,q)[1],R**3,ename+' actual Q-face')
        eq(jac(R**2,R**3),0,ename+' commuting common powers')
        check(jac(P,G)!=0 and s.Poly(jac(P,G),x,y).total_degree()>0,ename+' face control not Keller')
        H=s.expand(R.subs({x:z*w**(rho-1),y:w**(-q)},simultaneous=True))
        expected=z**r*w**((rho-1)*r-q*power)*(z**q-L*w**q)**power
        eq(H,expected,ename+' literal H6 homogeneous face')
        check({i+j for i,j in coeffs(H,z,w)}=={W},ename+' Laurent ordinary degree')
        eq(jac(z*w**(rho-1),w**(-q),z,w),-q*w**(rho-q-2),ename+' H6 multiplier')
        # Clear the root ramification explicitly; no fractional-power simplifier.
        shifted=s.expand(R.subs(L,1).subs({x:X**rho,y:Y+X**(-q)},simultaneous=True))
        shifted_terms=coeffs(shifted,X,Y); low=min(j for i,j in shifted_terms)
        check(low==power,ename+' translated root multiplicity')
        check((W+q*power,power) in shifted_terms,ename+' corrected shift exponent sign')
        check(Q(W+q*power,rho)<power,ename+' shifted endpoint above diagonal')
        # Constant polar coefficient is a theorem of the reviewed bridge, not emptiness.
        pt=s.expand(P.subs(L,1).subs({x:1+u*t**rho,y:t**(-q)},simultaneous=True))
        pc=coeffs(pt,u,t); bot=min(j for i,j in pc)
        check(bot==-q*2*end[1],ename+' translated bottom valuation')
        check({i:c for (i,j),c in pc.items() if j==bot}=={0:s.Integer(1)},ename+' translated constant bottom')
        if ename=='alpha3beta5_d6':
            cubic=s.expand(R.subs({x:z*w**5,y:w**(-3)},simultaneous=True))
            eq(cubic,z**3*(z-L*w)**15,'reviewed cubic-cover face')
            eq(jac(z*w**5,w**(-3),z,w),-3*w,'distinct cubic multiplier')
            check(coeffs(cubic,z,w)[(17,1)]==-15*L,'cubic cover has a non-descending monomial')
            check(any(i%3 or j%3 for i,j in coeffs(cubic,z,w)),'not in C[z^3,w^3]')


def arithmetic_sieve():
    first=set(); second=set()
    def add(rows,U,V,rho,q,f1,f2):
        de=gcd(f1-1,f2-1); W=rho*U-q*V
        for length in range(1,V//rho+1):
            r=U-length*q; ss=V-length*rho
            if not 0<=ss<r<U: continue
            for gamma in range(1,length+1):
                if gamma<=Q(W,rho-q): continue
                if de==1 and gamma!=length: continue
                ap=W+q*gamma
                if rho-Q(ap,gamma)>1 or gcd(ap,gamma)>1:
                    rows.add((U,V,rho,q,r,ss,f1,f2,length,gamma))
    for U in range(2,20):
        for V in range(U+1,21-U):
            for f1 in range(2,U):
                if (V*f1)%U: continue
                f2=V*f1//U; de=gcd(f1-1,f2-1)
                rho=(f2-1)//de; q=(f1-1)//de
                if 1<=q<rho<=U and rho*U-q*V>0:
                    add(first,U,V,rho,q,f1,f2)
            # Independent search starts from primitive normals, not eigenendpoints.
            for rho in range(2,U+1):
                for q in range(1,rho):
                    if gcd(rho,q)!=1: continue
                    W=rho*U-q*V
                    if W<=0: continue
                    f1=Q((rho-q)*U,W); f2=Q((rho-q)*V,W)
                    if f1.denominator==f2.denominator==1 and 2<=f1<U:
                        add(second,U,V,rho,q,int(f1),int(f2))
    expected={(4,12,4,1,1,0,3,9,3,2),(4,12,4,1,1,0,3,9,3,3),
              (6,10,2,1,1,0,3,5,5,4),(6,12,3,1,2,0,2,4,4,4),
              (8,12,2,1,2,0,2,3,6,6)}
    check(first==second==expected,'two independent sieves give exactly five candidates')
    check(any(row[-1]==2 and row[:2]==(4,12) for row in first),'arithmetic sieve does not prove triple root')


def chart_oracles():
    pp=x**3*y**5+2*x**2*y**2-y+1
    qq=x**2*y**4+x+y**2
    for rho,h in ((4,1),(2,1),(3,2),(5,3)):
        for translated in (False,True):
            xx=u*t**rho+(1 if translated else 0); yy=t**(-h)
            F=s.expand(pp.subs({x:xx,y:yy},simultaneous=True))
            G=s.expand(qq.subs({x:xx,y:yy},simultaneous=True))
            expected=-h*t**(rho-h-1)*jac(pp,qq).subs({x:xx,y:yy},simultaneous=True)
            eq(jac(F,G,u,t),expected,'chain rule with full nonconstant source')
            cc=coeffs(F,u,t)
            for (i,j),c in cc.items():
                check((rho*i-j)%h==0,'native congruence')
                sy=(rho*i-j)//h
                check(0<=i<=3 and 0<=sy<=5,'source rectangle inequalities')
            for i in range(4):
                for j in range(6):
                    recovered=sum((-1)**(k-i)*s.binomial(k,i)*cc.get((k,rho*k-h*j),0)
                                  for k in range(i,4)) if translated else cc.get((i,rho*i-h*j),0)
                    eq(recovered,s.Poly(pp,x,y).coeff_monomial(x**i*y**j),'full inverse including zero marks')
            bad=u**0*t**h
            check((rho*0-h)%h==0 and (rho*0-h)//h<0,'deck invariant does not imply source polynomiality')
    # Derive the general auxiliary equation without assuming it vanishes.
    for rho,q,r,ss,pp,ff in ((4,1,1,0,1+w**2+w**3,1-w),
                           (5,2,3,1,1+w**3,0*w),
                           (3,1,2,0,(w-1)**2*(w+1),1+w+w**2)):
        R=x**r*y**ss*pp.subs(w,x**q*y**rho)
        E=x*y*ff.subs(w,x**q*y**rho); W=rho*r-q*ss
        rhs=(ss-r)*ff*pp+(rho-q)*w*ff*s.diff(pp,w)-W*w*s.diff(ff,w)*pp
        eq(jac(E,R),x**r*y**ss*rhs.subs(w,x**q*y**rho),'auxiliary equation from definitions on zero strata')
    for ell in (2,3,5):
        a=x**s.Rational(1,ell); b=ell*x**s.Rational(ell-1,ell)*y
        eq(jac(a,b),1,'ramified Keller calibration')
        eq(jac(-ell*x*y,a),a,'native ramified eigenform calibration')
    eq(jac(x,y),1,'equality-weight exception must be retained')


def hostile_controls():
    r=w0=s.Symbol('r'); v=s.Symbol('v'); alpha=s.Symbol('alpha')
    F=r**8+alpha*v; G=r**9+s.Rational(9,8)*alpha*r*v
    eq(jac(F,G,r,v),-s.Rational(9,8)*alpha**2*v,'completion control full sourced bracket')
    for N in (0,2):
        S=v*(1-(-r*v)**(N+1)); F=r**8+alpha*S; G=r**9+s.Rational(9,8)*alpha*r*S
        J=s.Poly(s.expand(jac(F,G,r,v)),v)
        check(J.nth(2*N+3)!=0,'finite-row control retains later residual')
        eq(s.expand(F).coeff(r,7).coeff(v,1),0,'finite-row control misses required leading face')
    A=-r*v**3-v**2+r**3
    f=t**5+t**3; g=t**7+s.Rational(7,5)*t**5+s.Rational(7,25)*t**3-s.Rational(7,125)*t
    eq(jac(f.subs(t,A),g.subs(t,A),r,v),0,'Jacobian-zero composition retained')
    C=x**2*y*(y+1)**3; D=x*y*(y+1)
    eq(jac(C,D),C,'Abhyankar variable source, not Keller')
    for nn,kk in ((3,2),(5,3),(16,2)):
        P=x+y**nn; G=y+P**kk
        eq(jac(P,G),1,'automorphism preserved')
        check(s.degree(G,x)==kk*s.degree(P,x),'automorphism has divisible x-degree ratio, not m,n>1')
    # Actual near-Keller inputs from the repository, not a stored residual.
    H=r**4-3*r**3*v+3*r*r*v*v-3*r*r-r*v**3+6*r*v-v*v+3
    h=r**4-3*r*r+3; f=h*h; g=h**3+r**3
    uu=s.cancel(s.diff(f,r)/r); vv=s.cancel(s.diff(g,r)/r)
    ac=s.expand((1-s.Rational(3,4)*r)*uu-s.expand(H**2).coeff(v,1))
    bc=s.expand((1-s.Rational(3,4)*r)*vv-s.expand(H**3).coeff(v,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    DD=-s.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r*r+5169*r-3108)
    def lift1(a): return a*v+a.subs(r,0)*r*v*v
    def lift2(a): return a*v*v+(a.subs(r,0)*r+s.diff(a,r).subs(r,0)*r*r)*v**3
    F=H**2+lift1(ac)+lift2(E); G=H**3+r**3+lift1(bc)+lift2(DD)
    J=s.Poly(jac(F,G,r,v),v)
    eq(J.nth(11),486*r**4,'near-Keller fails row 11 from full input')
    eq(J.nth(2).subs(r,0),-s.Rational(1683,8),'near-Keller independent row 2 defect')
    tau=s.Symbol('tau'); relation=6*tau*tau-5*tau+324
    C0=20*r**4-54*r*r+30+tau*uu; D0=9*(r*r-1)*(6*r*r-11)*h+tau*vv
    F=f+uu*v+C0*v*v+((30-36*tau)*r+36*r*r)*v**3
    G=g+vv*v+D0*v*v+((297-162*tau)*r+(162+3*tau)*r*r)*v**3
    J=s.Poly(jac(F,G,r,v),v)
    eq(J.nth(5),54*r*r*relation,'extreme-row control both roots retained')
    eq(J.nth(2).subs(r,0),36*(9*tau-5),'extreme-row control low defect')
    check(s.gcd(relation,9*tau-5)==1,'low defect at both quadratic roots')


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55 second cap')))
        signal.alarm(55)
    for fn in (fixtures,arithmetic_sieve,chart_oracles,hostile_controls):
        fn(); print('PASS',fn.__name__,flush=True)
    elapsed=monotonic()-START
    check(elapsed<55,'runtime cap')
    print(f'PASS: {COUNT} exact checks in {elapsed:.3f} seconds; no uniform emptiness claim.')
    if hasattr(signal,'SIGALRM'): signal.alarm(0)

if __name__=='__main__':
    main()

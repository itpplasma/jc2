#!/usr/bin/env python3
"""R3-H9 exact tests. Predictions frozen before first mathematical execution.
P1. Direct coordinate derivatives give the H6/U1/H5 sources, including the
    compulsory negative H5 endpoint and Euler correction after pole clearing.
P2. Direct differentiation of phi=rad(A)*Q/A gives the radical source
    operator. Complete positive, zero and negative effective-root modes commute.
P3. The d=4 (5,7) squarefree weights exclude their nonzero constant sources;
    the repeated-root face survives. The unsheared starting face survives too.
P4. H6's auxiliary equation supplies the source solution at the starting
    weight. At H5 (2,3) it is phi=(2u-3)/(18u^5(u-1)^29), for kappa=1.
P5. For deficit T, the first-order correction is automatic for every tested
    lower coefficient C; this is NOT a statement about higher corrections.
P6. H5's source-defined two-face F has both endpoints; recurrence and finite
    binomial oracles agree for EVERY high/low kernel. Direct brackets vanish
    outside the delivered 18-row window. At least one middle residual of
    the chosen endpoint combination is nonzero at u=2, kappa=1.
P7. U1 K1/K2 retain different bottom divisors. Effective (6,9) composition
    survives; literal atlas degree and sheared degree differ. Every hostile
    source defect remains detectable. No full H5 decision or collapse claimed.
P8. Delivery-resumption prediction (before execution): the rational source
    agrees with U3 (5), including the sign, pole orders 5/29 and leading
    coefficients. Replacing the raw seed's f_11 by -36*u^18*(u-1)^16 preserves
    both faces and support and satisfies U3's strict cut. With every endpoint
    mode retained, outside rows still vanish but some middle row still fails.
P9. General local source-cut: for J(F,G)=-c*v^p, p>=0, a finite root with
    ord f_S=e, every first Newton slope beta is <= max(1,e/S,(p+2)e/S-1).
    The proof uses the radical operator with RHS c*z^p; its polynomial
    numerator is divisible by z^p at a positive exposed face. At H5,
    S=12,e=30,p=0 this gives beta<=4 and ord f_i>=max(0,4*i-18).
    For G the analogous orders are >=max(0,4*j-27).
P10. At H5 a first slope beta>5/2 has a square leading face, and the
    source weight obeys T<(5/2)*s. Combining its congruence and radical
    degree bounds leaves ell=2,4,6,7,10,16 where ell=12*T/s.
    ell=6 and 7 fail the exact radical source equation; hence only
    beta=4,3,8/3,13/5 may remain above 5/2. At beta=4 the two surviving
    faces are z^8(z-b)^4 and z^10(z-b)^2, b!=0, after top scaling.
    At beta=8/3 and 13/5 the faces z^6(z^3+b)^2 and z^2(z^5+b)^2
    do have rational source completions, so must NOT be excluded.
P11. A source-defined supported H5 fixture can preserve both faces and
    satisfy ALL new F cuts, with f_11=-36*u^8*(u-1)^26. Recomputing all
    endpoint projections retains vanishing outside the 18-row residual
    window, but at least one middle row fails at the fixed exact sample.
    This is not a full solution and is not a collapse proof.
P12. The two-face H5 composition F=R^2+1, G=R^3 has zero Jacobian and
    f_11=-36*u^19*(u-1)^15. It violates the new cut and must survive when
    the nonzero-source premise is removed.
No Groebner bases; no network, repository imports, file writes or random tests.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from math import comb, gcd
import sys
import time
import sympy as sp

u,t,r,w,x,y,v,eps = sp.symbols('u t r w x y v eps')
COUNT=0

def check(ok: bool, label: str) -> None:
    global COUNT
    if not bool(ok):
        print('FAIL',label,flush=True)
        raise AssertionError(label)
    COUNT+=1
    print('PASS',label,flush=True)

def eq(a, b, label: str) -> None:
    check(sp.cancel(a-b)==0,label)

def jac(F,G,a,b):
    return sp.diff(F,a)*sp.diff(G,b)-sp.diff(F,b)*sp.diff(G,a)

def radical(A):
    return sp.Poly(A,u).sqf_part().monic().as_expr()

def coordinate_checks():
    for rho,h in ((4,1),(2,1),(6,3),(5,2)):
        eq(jac(u*t**(rho-1),t**(-h),u,t),-h*t**(rho-h-2),
           f'H6 determinant rho={rho}, h={h}')
        eq(jac(u*t**rho,t**(-h),u,t),-h*t**(rho-h-1),
           f'U1 determinant rho={rho}, h={h}')
    F=u*u*t**2+(u+1)/t**2+1/t**6
    G=u**3*t**3+(u*u+2)/t+1/t**9
    UU,VV=t**6*F,t**9*G
    eq(t*jac(UU,VV,u,t)+6*UU*sp.diff(VV,u)-9*sp.diff(UU,u)*VV,
       t**16*jac(F,G,u,t),'H5 pole clearing retains both Euler terms')

def source_operator_checks():
    # Each oracle is a derivative of the ORIGINAL rational homogeneous pair.
    for A,s,T in ((u**5*(u-1)**15,20,3),
                  (u*(u-1)**5,2,1),
                  (u**3*(u-2)*(u+1)**2,11,3)):
        Z=radical(A); R=1+u+2*u*u
        phi=Z*R/A; q=T-s
        direct=-jac(A*t**s,phi*t**q,u,t)/t**(T-1)
        op=s*Z*sp.diff(R,u)+(s*sp.diff(Z,u)-T*Z*sp.diff(A,u)/A)*R
        eq(direct,op,f'radical operator from direct bracket, degA={sp.degree(A,u)}')
    # H5's primitive completion root has degree 2 and polynomial coefficient B.
    B=u*(u-1)**5
    check(gcd(12,gcd(6,30))==6,'H5 effective denominator is six, not two')
    for k in (-3,-1,0,1,2,7,9):
        eq(jac(B**6*t**12,B**k*t**(2*k),u,t),0,
           f'full effective-root kernel k={k} retained')
    for m in (2,5):
        for a,b,D,M in ((3,2,9,1-u**3),(2,1,5,u-u**3),(3,1,6,1-u**3)):
            s=m*D; T=2*a+b; A=M**m; Z=radical(A)
            J=sp.Rational(T*sp.degree(A,u),s)-sp.degree(Z,u)
            if J.is_integer and J>=0:
                check(J==0,'d=4 only possible degree is the zero resonance')
                op=sp.cancel(s*sp.diff(Z,u)-T*Z*sp.diff(A,u)/A)
                eq(op,0,f'd=4 ({a},{b}) resonance maps constants to zero, m={m}')
            else:
                check(J<0 or not J.is_integer,
                      f'd=4 ({a},{b}) nonzero source excluded by degree, m={m}')
            # Independent extraction of face and transported source at (5,7).
            if m==5:
                Aroot=-r*w**3-w*w+(r**3 if (a,b)==(3,2) else
                                    r*r*w if (a,b)==(2,1) else r*r)
                fs=sp.Poly(sp.expand((Aroot**m+r).subs({r:t**a,w:t**b*u},simultaneous=True)),t)
                eq(fs.nth(m*D),M**m,'(5,7) actual F leading face '+str((a,b)))
                src=(-sp.Integer(a)*(t**(2*a+b-1)+u*t**(a+2*b-1)))
                eq(sp.Poly(src,t).nth(T-1),-a,'(5,7) actual source coefficient '+str((a,b)))
                eq(sp.Poly(src,t).degree(),T-1,'(5,7) actual source degree '+str((a,b)))
    for a,b,D in ((3,2,9),(2,1,5),(3,1,6)):
        m=5; M=-u**3; q=2*a+b-m*D
        phi=(-1)**m*u**(1-3*m)/(5*m)
        eq(m*M**(m-1)*(D*M*sp.diff(phi,u)-q*sp.diff(M,u)*phi),-a,
           f'repeated cubic source survives ({a},{b})')

def auxiliary_checks():
    # a(u) is formed from the original auxiliary xy*f(x^h*y^rho).
    cases=[(4,1,1,0,(u-1)**3,(u-1)*(1-sp.Rational(4,5)*u),5),
           (2,1,3,0,(u-1)**15,-(u-1)*(2*u-3)/9,2)]
    for rho,h,r0,s0,p0,f,m in cases:
        M=u**r0*p0; W=rho*r0-h*s0; T=rho-h
        a=u*f; A=M**m; phi=-a/(m*A)
        eq(W*sp.diff(a,u)-T*sp.diff(M,u)*a/M,-h,
           f'auxiliary equation directly, rho={rho}')
        eq(jac(A*t**(m*W),phi*t**(T-m*W),u,t),-h*t**(T-1),
           f'auxiliary rational source completion, rho={rho}')
        S=sp.cancel(a/radical(A))
        check(sp.denom(S)==1,f'auxiliary divisible by radical, rho={rho}')
        check(sp.degree(S,u)==1,f'auxiliary degree resonance equals one, rho={rho}')
        if rho==2:
            expected=(2*u-3)/(18*u**5*(u-1)**29)
            eq(phi,expected,'H5 first-source rational solution exact')
            check(T-m*W==-11 and T-m*W < -9,
                  'H5 rational source completion lies below allowed G endpoint')
            # Actual first-deficit equation, extracted from the bracket of a
            # dual-number perturbation; no use of a claimed vanishing formula.
            q=T-m*W; s=m*W
            for C in (u**6, -36*u**34+u**7):
                psi=sp.Rational(q,s)*C*phi/A
                first=jac(C*t**(s-T),phi*t**q,u,t)+jac(A*t**s,psi*t**(q-T),u,t)
                eq(first,0,'H5 deficit-T correction for C degree '+str(sp.degree(C,u)))
    lam=sp.symbols('lambda', nonzero=True)
    M=u**3*(u-lam)**15
    a=-u*(u-lam)*(2*u-3*lam)/(9*lam**2)
    eq(6*sp.diff(a,u)-sp.diff(M,u)*a/M,-1,
       'H5 auxiliary identity with symbolic nonzero lambda')
    phi=(2*u-3*lam)/(18*lam**2*u**5*(u-lam)**29)
    eq(jac(M**2*t**12,phi*t**(-11),u,t),-1,
       'H5 rational source solution with symbolic nonzero lambda')
    # Numerical necessary inequality for the squarefree-off-zero corollary.
    for rho,h,r0,s0,k in ((4,1,1,0,3),(5,2,3,1,4),(7,3,4,2,6)):
        W=rho*r0-h*s0; T=rho-h
        j=sp.Rational(T*(r0+k),W)-(1+k)
        check(j<0,f'squarefree-off-zero atlas exclusion {(rho,h,r0,s0,k)}')

@dataclass(frozen=True)
class Jet:
    """Value and first u derivative, both exact Fractions."""
    v: Q=Q(0)
    d: Q=Q(0)
    def __add__(self,other):
        other=asjet(other); return Jet(self.v+other.v,self.d+other.d)
    __radd__=__add__
    def __neg__(self): return Jet(-self.v,-self.d)
    def __sub__(self,other): return self+-asjet(other)
    def __rsub__(self,other): return asjet(other)+-self
    def __mul__(self,other):
        other=asjet(other); return Jet(self.v*other.v,self.d*other.v+self.v*other.d)
    __rmul__=__mul__
    def __truediv__(self,other):
        other=asjet(other)
        if not other.v: raise ZeroDivisionError('zero jet leading coefficient')
        return Jet(self.v/other.v,(self.d*other.v-self.v*other.d)/other.v**2)
    def __pow__(self,n):
        if n==0:return Jet(Q(1))
        if n<0:return Jet(Q(1))/(self**(-n))
        return Jet(self.v**n,n*self.v**(n-1)*self.d)

def asjet(a): return a if isinstance(a,Jet) else Jet(Q(a))

def mul_series(a,b,L):
    out=[Jet() for _ in range(L+1)]
    for i,c in enumerate(a):
        if not c.v and not c.d:continue
        for j,d in enumerate(b[:L+1-i]):out[i+j]=out[i+j]+c*d
    return out

def power_recur(U,q,L):
    out=[Jet(Q(1))]
    for k in range(1,L+1):
        out.append(sum((U[i]*out[k-i]*((q+1)*i-k)
                        for i in range(1,min(k,len(U)-1)+1)),Jet())/k)
    return out

def power_binomial(U,q,L):
    V=list(U[:L+1])+[Jet()]*(L+1-len(U[:L+1])); V[0]=Jet()
    term=[Jet(Q(1))]+[Jet()]*L; out=[Jet() for _ in range(L+1)]; b=Q(1)
    for k in range(L+1):
        for i,c in enumerate(term):out[i]=out[i]+c*b
        term=mul_series(term,V,L); b=b*(q-k)/(k+1)
    return out

def u3_source_dictionary_checks():
    lam=sp.symbols('lambda', nonzero=True)
    B=u*(u-lam)**5
    N=2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    # Reconstruct from the primitive and differentiate, rather than using
    # the note's source operator to manufacture a vanishing coefficient.
    phi=sp.cancel(N/(12*B**6))
    eq(sp.diff(N,u)-sp.diff(B,u)*N/(2*B),1,'U3 defining primitive identity')
    eq(jac(B**6*t**12,phi*t**-11,u,t),-1,'U3 sourced coefficient from full bracket')
    eq(-phi,-(2*u-3*lam)/(18*lam**2*u**5*(u-lam)**29),
       'U3 equation (5): sign of S coefficient is minus remainder')
    eq(sp.cancel(u**5*phi).subs(u,0),1/(6*lam**30),
       'U3 source has exact order-five pole and coefficient at zero')
    eq(sp.cancel((u-lam)**29*phi).subs(u,lam),-1/(18*lam**6),
       'U3 source has exact order-twenty-nine pole and coefficient at lambda')
    num,den=sp.fraction(phi)
    check(sp.degree(num,u)-sp.degree(den,u)==-33,'U3 source degree at infinity is -33')


def h5_residual_check(repair_order=False, boundary=None):
    source={}
    def add(a,b,c):source[(a,b)]=source.get((a,b),0)+c
    for k in range(31):add(6+k,2*k,comb(30,k)*(-1)**(30-k))
    polar=[0]*19
    for i in range(13):
        for j in range(7):polar[i+j]+=comb(12,i)*(-1)**(12-i)*comb(6,j)*(-4)**(6-j)
    for k,c in enumerate(polar):add(2*k,6+3*k,c)
    add(36,60,-1)
    if repair_order:
        # Original monomials for the replacement coefficient at row v^11.
        # Its leading polar coefficient is unchanged, so BOTH faces survive.
        add(34,57,36)
        for k in range(17):
            a=18+k
            add(a,2*a-11,-36*comb(16,k)*(-1)**(16-k))
    if boundary is not None:
        # Set the first local face to z^8(z-9)^4 or z^10(z-18)^2.
        # Both have f_11=-36*u^8*(u-1)^26, and preserve every face mark.
        face=sp.Poly(u**boundary*(u-(9 if boundary==8 else 18))**(12-boundary),u)
        for j in range(5,12):
            degree=12+2*j; low=(j+1)//2; order=4*j-18
            lead=source[(degree,2*degree-j)]
            target=face.nth(j); D=degree-low-order
            coeff=sp.Poly(u**low*(u-1)**order*(lead*u**D+target-lead),u)
            add(degree,2*degree-j,-lead)
            for (i,),c in coeff.terms():add(i,2*i-j,int(c))
    source={ab:c for ab,c in source.items() if c}
    f11=sum(c*u**a for (a,b),c in source.items() if 2*a-b==11)
    if boundary is not None:
        eq(f11,-36*u**8*(u-1)**26,'new H9 boundary fixture: f_11 order twenty-six')
        local_face=0
        for j in range(5,13):
            coefficient=sum(c*u**a for (a,b),c in source.items() if 2*a-b==j)
            order=4*j-18
            quotient=sp.cancel(coefficient/(u-1)**order)
            check(sp.denom(quotient)==1,f'new H9 fixture f_{j}: entire local cone cut')
            local_face+=quotient.subs(u,1)*v**j
        target=v**boundary*(v-(9 if boundary==8 else 18))**(12-boundary)
        eq(local_face,target,'new H9 fixture: surviving repeated boundary face '+str(boundary))
    elif repair_order:
        eq(f11,-36*u**18*(u-1)**16,'U3-cut fixture: f_11 from original source')
        eq(sp.cancel(f11/(u-1)**16).subs(u,1),-36,
           'U3-cut fixture: order exactly sixteen, not the excluded unit-b stratum')
    else:
        eq(f11.subs(u,1),-36,'raw H5 fixture deliberately fails the U3 divisibility cut')
    print('INFO H5 fixture:', ('H9-boundary-'+str(boundary)) if boundary is not None else ('U3-cut' if repair_order else 'raw'),flush=True)
    check(all(a>=0 and b>=0 and 2*a-b<=12 and 2*b-3*a<=12 for a,b in source),
          'H5 F built from original source: exact supported two-face seed')
    cover={(a,5*a-3*b):c for (a,b),c in source.items()}
    check(min(j for i,j in cover)==-18 and max(j for i,j in cover)==30,
          'H5 cubic cover: compulsory negative row and full row bounds')
    check(all((i+j)%3==0 for i,j in cover),'H5 cubic cover: exact deck character')
    check(max(i for i,j in cover)==36,'H5 literal cover degree is 36, not adapted collapse')
    top={ij:c for ij,c in cover.items() if sum(ij)==36}
    expected={(6+k,30-k):comb(30,k)*(-1)**(30-k) for k in range(31)}
    check(top==expected,'H5 cubic cover: entire prescribed leading face retained')
    check({ij:c for ij,c in cover.items() if ij[1]==-18}=={(0,-18):4096},
          'H5 cubic cover: compulsory pole coefficient from original source')
    expected_polar={(2*k,6+3*k):c for k,c in enumerate(polar) if c}
    actual_polar={ab:c for ab,c in source.items() if 2*ab[1]-3*ab[0]==12}
    check(actual_polar==expected_polar,'H5 entire original opposite face retained')
    check(source[(34,57)]==-36,'H5 first lower slice: prescribed polar coefficient')
    ff={}
    for (a,b),c in source.items():
        j=2*a-b
        ff[j]=ff.get(j,Jet())+Jet(Q(c*2**a),Q(c*a*2**(a-1)) if a else Q(0))
    check(min(ff)==-6 and max(ff)==12,'H5 F has BOTH actual endpoints')
    eq(ff[-6].v,4096,'H5 bottom coefficient e^6 from source derivatives')
    eq(ff[-6].d,0,'H5 bottom coefficient is constant')
    B=Jet(Q(2),Q(11)); e=Jet(Q(-4)); A=B**6
    check(ff[12]==A,'H5 upper face B^6 from source derivatives')
    highU=[ff.get(12-i,Jet())/A for i in range(19)]
    lowU=[ff.get(-6+i,Jet())/(e**6) for i in range(19)]
    allhigh={}; alllow={}
    for k in range(10):
        L=2*k; h=power_recur(highU,Q(k,6),L)
        check(h==power_binomial(highU,Q(k,6),L),f'H5 complete high kernel {k}: independent series oracles')
        allhigh[k]={2*k-i:(B**k)*z for i,z in enumerate(h)}
    for k in range(1,10):
        L=k-1; h=power_recur(lowU,Q(k,6),L)
        check(h==power_binomial(lowU,Q(k,6),L),f'H5 complete negative kernel {k}: independent series oracles')
        alllow[k]={-k+i:(e**k)*z for i,z in enumerate(h)}
    # Every index is retained: deliberately choose nonzero coefficients at
    # all lower high modes and all eight negative endpoint modes.
    gg={}
    for k,P in allhigh.items():
        c=1 if k==9 else (-1)**k*(k+1)
        for j,z in P.items():gg[j]=gg.get(j,Jet())+z*c
    for k,P in alllow.items():
        c=1 if k==9 else k
        for j,z in P.items():gg[j]=gg.get(j,Jet())+z*c
    jj={}
    for i,f in ff.items():
        for j,g in gg.items():jj[i+j-1]=jj.get(i+j-1,Q(0))+j*f.d*g.v-i*f.v*g.d
    check(all(c==0 for j,c in jj.items() if j>=11),'H5 all high rows vanish after full high projections')
    check(all(c==0 for j,c in jj.items() if j< -7),'H5 all low rows vanish after full negative projections')
    residual={j:jj.get(j,Q(0))+(1 if j==0 else 0) for j in range(-7,11)}
    check(len(residual)==18,'H5 delivered middle system: exactly rows -7 through 10')
    bad=[j for j,c in residual.items() if c]
    check(bool(bad),'H5 two-face endpoint control still fails middle residuals')
    print('INFO H5 nonzero residual rows at u=2, kappa=1:',bad,flush=True)
    first=bad[0]; c=residual[first]
    print('INFO H5 first residual row:',first,'; numerator digits:',len(str(abs(c.numerator))),
          '; denominator digits:',len(str(c.denominator)),flush=True)


def endpoint_and_coordinate_controls():
    R0=x*(x*y**4-1)**3
    for addend,bottomD in ((y**4,20),(x*y**8,5)):
        K=sp.expand((R0+addend).subs({x:u*t**4,y:1/t},simultaneous=True))
        bottom=sp.expand(K*t**4).subs(t,0)
        expected=1 if addend==y**4 else u
        eq(bottom,expected,'U1 opposite endpoint from original K input')
        ds=20 if bottom==1 else gcd(20,5)
        check(ds==bottomD,'U1 distinct bottom divisor denominator '+str(bottomD))
    for m in (2,5):
        H=r*(r-w)**3
        check(sp.degree(H**m,r)==4*m,'literal d4 z-degree is 4m')
        shifted=sp.expand(H.subs(w,w+r))
        check(sp.degree(shifted**m,r)==m,'sheared d4 degree is m')
    check(sp.degree(sp.denom(sp.cancel(1/(w+r))),r)>0,'negative row shear is not Laurent in w alone')
    f=(t**3+2)**2; g=(t**3+2)**3
    eq(6*f*sp.diff(g,t)-9*sp.diff(f,t)*g,0,'effective (6,9) no-gap countercontrol')
    check(sp.expand(f)!=t**6,'effective (6,9) control is nonmonomial')


def hostile_controls():
    alpha=sp.symbols('alpha')
    F=r**8+alpha*w; G=r**9+sp.Rational(9,8)*alpha*r*w
    eq(jac(F,G,r,w),-sp.Rational(9,8)*alpha**2*w,'completion control exact nonzero source')
    check(sp.rem(sp.Poly(alpha,u),sp.Poly(1+u,u)).as_expr()!=0,'completion control fails descent divisor')
    for N in (0,2):
        S=w*(1-(-r*w)**(N+1)); F=r**8+alpha*S; G=r**9+sp.Rational(9,8)*alpha*r*S
        target=-sp.Rational(9,8)*alpha**2*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)+(N+2)*r**(2*N+2)*w**(2*N+3))
        eq(jac(F,G,r,w),target,'finite-row control full bracket N='+str(N))
        eq(sp.expand(F).coeff(r,7).coeff(w,1),0,'finite-row control missing top N='+str(N))
    A=r*(r-w)**3-(w-r)**2; B=r*(w-r)+sp.Rational(1,3)
    F=A*A+B
    G=A**5+sp.Rational(5,2)*A**3*B+sp.Rational(15,8)*A*B**2-sp.Rational(5,16)*r*r-sp.Rational(5,24)*A
    eq(jac(F,G,r,w),sp.Rational(5,8)*r*r,'n=5 witness retains complete non-Keller source')
    A=-r*w**3-w*w+r**3
    f=t**5+t**3
    g=t**7+sp.Rational(7,5)*t**5+sp.Rational(7,25)*t**3-sp.Rational(7,125)*t
    eq(jac(f.subs(t,A),g.subs(t,A),r,w),0,'nonconstant-E composition: zero source, not excluded')
    check(sp.degree(f.subs(t,A),r)==15,'composition remains noncollapsed')
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    eq(jac(C,D,x,y),C,'Abhyankar full variable source')
    P=x+y**16; Q0=y+P**2
    eq(jac(P,Q0,x,y),1,'automorphism has Jacobian ONE')
    # Input polynomials, not stored residuals, reproduce both hostile defects.
    H=r**4-3*r**3*w+3*r*r*w*w-3*r*r-r*w**3+6*r*w-w*w+3
    h=r**4-3*r*r+3; f=h*h; g=h**3+r**3
    uu=sp.cancel(sp.diff(f,r)/r); vv=sp.cancel(sp.diff(g,r)/r)
    ac=sp.expand((1-sp.Rational(3,4)*r)*uu-sp.expand(H**2).coeff(w,1))
    bc=sp.expand((1-sp.Rational(3,4)*r)*vv-sp.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r*r+216*r-117)/4
    DD=-sp.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r*r+5169*r-3108)
    def lift1(z):return z*w+z.subs(r,0)*r*w*w
    def lift2(z):return z*w*w+(z.subs(r,0)*r+sp.diff(z,r).subs(r,0)*r*r)*w**3
    F=H**2+lift1(ac)+lift2(E); G=H**3+r**3+lift1(bc)+lift2(DD)
    J=sp.Poly(sp.expand(jac(F,G,r,w)),w)
    eq(J.nth(11),486*r**4,'(32,48) control fails row 11')
    eq(J.nth(2).subs(r,0),-sp.Rational(1683,8),'(32,48) control row 2 defect')
    tau=sp.symbols('tau'); rel=6*tau*tau-5*tau+324
    C=20*r**4-54*r*r+30+tau*uu
    D2=9*(r*r-1)*(6*r*r-11)*h+tau*vv
    F=f+uu*w+C*w*w+((30-36*tau)*r+36*r*r)*w**3
    G=g+vv*w+D2*w*w+((297-162*tau)*r+(162+3*tau)*r*r)*w**3
    J=sp.Poly(sp.expand(jac(F,G,r,w)),w)
    eq(J.nth(5),54*r*r*rel,'extreme control top roots retained')
    eq(J.nth(2).subs(r,0),36*(9*tau-5),'extreme control fails row 2')
    check(sp.gcd(rel,9*tau-5)==1,'extreme control fails at both quadratic roots')


def source_matrix(A, S, T, degree):
    """Oracle: differentiate homogeneous rational PAIRS, then collect rows."""
    Z=radical(A)
    columns=[sp.Poly(sp.cancel(-jac(A*t**S,(Z*u**k/A)*t**(T-S),u,t)
                                   /t**(T-1)),u) for k in range(degree+1)]
    bound=max([0]+[p.degree() for p in columns if not p.is_zero])
    mat=sp.Matrix([[p.nth(j) for p in columns] for j in range(bound+1)])
    rhs=sp.Matrix([1]+[0]*bound)
    return mat,rhs


def local_cone_checks():
    # Direct chart derivative, including angular monomial when p>0.
    for a,b,p in ((1,4,0),(3,8,0),(5,13,0),(1,3,2),(2,7,3)):
        delta=t**(-a); vv=t**b*u
        eq(-vv**p*jac(delta,vv,u,t),
           -a*u**p*t**((p+1)*b-a-1),f'local source transport {(a,b,p)}')
    # Form F from local coefficient monomials, then extract its actual face.
    for S,e,p,a,b,C in ((12,30,0,1,5,u**6),
                       (20,15,2,1,3,u**16),
                       (10,20,1,1,6,u**7)):
        n=sp.degree(C,u); nu=b*n-(b*S-a*e)
        check(nu>=0 and nu%a==0,'local face has a regular coefficient')
        # Here a=1; construct in original delta,v before substituting.
        raw=(x**e*v**S+x**(nu//a)*v**n+x**(e+1)/v)
        lifted=sp.expand(raw.subs({x:t**(-a),v:t**b*u},simultaneous=True))
        power=b*S-a*e
        # Avoid a limiting oracle: collect finite Laurent monomials directly.
        face=sum(term/t**power for term in lifted.as_ordered_terms()
                 if term.as_powers_dict().get(t,0)==power)
        eq(face,u**S+C,f'exposed face reconstructed at S={S}, p={p}')
        rad_degree=sp.degree(radical(face),u)
        T=(p+1)*b-a
        idx=sp.Rational(T*S,power)-p
        check(idx<2<=rad_degree,f'universal cone excludes exposed face S={S}, p={p}')
    # Generalized angular-source operator, built independently by bracketing.
    for A,S,T,p in ((u**10*(u-2)**2,18,3,0),
                    (u**8*(u-1)**4,15,7,2),
                    (u**4*(u*u+1)**2,12,8,3)):
        Z=radical(A); R=1+2*u+u*u
        phi=Z*u**p*R/A
        direct=sp.cancel(-jac(A*t**S,phi*t**(T-S),u,t)/(u**p*t**(T-1)))
        expect=S*Z*sp.diff(R,u)+(S*sp.diff(Z,u)+p*S*Z/u-T*Z*sp.diff(A,u)/A)*R
        eq(direct,expect,f'angular radical operator from full pair, p={p}')
    # Jet equations on allowed source coefficients; no row dimension inferred
    # from a count. Exact binomial minors have determinant one at lambda=1.
    fcuts=[]
    for i in range(5,12):
        order=4*i-18; low=(i+1)//2; high=12+2*i
        M=sp.Matrix([[sp.binomial(low+j,k) for j in range(order)] for k in range(order)])
        check(order<=high-low and M.det()==1,f'H5 f_{i}: independent order-{order} cut')
        fcuts.append(order)
    check(sum(fcuts)==98,'H5 cuts are 98 independent F-row conditions before other equations')
    check(sum(4*j-27 for j in range(7,18))==231,
          'H5 G row cut orders total 231 before endpoint elimination')


def h5_zero_source_cone_control():
    B=u*(u-1)**5
    polar=t**(-1)*(u*u*t-1)**2*(u*u*t-4)
    R=B**3*t**6+polar**3-u**18*t**6
    F=R**2+1; G=R**3
    eq(jac(F,G,u,t),0,'H5 full two-face composition: exact zero Jacobian')
    coeffs=sp.Poly(sp.expand(t**3*R),t)
    f11=2*coeffs.nth(9)*coeffs.nth(8)
    eq(f11,-36*u**19*(u-1)**15,'H5 zero-source control violates new order-26 cut')
    check(sp.cancel(f11/(u-1)**15).subs(u,1)==-36,
          'H5 zero-source control: nonzero source is essential to local cone theorem')


def h5_slope_checks():
    # Independent oracle: enumerate every possible first edge from an ACTUAL
    # integer support point (i,ord f_i), not the closed formula in the note.
    slopes=set()
    for i in range(1,12):
        for order in range(31):
            beta=Q(30-order,12-i)
            if not Q(5,2)<beta<=4:continue
            a,b=beta.denominator,beta.numerator
            S=12*b-30*a; T=b-a; ell=Q(12*T,S)
            if 2*T>=5*S or ell.denominator!=1:continue
            if a>5 or ell<a+1:continue
            slopes.add((int(ell),beta))
    expected={(2,Q(4)),(4,Q(3)),(6,Q(14,5)),(7,Q(11,4)),(10,Q(8,3)),(16,Q(13,5))}
    check(slopes==expected,'all positive H5 first edges: six candidates from support enumeration')
    for ell,beta in sorted(slopes):
        a,b=beta.denominator,beta.numerator
        S=12*b-30*a
        possible=[i for i in range(1,13) if (b*i-S)%a==0 and b*i>=S]
        check(possible and possible[-1]==12,f'ell={ell}: exact leading exponent lattice retained')
    for ell,A,S,T,d in ((6,u**2*(u**5+1)**2,18,9,0),
                         (7,u**4*(u**4+1)**2,12,7,2)):
        mat,rhs=source_matrix(A,S,T,d)
        check(mat.row_join(rhs).rank()==mat.rank()+1,f'ell={ell}: exact source image excludes whole face')
    # Symbolic nonzero face parameter: identities prove both boundary roots
    # survive as rational completions, not as globally marked solutions.
    eta=sp.symbols('eta',nonzero=True)
    for zero_order in (6,8,10):
        A=u**zero_order*(u-eta)**(12-zero_order); Z=radical(A)
        direct=sp.cancel(-jac(A*t**18,(Z/A)*t**(-15),u,t)/t**2)
        eq(direct,3*(zero_order-6)*eta,f'slope four: zero-root multiplicity {zero_order}')
    for ell,A,S,T,R in (
            (10,u**6*(u**3+eta)**2,6,5,
             -1/(24*eta)+u**3/(4*eta**2)+3*u**6/(8*eta**3)),
            (16,u**2*(u**5+eta)**2,6,8,
             -1/(10*eta)-3*u**5/(10*eta**2)-9*u**10/(50*eta**3))):
        Z=radical(A)
        eq(jac(A*t**S,Z*R/A*t**(T-S),u,t),-t**(T-1),
           f'ell={ell}: complete rational source survivor, symbolic eta')
    retained={beta for ell,beta in slopes if ell not in (6,7)}
    check(retained=={Q(4),Q(3),Q(8,3),Q(13,5)},'H5 remaining slopes above 5/2: exactly four candidates')


def main():
    start=time.monotonic()
    for test in (coordinate_checks,source_operator_checks,auxiliary_checks,
                 u3_source_dictionary_checks,h5_residual_check,
                 lambda: h5_residual_check(repair_order=True),
                 endpoint_and_coordinate_controls,hostile_controls,
                 local_cone_checks,h5_slope_checks,h5_zero_source_cone_control,
                 lambda: h5_residual_check(boundary=8),
                 lambda: h5_residual_check(boundary=10)):
        test()
    elapsed=time.monotonic()-start
    check(elapsed<60,'complete suite below sixty seconds')
    print(f'PASS TOTAL {COUNT}; {elapsed:.3f}s; SymPy {sp.__version__}',flush=True)
    print('SCOPE: exact finite controls of AUTHOR-PROOF lemmas; universal H9 collapse remains OPEN.',flush=True)

if __name__=='__main__':
    try:main()
    except Exception as exc:
        print('FAIL',type(exc).__name__+':',exc,file=sys.stderr,flush=True)
        raise

# R4 appendix: original checker above is retained byte for byte.
# P13 (before execution): the five multiplicity partitions reduce to the
# four source-soluble types in section 8, retaining BOTH quadratic b roots.
# The (1;2,2,1) partition forces a collision. Source completions are not
# marked solutions. Direct bracket and moment oracles must agree.

def r4_face_checks():
    z,b=sp.symbols('z b')
    relation=2*b*b-5*b+5
    def reduced(expr):
        expr=sp.cancel(expr)
        num,den=sp.fraction(expr)
        num=sp.Poly(num,b).rem(sp.Poly(relation,b)).as_expr()
        return sp.cancel(num/den)
    data=[('I',z*(z-1)**5,
           z*(z-1)*(z*z-sp.Rational(7,3)*z+sp.Rational(14,9)),
           -sp.Rational(28,9)),
          ('II',z*(z-1)**4*(z-b),z*(z-1)*(z-b)*(z-(5-b)/3),
           -sp.Rational(5,3)*(b+1)),
          ('III',z*(z-1)**3*(z-3)**2,z*(z-1)*(z-2)*(z-3),-12),
          ('IV',z*(z-1)**3*(z*z-3*z+3),z*(z-1)*(z*z-3*z+3),-6)]
    for name,h,R,k in data:
        # The independent oracle is the original homogeneous bracket, not
        # substitution in the displayed reduced scalar operator.
        defect=jac(h*h*t**6,(R/(h*h))*t**-4,z,t)+k*t
        eq(reduced(defect),0,'R4 '+name+': full source bracket')
        check(sp.degree(h,z)==6 and sp.expand(h).coeff(z,0)==0,
              'R4 '+name+': correct leading degree and distinguished zero')
        derivative0=sp.diff(h,z).subs(z,0)
        check(sp.gcd(sp.Poly(derivative0,b),sp.Poly(relation,b)).degree()==0,
              'R4 '+name+': distinguished root is simple in every b stratum')
        disc=sp.discriminant(R,z)
        check(sp.gcd(sp.Poly(sp.fraction(sp.cancel(disc))[0],b),
                     sp.Poly(relation,b)).degree()==0,
              'R4 '+name+': all four R roots distinct')
        h5=sp.expand(h).coeff(z,5)
        check(sp.gcd(sp.Poly(h5,b),sp.Poly(relation,b)).degree()==0,
              'R4 '+name+': h5 nonzero, no order-28 survivor')
        check(sp.gcd(sp.Poly(k,b),sp.Poly(relation,b)).degree()==0,
              'R4 '+name+': source nonzero on entire parameter scheme')
        # Partial fractions at infinity reconstructed by formal inversion.
        H=sp.Poly(R,z)
        unit=sum(H.nth(4-i)*t**i for i in range(5))
        inverse=sp.series(1/unit,t,0,5).removeO()
        lhs=sp.cancel(6*sp.diff(R,z)/R-4*sp.diff(h,z)/h)
        eq(reduced(lhs-k/R),0,'R4 '+name+': independent logarithmic identity')
        eq(sp.expand(inverse).coeff(t,0),1,'R4 '+name+': monic infinity normalization')
    # Enumerate all partitions including unused source-numerator roots.
    parts={(a,bb,c) for a in range(6) for bb in range(a+1)
           for c in range(bb+1) if a+bb+c==5}
    check(parts=={(5,0,0),(4,1,0),(3,2,0),(3,1,1),(2,2,1)},
          'R4 all multiplicity partitions, including zero multiplicities')
    a,d=sp.symbols('a d')
    eq((-2*a*a-2*b*b+2*d*d).subs(d,a+b),4*a*b,
       'R4 excluded partition: independent second moment forces collision')
    # Degree-four moment equations independently recover the table parameters.
    eq(sp.expand((-10+2*b*b+6*d*d).subs(d,(5-b)/3)),
       sp.Rational(4,3)*relation,'R4 type II: both roots from moment equation')
    eq(sp.expand((-6-2*b*b+6*d*d).subs(b,3*d-3)),
       -12*(d-1)*(d-2),'R4 type III: collision and surviving root separated')
    check(sp.discriminant(relation,b)==-15,'R4 two distinct complex type-II roots retained')
    # Uniform Theorem 4, not just N=4: manufacture weights by source residues
    # at arbitrary distinct roots; the Vandermonde identities follow exactly.
    for roots in ((0,1),(0,1,3),(0,1,3,7),(0,1,3,7,11)):
        V=sp.prod(z-c for c in roots)
        weights=[1/sp.diff(V,z).subs(z,c) for c in roots]
        for j in range(len(roots)):
            eq(sum(ww*c**j for ww,c in zip(weights,roots)),
               1 if j==len(roots)-1 else 0,
               f'R4 source-residue moment oracle N={len(roots)}, j={j}')

if __name__=='__main__':
    r4_face_checks()
    check(time.process_time()<55,'R4 cumulative CPU below fifty-five seconds')
    print(f'PASS R4 CUMULATIVE {COUNT}; CPU {time.process_time():.3f}s',flush=True)

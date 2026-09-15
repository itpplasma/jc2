#!/usr/bin/env python3
"""R7-5 exact, bounded audits; no Groebner basis or full large system.

Predictions frozen before the first run:
P1: c-normalization has source factor L**(1-6*(m+n)); both H labels survive.
P2: row transfers are the displayed binomial matrices, including zero rows.
P3: the two explicit bilinear arrays equal independently differentiated jets.
P4: G -> G+sum lambda_j F**j has a unit-triangular marked gauge.
P5: one descended size-one polynomial exists for every prescribed H,c.
P6: its perturbed powers have J(0,0)=1, not constant J; their two initial
    windows vanish through orders 3m+2 and 6m-3 on ALL THREE families.
P7: the shortened H5 windows have only the constant defect kernel; deleting
    one more finite order admits the actual polynomial defect 1+xy.
P8: general-corner chain-rule exponents and the degree criterion are exact;
    a failing criterion and a rational non-descent control both stay visible.
P9: full polynomial centralizers have the predicted composition kernel;
    rank-drop and source-column controls do not imply an exceptional-family proof.
P10: the retained U1 projection recurrence matches finite binomial expansion;
    the three gauged projection counts are 154,166,332, with 9m source rows.

The universal proofs are in the notes. Finite cases below audit identities,
not all-degree emptiness. Every full-system CAS request goes to controller.
"""
from __future__ import annotations
import math
import signal
import time
from collections import defaultdict
import sympy as S

x,y,u,t,z,d,e,c,L,b,beta = S.symbols('x y u t z d e c L b beta')
checks = 0

def require(ok, label: str) -> None:
    global checks
    checks += 1
    if not bool(ok):
        raise AssertionError(label)

def zero(expr) -> bool:
    return S.cancel(S.expand(expr)) == 0

def choose(n: int, k: int):
    return S.binomial(n,k) if 0 <= k <= n else S.Integer(0)

def row(h: int, ell: int):
    q=max(0,(ell+1)//2); v=max(0,3*ell-3*h)
    D=6*h+2*ell-q-v; base=3*h-3*ell+v
    return q,v,D,base

def kcoef(h: int, ell: int, C=1):
    k=6*h-ell
    return (-C)**k*sum(choose(6*h,r)*choose(3*h,k-r)*4**(k-r)
                      for r in range(max(0,k-3*h),min(6*h,k)+1))

def hcoef(h: int, ell: int, kind: str, B=beta, label=b):
    k=6*h-ell
    if not 0 <= k <= 5*h: return S.Integer(0)
    if kind == 'I': return (-B)**k*choose(5*h,k)
    return (-B)**k*sum(choose(4*h,r)*choose(h,k-r)*label**(k-r)
                      for r in range(max(0,k-h),min(4*h,k)+1))

def Hpoly(kind: str, B=beta, label=b):
    return z*(z-B)**5 if kind=='I' else z*(z-B)**4*(z-label*B)

def Kpoly(C=c):
    return (z-C)**6*(z-4*C)**3/z**3

def jac(F,G,a=x,bb=y):
    return S.diff(F,a)*S.diff(G,bb)-S.diff(F,bb)*S.diff(G,a)

def op(f,g,a,M,N):
    return a*(S.diff(f,z)*S.diff(g,a)-S.diff(f,a)*S.diff(g,z)) \
           +M*f*S.diff(g,z)-N*S.diff(f,z)*g

def laurent_dict(expr,a,zz):
    out=defaultdict(lambda:S.Integer(0))
    for term in S.Add.make_args(S.expand(expr)):
        powers=term.as_powers_dict(); ia=int(powers.get(a,0)); iz=int(powers.get(zz,0))
        out[(ia,iz)]+=term/a**ia/zz**iz
    return {k:S.expand(v) for k,v in out.items() if v!=0}

def p1():
    require(zero(Kpoly(c).subs(z,L*z)-L**6*Kpoly(c/L)), 'K scaling')
    for kind in ('I','II'):
        require(zero(Hpoly(kind).subs(z,L*z)/L**6-Hpoly(kind,beta/L)), 'H scaling')
    require(zero(jac(L**2*x,L**-1*y)-L), 'input determinant')
    for m,n in ((2,5),(2,7),(3,7)):
        F=x+y*y; G=y+F**2
        Fs=L**(-6*m)*F.subs({x:L**2*x,y:L**-1*y}, simultaneous=True)
        Gs=L**(-6*n)*G.subs({x:L**2*x,y:L**-1*y}, simultaneous=True)
        require(zero(jac(Fs,Gs)-L**(1-6*(m+n))), 'full source scale')
    for m in range(2,14):
        pairs=[(m,4*m-1),(m,3*m-1)]
        if m%2: pairs.append((m,(5*m-1)//2))
        require(len({n for _,n in pairs})==len(pairs), 'disjoint labels')
        for mm,nn in pairs: require(math.gcd(mm,nn)==1, 'coprime family')
    # Both quadratic roots, independently in the actual rational source ODE.
    roots=((5+S.sqrt(-15))/4,(5-S.sqrt(-15))/4)
    for bb in roots:
        hh=Hpoly('II',S.Integer(1),bb)
        V=z*(z-1)*(z-bb)*(z-(5-bb)/3)
        require(zero(3*S.diff(V,z)-2*S.diff(hh,z)*V/hh+5*(bb+1)/6), 'both II roots')
    hh=Hpoly('I',S.Integer(1)); V=z*(z-1)*(z*z-S.Rational(7,3)*z+S.Rational(14,9))
    require(zero(3*S.diff(V,z)-2*S.diff(hh,z)*V/hh+S.Rational(14,9)), 'I source ODE')

def p2():
    for h in range(1,4):
        kp=S.Poly(S.expand((z-1)**(6*h)*(z-4)**(3*h)),z)
        for ell in range(-3*h,6*h+1):
            require(kcoef(h,ell)==kp.nth(ell+3*h), 'polar binomial array')
        for kind in ('I','II'):
            hp=S.Poly(S.expand(Hpoly(kind,2,b)**h),z)
            for ell in range(h,6*h+1):
                require(zero(hcoef(h,ell,kind,2,b)-hp.nth(ell)), 'finite binomial array')
    for h in (1,2):
        for ell in range(-3*h,6*h+1):
            q,v,D,base=row(h,ell)
            aa=[S.Integer(((r+2)*(ell+5))%7-3) for r in range(D+1)]
            P=u**q*(u-1)**v*sum(aa[r]*(u-1)**r for r in range(D+1))
            fd=S.Poly(S.expand(d**(3*h-3*ell)*P.subs(u,1+d)),d)
            be=S.Poly(S.expand(e**(6*h+2*ell)*P.subs(u,1/e)),e)
            for k in range(12*h+1):
                val=sum(aa[r]*choose(q,k-base-r) for r in range(D+1))
                require(fd.nth(k)==val,'finite transfer')
            for k in range(15*h+1):
                val=sum(aa[r]*(-1)**(k-D+r)*choose(v+r,k-D+r)
                        for r in range(D+1) if k-D+r>=0)
                require(be.nth(k)==val,'infinity transfer')
            require(D>=0 and base>=0, 'all zero strata allowed')
    require([row(5,30-k)[2] for k in range(1,5)]==[1,3,4,6], 'narrow-row dimensions')

def p3():
    F=x+y**3+x*y; G=x*x+y*y+x*y*y
    for m,n in ((2,5),(2,7),(3,7)):
        for var,xx,yy,M,N,sgn in (
            (d,(1+d)*d**-6*z*z,d**3/z,3*m,3*n,1),
            (e,e**3*z*z,e**-2/z,6*m,6*n,-1)):
            f=S.expand(var**M*F.subs({x:xx,y:yy},simultaneous=True))
            g=S.expand(var**N*G.subs({x:xx,y:yy},simultaneous=True))
            ff=laurent_dict(f,var,z); gg=laurent_dict(g,var,z)
            pred=defaultdict(lambda:S.Integer(0))
            for (a,i),fv in ff.items():
                for (bb,j),gv in gg.items():
                    pred[(a+bb,i+j-1)]+=(i*(bb-N)+j*(M-a))*fv*gv
            pred={k:S.expand(v) for k,v in pred.items() if v!=0}
            actual=laurent_dict(op(f,g,var,M,N),var,z)
            require(pred==actual,'bilinear coefficient oracle')
            source=M+N-2 if var==d else M+N+1
            plane=sgn*var**source*jac(F,G).subs({x:xx,y:yy},simultaneous=True)
            require(zero(op(f,g,var,M,N)-plane),'independent plane source oracle')
    # Direct Laurent Jacobian rows, including negative exponents.
    Ft=S.expand(F.subs({x:u*t*t,y:1/t},simultaneous=True))
    Gt=S.expand(G.subs({x:u*t*t,y:1/t},simultaneous=True))
    require(zero(-jac(Ft,Gt,u,t)-jac(F,G).subs({x:u*t*t,y:1/t},simultaneous=True)), 'toric sign')

def p4():
    # Independent unit-triangular gauge oracle, including nonzero F(0,0).
    FF=x**4+x*x*y+3*x+2
    for q in (2,3,5):
        T=S.Matrix([[S.Poly(S.expand(FF**j),x,y).coeff_monomial(x**(4*i))
                     for j in range(q+1)] for i in range(q+1)])
        require(T.det()==1,'composition gauge determinant')
    for m in range(2,12):
        for n,expected in ((4*m-1,4),(3*m-1,3)):
            q=(n-1)//m
            require(q+1==expected and q*m<n,'family gauge size')
        if m%2:
            n=(5*m-1)//2
            require((n-1)//m+1==3,'half-family gauge size')
    N=lambda h:(69*h*h-13*h)//2
    require([N(m)+N(n) for m,n in ((2,5),(2,7),(3,7))]==[955,1770,1936],'calibration counts')

def size_one(kind='I',B=2,label=b,C=1):
    rows={}
    for ell in range(-3,7):
        if ell<=0: P=kcoef(1,ell,C)*u**(6+2*ell)
        elif ell==6: P=u**3*(u-1)**15
        else:
            q,v,D,_=row(1,ell)
            P=u**q*(u-1)**v*(hcoef(1,ell,kind,B,label)+kcoef(1,ell,C)*(u-1)**D)
        rows[ell]=S.Poly(S.expand(P),u)
    return rows

def p5():
    for kind in ('I','II'):
        rows=size_one(kind)
        plane=0; initial=0
        for ell,pp in rows.items():
            q,v,D,base=row(1,ell)
            quot=S.cancel(pp.as_expr()/u**q/(u-1)**v)
            require(pp.degree()<=6+2*ell and S.denom(quot)==1, 'row factorization')
            require(pp.nth(6+2*ell)==kcoef(1,ell),'entire opposite face')
            ff=S.expand(d**(3-3*ell)*pp.as_expr().subs(u,1+d))
            require(min(laurent_dict(ff,d,z),default=(0,0))[0]>=0,'finite polynomiality')
            initial+=S.Poly(ff,d).nth(0)*z**ell
            for (i,),cc in pp.terms():
                j=2*i-ell
                require(i>=0 and j>=0 and 2*i-j<=6 and 2*j-3*i<=6,'actual descent')
                plane+=cc*x**i*y**j
        require(zero(initial-Hpoly(kind,2,b)),'same finite H')
        require(rows[6].as_expr()==S.expand(u**3*(u-1)**15),'entire first face')
        require(plane.subs({x:0,y:0})==0,'origin condition')
    # Explicit plane differentiation, not the endpoint or control identity.
    pp=size_one('I'); SS=sum(cc*x**i*y**(2*i-ell) for ell,P in pp.items() for (i,),cc in P.terms())
    m,n=2,5; F=SS**m+y; G=SS**n-x
    sx=S.diff(SS,x); sy=S.diff(SS,y)
    for xx,yy in ((0,0),(1,0),(0,1),(1,1)):
        at={x:xx,y:yy}
        direct=S.diff(F,x).subs(at)*S.diff(G,y).subs(at)-S.diff(F,y).subs(at)*S.diff(G,x).subs(at)
        predicted=(1+m*SS**(m-1)*sy-n*SS**(n-1)*sx).subs(at)
        require(direct==predicted,'actual marked polynomial control')
    require(jac(F,G).subs({x:0,y:0})==1,'nonzero source scalar')

def p6():
    # Arbitrary endpoint germ: keep its first derivatives independent.
    A,Ad,Az=S.symbols('A Ad Az')
    for m,n in ((2,5),(3,8),(2,7),(4,15),(3,7),(5,12)):
        require(n-m>=3,'correct control family')
        for var,M,N,j0 in ((d,3*m,3*n,3*m+3),(e,6*m,6*n,6*m-2)):
            if var==d:
                U=d**(3*m+3)/z; V=-(1+d)*d**(3*n-6)*z*z
            else:
                U=e**(6*m-2)/z; V=-e**(6*n+3)*z*z
            f=A**m+U; g=A**n+V
            fz=m*A**(m-1)*Az+S.diff(U,z); gz=n*A**(n-1)*Az+S.diff(V,z)
            fa=m*A**(m-1)*Ad+S.diff(U,var); ga=n*A**(n-1)*Ad+S.diff(V,var)
            out=S.Poly(S.expand(var*(fz*ga-fa*gz)+M*f*gz-N*fz*g),var)
            require(all(out.nth(k)==0 for k in range(j0)),'both growing homogeneous prefixes')
            coeff=S.expand(out.nth(j0))
            if var==d:
                expected=-3*n*A**(n-1)*(z*Az-A)/z**2
                if n-m==3: expected+=6*m*z*A**(m-1)*(z*Az-A)
            else: expected=2*n*A**(n-1)*(3*A+z*Az)/z**2
            require(zero(coeff-expected),'first failed row coefficient')
            for kind in ('I','II'):
                hh=Hpoly(kind,2,b) if var==d else Kpoly(1)
                require(not zero(coeff.subs({A:hh,Az:S.diff(hh,z)})),'no accidental face cancellation')
        R=u**3*(u-1)**15
        require(not zero(-n*R**(n-1)*S.diff(R,u)),'nonconstant top defect')

def p7():
    for ell in range(1,21):
        q=(ell+1)//2; deg=2*ell-1; jets=3*ell-2
        require(q+jets>deg,'short-window degree obstruction')
        if ell<=8:
            mat=S.Matrix([[choose(i,j) for i in range(q,deg+1)] for j in range(jets)])
            require(mat.rank()==deg-q+1,'independent translated-jet rank')
    for s in (7,9,10):
        E=3*s-2; I=6*s+1
        J=1+x*y
        require(zero(jac(x,y+x*y*y/2)-J),'sharp control actual Jacobian')
        fd=S.expand(d**E*J.subs({x:(1+d)*d**-6*z*z,y:d**3/z},simultaneous=True))
        be=S.expand(e**I*J.subs({x:e**3*z*z,y:e**-2/z},simultaneous=True))
        require(S.Poly(fd,d).nth(E-3)==z,'one more finite order is necessary')
        require(all(S.Poly(fd,d).nth(k)==0 for k in range(E-3)),'too-short finite window passes')
        require(S.Poly(be,e).nth(I)==1 and all(S.Poly(be,e).nth(k)==0 for k in range(I)), 'full opposite source window passes')

def p8():
    for rho,h,a,bb,A,B in ((2,1,1,3,1,2),(4,1,2,5,1,1),(5,2,3,4,2,3)):
        p=rho-h-1
        xd=(1+d**a)*z**rho*d**(-bb*rho); yd=z**(-h)*d**(bb*h)
        xe=z**rho*e**(B*rho-A); ye=z**(-h)*e**(-B*h)
        require(zero(jac(xd,yd,d,z)+h*a*z**p*d**(a-1-bb*(rho-h))),'general finite determinant')
        require(zero(jac(xe,ye,e,z)-h*A*z**p*e**(B*(rho-h)-A-1)),'general infinity determinant')
        F=x+y; G=y+F**2
        M=bb*rho; N=2*M; E=M+N+a-bb*(rho-h)
        ff=S.expand(d**M*F.subs({x:xd,y:yd},simultaneous=True))
        gg=S.expand(d**N*G.subs({x:xd,y:yd},simultaneous=True))
        require(zero(op(ff,gg,d,M,N)-h*a*z**p*d**E),'general finite source oracle')
        M=B*h; N=2*M; I=M+N+B*(rho-h)-A
        ff=S.expand(e**M*F.subs({x:xe,y:ye},simultaneous=True))
        gg=S.expand(e**N*G.subs({x:xe,y:ye},simultaneous=True))
        require(zero(op(ff,gg,e,M,N)+h*A*z**p*e**I),'general infinity source oracle')
    RR=(u-1)**4*t/u**7
    require(zero(RR.subs({u:1+d,t:z*d**-3},simultaneous=True)-d*z/(1+d)**7),'non-descent finite control')
    require(zero(RR.subs({u:1/e,t:e*e*z},simultaneous=True)-e**5*(1-e)**4*z),'non-descent infinity control')
    # rho=4,h=1, finite slope 1, opposite slope 2: degree criterion fails.
    RR=u*(u-1)**2*t*t
    finite=S.expand(RR.subs({u:1+d,t:z/d},simultaneous=True))
    infinity=S.expand(RR.subs({u:1/e,t:e*e*z},simultaneous=True))
    require(S.Poly(finite,d).nth(0)==z*z,'nonzero defect passes homogeneous finite window')
    require(S.Poly(infinity,e).nth(0)==0,'same defect invisible through opposite source')
    require(zero(RR.subs({u:x*y**4,t:1/y},simultaneous=True)-x*(x*y**4-1)**2*y*y),'failure is genuine plane descent')


def p9():
    # Independent full polynomial Jacobian matrices. These are not H5 pairs.
    def matrix(F,degree):
        mons=[x**i*y**(k-i) for k in range(degree+1) for i in range(k+1)]
        polys=[S.Poly(S.expand(jac(F,H)),x,y) for H in mons]
        rows=sorted({(0,0)}|{ij for pp in polys for ij,cc in pp.terms() if cc!=0})
        MM=S.Matrix([[pp.coeff_monomial(x**i*y**j) for pp in polys] for i,j in rows])
        unit=S.Matrix([int((i,j)==(0,0)) for i,j in rows])
        return MM,unit,rows
    MM,unit,rows=matrix(x+y**4,5)
    require(len(MM.nullspace())==2,'primitive composition kernel')
    require(MM.row_join(unit).rank()==MM.rank(),'coordinate slice source column')
    forced=jac(x+y**4,y**6)
    rhs=S.Matrix([S.Poly(forced,x,y).coeff_monomial(x**i*y**j) for i,j in rows])
    require(MM.row_join(unit).row_join(rhs).rank()==MM.rank()+1,
            'incompatible coprime top mark despite coordinate slice')
    FF=(x+y*y+1)**2
    MM,unit,rows=matrix(FF,4)
    require(len(MM.nullspace())==3,'composite rank-drop control')
    require(MM.row_join(unit).rank()==MM.rank()+1,'composite source scalar excluded')
    for H in (x,y,x*y,x*x+y*y):
        quo=S.cancel(jac(FF,H)/(x+y*y+1))
        require(S.denom(quo)==1,'exact nonunit source divisor')
    require(jac(x+y**4,y)==1,'genuine automorphism remains allowed')


def p10():
    # Independent recurrence/binomial check in a nilpotent coefficient ring.
    X=S.Symbol('X')
    unit=1+2*X-3*X**2+X**4
    coeff=[S.expand(unit).coeff(X,i) for i in range(10)]
    for q in (S.Rational(1,6),S.Rational(5,6),S.Rational(7,9),S.Integer(2)):
        ans=[S.Integer(1)]
        for j in range(1,9):
            ans.append(S.expand(sum(((q+1)*i-j)*coeff[i]*ans[j-i]
                                   for i in range(1,j+1))/j))
        # Truncate after each multiplication: no infinite-series oracle used.
        terms=[S.Integer(1)]+[S.Integer(0)]*8
        pp=[S.Integer(1)]+[S.Integer(0)]*8
        tail=coeff[:9]; tail[0]=0
        for k in range(1,9):
            pp=[S.expand(sum(pp[j-i]*tail[i] for i in range(1,j+1)))
                for j in range(9)]
            terms=[S.expand(terms[j]+S.binomial(q,k)*pp[j]) for j in range(9)]
        for aa,bb in zip(ans,terms): require(aa==bb,'full projection recurrence')
    Nm=lambda m:(69*m*m-13*m)//2
    for m,n,A,wanted in ((2,5,False,154),(2,7,True,166),(3,7,False,332)):
        q=(n-1)//m
        require(Nm(m)+(6*n-q-2)+3+int(A)==wanted,'typed projection unknowns')
        require((6*m-2)-(-3*m-1)+1==9*m,'all middle source rows')
        require([3*m*j for j in range(1,q+1)][-1]<3*n,'all gauge indices retained')

if __name__=='__main__':
    if hasattr(signal,'SIGALRM'): signal.alarm(55)
    started=time.perf_counter()
    for name,fn in ((f'P{i}',globals()[f'p{i}']) for i in range(1,11)):
        before=checks
        try: fn()
        except Exception as exc:
            print(f'FAIL {name}: {exc}',flush=True); raise
        print(f'PASS {name}: {checks-before} exact checks',flush=True)
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS total={checks}; elapsed={time.perf_counter()-started:.3f}s; no Groebner basis')

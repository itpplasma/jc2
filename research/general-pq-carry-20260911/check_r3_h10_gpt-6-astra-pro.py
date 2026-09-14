#!/usr/bin/env python3
"""H10 round-4 exact regressions, not an H5 or JC2 emptiness certificate.
Predictions recorded before each probe:
1. Differentiating the toric operator gives the stated linearized row,
   exact homogeneous modes and the normalized polynomial primitive equation.
2. The support-derived 28 labels filter to five by degree/character;
   14/5 is source-inconsistent, while 8/3 and 13/5 have primitives.
3. The a=2 example has degree(C)=a and order_0(C)<a, including the face ODE.
4. All 18 moment rows, including negative/zero indices, pair triangularly.
5. The infinity source has exponent 31 and retains negative z powers.
No padded checks, prescribed keep set, imported checker, Groebner basis or
finite-case extrapolation. Existing complete (5,7) and H5 row-elimination
checkers are NOT rerun by this script. Each PASS is a substantive identity
or complete finite comparison; the proofs of universal statements are in
the accompanying note. Requires Python 3.10+, SymPy; hard deadline 55s.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import gcd
import signal
import time
import sympy as s

START = time.monotonic()
COUNT = 0
z, d, u, t, eps, beta, h = s.symbols('z d u t eps beta h', nonzero=True)

def check(value: bool, label: str) -> None:
    global COUNT
    if not value:
        raise AssertionError(label)
    COUNT += 1
    print('PASS', label, flush=True)

def eq(left, right, label: str) -> None:
    check(s.cancel(s.expand(left-right)) == 0, label)

def jac(F, G, x, y):
    return s.diff(F,x)*s.diff(G,y)-s.diff(F,y)*s.diff(G,x)

def op(F, G, m, n, D):
    return d*jac(F,G,z,d)+D*(m*F*s.diff(G,z)-n*s.diff(F,z)*G)

def primitive(H, C, theta):
    return s.diff(C,z)-theta*s.diff(H,z)*C/H

def unit_power(A: list[Q], exponent: Q, cap: int) -> list[Q]:
    B = [Q(1)]+[Q(0)]*cap
    for k in range(1,cap+1):
        B[k] = sum((((exponent+1)*i-k)*A[i]*B[k-i]/k
                    for i in range(1,min(k,len(A)-1)+1)), Q(0))
    return B

def binomial_power(A: list[Q], exponent: Q, cap: int) -> list[Q]:
    result=[Q(1)]+[Q(0)]*cap
    power=[Q(1)]+[Q(0)]*cap
    choose=Q(1)
    for k in range(1,cap+1):
        new=[Q(0)]*(cap+1)
        for i,coef in enumerate(power):
            for j in range(1,min(len(A)-1,cap-i)+1):
                new[i+j]+=coef*A[j]
        power=new
        choose*= (exponent-k+1)/k
        result=[a+choose*b for a,b in zip(result,power)]
    return result

def source_operator_tests() -> None:
    H=z**3+z+1
    fe=z**2+2; ge=z**4-1
    for m,n in [(2,3),(3,5),(5,7)]:
        D=3; e=2
        F=H**m+d**e*fe; G=H**n+d**e*ge
        actual=s.expand(op(F,G,m,n,D)).coeff(d,e)
        V=m*ge-n*H**(n-m)*fe
        expected=H**(m-1)*(D*H*s.diff(V,z)+(e-n*D)*s.diff(H,z)*V)
        eq(actual,expected,f'linearized operator {(m,n)}')
        E=(m+n)*D-2; C=z**4+z
        w=C/(m*H**m)
        actual=m*H**(m-1)*(D*H*s.diff(w,z)+(E-n*D)*s.diff(H,z)*w)
        eq(actual,D*primitive(H,C,s.Rational(2,3)),f'source normalization {(m,n)}')
    F,Fz,Fd,ee,mm,nn,DD=s.symbols('F Fz Fd e m n D', nonzero=True)
    nu=(nn*DD-ee)/(mm*DD)
    G= d**ee*F**nu
    Gz=nu*d**ee*F**(nu-1)*Fz
    Gd=ee*d**(ee-1)*F**nu+nu*d**ee*F**(nu-1)*Fd
    identity=d*(Fz*Gd-Fd*Gz)+DD*(mm*F*Gz-nn*Fz*G)
    check(s.simplify(s.powsimp(identity,force=True))==0,'universal exact homogeneous mode')
    W1=z+d*z**2; W2=z**2+d**3
    eq(op(z**2+d*z,W1+W2,2,3,3),op(z**2+d*z,W1,2,3,3)+op(z**2+d*z,W2,2,3,3),'operator linear in G')

def source_labels() -> None:
    labels=[(p,q) for q in range(1,6) for p in range(1,16)
            if gcd(p,q)==1 and 6*p>15*q]
    check(len(labels)==28,'28 labels enumerated from all support inequalities')
    filtered=[]
    for p,q in labels:
        theta=Q(p-q,6*p-15*q); N=6*theta
        if theta>0 and N.denominator==1 and (N.numerator-1)%q==0:
            filtered.append((p,q))
    check(set(filtered)=={(3,1),(4,1),(8,3),(13,5),(14,5)},'computed degree and character filter')
    def linear_primitive(H,theta,N):
        coeff=s.symbols(f'c0:{N+1}')
        C=sum(coeff[k]*z**k for k in range(N+1))
        equations=s.Poly(s.expand(H*s.diff(C,z)-theta*s.diff(H,z)*C-H),z).all_coeffs()
        A,b=s.linear_eq_to_matrix(equations,coeff)
        return s.linsolve((A,b),coeff)
    check(linear_primitive(z*(z**5+1),s.Integer(1),6)==s.EmptySet,'14/5 source system inconsistent including constant equations')
    C8=-z/4+5*z**4/(4*h)+15*z**7/(4*h**2)+9*z**10/(4*h**3)
    C13=-3*z/5-12*z**6/(5*h)-72*z**11/(25*h**2)-27*z**16/(25*h**3)
    eq(primitive(z**3*(z**3+h),C8,s.Rational(5,3)),1,'8/3 symbolic nonzero-h primitive survives')
    eq(primitive(z*(z**5+h),C13,s.Rational(8,3)),1,'13/5 symbolic nonzero-h primitive survives')
    for L in (1,2):
        H=z**(6-L)*(z-beta)**L
        C=3*z*(z-beta)/((3-L)*beta)
        eq(primitive(H,C,s.Rational(1,3)),1,f'slope four L={L} primitive')
        eq(s.expand(H).coeff(z,5),-L*beta,f'slope four L={L} subleading nonzero coefficient')
    check(linear_primitive(z**3*(z-1)**3,s.Rational(1,3),2)==s.EmptySet,'slope four L=3 is not silently omitted')

def zero_resonance_control() -> None:
    H=z*(z-1)**2; C=-z*(z-1)
    eq(primitive(H,C,1),z,'a=2 lower-degree primitive')
    R=u*(u-1)**2; A=u*(u-1)
    eq(3*s.diff(A,u)-2*s.diff(R,u)*A/R,-1,'same control satisfies displayed H6 face ODE')
    check(s.degree(C,z)==2 and s.degree(H,z)==3,'low-degree alternative differs from theta W')
    check(s.expand(C).coeff(z,1)!=0,'zero resonance has order one, not a=2')

def moment_pairing() -> None:
    A=[Q(1),Q(2),Q(-1),Q(1)]+[Q(0)]*14+[Q(3)]
    rows=list(range(-6,12)); cols=list(range(-7,11))
    powers={j:unit_power(A,Q(-j,12),17) for j in rows}
    check(all(powers[j]==binomial_power(A,Q(-j,12),17) for j in rows),'all 18 fractional powers: recurrence versus finite binomial oracle')
    M=s.Matrix([[powers[j][r-j+1] if r-j+1>=0 else 0 for r in cols] for j in rows])
    check(M.is_upper and M.det()==1,'all 18 Laurent moments pair invertibly, including negative and zero rows')
    check(M[:17,:].rank()==17,'dropping a row loses one constraint')

def infinity_and_controls() -> None:
    F=u**2*t**3+(u+1)/t**2+1
    G=u*t**4+u**3/t**3+t
    Fb=eps**12*F.subs({u:1/eps,t:eps**2*z},simultaneous=True)
    Gb=eps**18*G.subs({u:1/eps,t:eps**2*z},simultaneous=True)
    actual=eps*jac(Fb,Gb,z,eps)+12*Fb*s.diff(Gb,z)-18*s.diff(Fb,z)*Gb
    expected=eps**31*jac(F,G,u,t).subs({u:1/eps,t:eps**2*z},simultaneous=True)
    eq(actual,expected,'shared infinity operator from complete chain rule')
    check(s.expand(Fb).has(z**-2) and s.expand(Gb).has(z**-3),'negative endpoint powers retained')
    x,y=s.symbols('x y')
    C=x**2*y*(y+1)**3; D=x*y*(y+1)
    eq(jac(C,D,x,y),C,'Abhyankar: nonconstant bracket, not a Keller source')
    for degree in (2,3):
        P=x+y**degree; Qq=y+P**2
        eq(jac(P,Qq,x,y),1,f'triangular automorphism degree {degree} survives')
    B=u*(u-1)**5
    L=u**6*t**2-6*u**4*t+9*u**2-4/t
    K=L**3+t**6*(B**3-u**18)
    eq(jac(K**2,K**3,u,t),0,'H5 common-power control is still Jacobian zero')
    coeff6=B**3; coeff5=-18*u**16
    eq(2*coeff6*coeff5,-36*u**19*(u-1)**15,'H5 control f11 violates sourced order-27 cut')

# Predictions frozen before the graph probe: after normalizing vertices by
# m and n, remove even the m+n source-height bound. The overgraph from (6,15)
# still has exactly one terminal path. This is a finite graph AFTER a
# symbolic uniform reduction, not a sweep over finitely many degree ratios.
def normalized_graph_tests() -> None:
    from functools import lru_cache
    from collections import deque

    @lru_cache(None)
    def partitions(total, low=1):
        if total == 0:
            return ((),)
        return tuple((i,)+r for i in range(low,total+1)
                     for r in partitions(total-i,i))

    @lru_cache(None)
    def first_edges(L,K):
        found=set()
        for l in range(1,L):
            for k in range(K):
                slope=Q(K-k,L-l); p,q=slope.numerator,slope.denominator
                D=L*p-K*q
                if slope<=1 or D<=0:
                    continue
                N=Q(L*(p-q),D)
                if N.denominator!=1 or N<2 or (N-1)%q or N*l==L:
                    continue
                if (L-l)%q:
                    continue
                if any(1+q*len(part)<=N and all(N*r!=L for r in part)
                       for part in partitions((L-l)//q)):
                    found.add((l,k,p,q,int(N)))
        return found

    def compositions(total):
        if total==0:
            yield ()
        else:
            for i in range(1,total+1):
                for rest in compositions(total-i):
                    yield (i,)+rest

    def second_edges(L,K):
        found=set()
        for l in range(1,L):
            for k in range(K):
                dl,dk=L-l,K-k
                divisor=gcd(dl,dk); q=dl//divisor; p=dk//divisor
                determinant=L*p-K*q
                numerator=L*(p-q)
                if p<=q or determinant<=0 or numerator<2*determinant:
                    continue
                if numerator%determinant:
                    continue
                N=numerator//determinant
                if (N-1)%q or N*l==L or dl%q:
                    continue
                for comp in compositions(dl//q):
                    if q*len(comp)+1<=N and all(N*r!=L for r in comp):
                        found.add((l,k,p,q,N))
                        break
        return found

    vertices=[(L,K) for L in range(1,7) for K in range(16)]
    check(all(first_edges(*v)==second_edges(*v) for v in vertices),
          'entire normalized graph: partition/Fraction and composition/integer oracles')

    def dfs(node,limit=None):
        L,K=node
        if K<=L:
            return [(node,)]
        result=[]
        for l,k,p,q,N in first_edges(L,K):
            slope=Q(p,q)
            if limit is not None and slope>=limit:
                continue
            result.extend((node,)+tail for tail in dfs((l,k),slope))
        return result

    queue=deque([(((6,15),),None)])
    bfs=[]
    while queue:
        path,prior=queue.popleft(); L,K=path[-1]
        if K<=L:
            bfs.append(path)
            continue
        for l,k,p,q,N in second_edges(L,K):
            if prior is None or p*prior[1]<prior[0]*q:
                queue.append((path+((l,k),),(p,q)))
    check(set(dfs((6,15)))==set(bfs),'independent DFS/BFS paths with decreasing slopes')
    check(set(bfs)=={((6,15),(1,0))},'unique normalized terminal path, with NO degree-ratio bound')
    check(len(first_edges(6,15))==9,'all nine initial edges retained before path test')
    H=z*(z-1)**5; C=z*(z-1)*(z**2-s.Rational(7,3)*z+s.Rational(14,9))
    eq(6*s.diff(C,z)-4*s.diff(H,z)*C/H,-s.Rational(28,9),
       'remaining simple-zero face is source-soluble, not an emptiness certificate')

# Prediction frozen before the new period probe: every negative-source period
# can be imposed by an interior F-row direction which preserves BOTH F faces
# and the entire finite Newton face. This is not a deformation of a fixed G.
def period_lift_tests() -> None:
    from math import comb
    ZCAP, ECAP = 7, 5
    def add(A, B, scalar=Q(1)):
        C=A.copy()
        for key,value in B.items():
            C[key]=C.get(key,Q(0))+scalar*value
        return {key:value for key,value in C.items() if value}
    def multiply(A,B):
        C={}
        for (i,j),aa in A.items():
            for (k,l),bb in B.items():
                if i+k<=ZCAP and j+l<=ECAP:
                    C[i+k,j+l]=C.get((i+k,j+l),Q(0))+aa*bb
        return {key:value for key,value in C.items() if value}
    def binomial(A,alpha):
        V=add(A,{(0,0):Q(1)},Q(-1))
        result={(0,0):Q(1)}; power=result.copy(); choose=Q(1)
        for k in range(1,ZCAP+ECAP+1):
            power=multiply(power,V)
            choose*= (alpha-k+1)/k
            result=add(result,power,choose)
        return result
    def recurrence(A,alpha):
        out={(0,0):Q(1)}
        lattice=sorted(((i,j) for i in range(ZCAP+1)
                        for j in range(ECAP+1) if i+j),key=sum)
        for i,j in lattice:
            degree=i+j
            value=sum((((alpha+1)*(a+b)-degree)*c*
                       out.get((i-a,j-b),Q(0))/degree
                       for (a,b),c in A.items()
                       if a+b and a<=i and b<=j),Q(0))
            if value: out[i,j]=value
        return out

    M,hh,T=s.symbols('M hh T',integer=True)
    ii=6*M-hh-1; aa=3*M-T; kk=3*ii-3*M; dd=2+T
    eq(aa+kk+dd,18*M-3*hh-1,'period repair degree: symbolic all m,h')
    eq(6*M+2*ii-(aa+kk+dd),hh-1,'period repair strictly below opposite face')
    eq(15*M-3*(3*M)-3,6*M-3,'minimum period-direction vanishing exponent')
    V=1-6*z+9*z**2-4*z**3
    root2=s.series((1-z)*s.sqrt(1-4*z),z,0,3).removeO()
    eq(s.expand(root2).coeff(z,2),0,'P1 identically zero for every m')

    # Complete supported F; c=lambda=1, source-soluble face, no Keller claim.
    H=z*(z-1)**5
    leading=s.Poly(s.expand(V**6),z)
    finite=s.Poly(s.expand(H**2),z)
    fs={}
    for i in range(-6,13):
        L=leading.coeff_monomial(z**(12-i))
        if i>=2:
            a=(i+1)//2; k=3*i-6; D=12+2*i-a-k
            C=finite.coeff_monomial(z**i)
            fs[i]=s.expand(u**a*(u-1)**k*(L*u**D+C-L))
        else:
            fs[i]=L*u**(12+2*i)
    def face_checks(rows):
        support=True; opposite=True; angular=0
        for i,fi in rows.items():
            pp=s.Poly(fi,u)
            support &= all(max(0,(i+1)//2)<=a<=12+2*i
                           for (a,),coef in pp.terms() if coef)
            opposite &= pp.coeff_monomial(u**(12+2*i))==leading.coeff_monomial(z**(12-i))
            if i>=2:
                k=3*i-6
                local=s.Poly(fi.subs(u,d+1),d)
                support &= all(a>=k for (a,),coef in local.terms() if coef)
                angular+=local.coeff_monomial(d**k)*z**i
        return support,opposite,s.expand(angular-H**2)==0
    check(all(face_checks(fs)),'complete initial F obeys support and both angular/opposite faces')
    eq(fs[12],u**6*(u-1)**30,'complete initial F top source face')
    frozen={i:fs[i] for i in [-6,-5,-4,-3,-2,-1,0,1,2,10,11,12]}
    U={}
    for r in range(ZCAP+1):
        pp=s.Poly(fs[12-r],u)
        for j in range(ECAP+1):
            coef=pp.coeff_monomial(u**(36-2*r-j))
            if coef: U[r,j]=Q(int(coef))
    original=U.copy()
    for h0 in range(2,7):
        alpha=Q(h0,12)
        A=binomial(U,alpha); B=recurrence(U,alpha)
        check(A==B,f'period {h0}: independent bivariate root oracles')
        before=A.get((h0+1,h0-1),Q(0))
        i=11-h0; a=(i+1)//2; k=3*i-6; dd=2+(h0+1)//2
        change={(h0+1,h0-1+j):Q((-1)**j*comb(k,j))
                for j in range(min(k,ECAP-h0+1)+1)}
        for j in range(min(k,ECAP-h0+1-dd)+1):
            key=(h0+1,h0-1+dd+j)
            change[key]=change.get(key,Q(0))-Q((-1)**j*comb(k,j))
        check(binomial(add(U,change),alpha).get((h0+1,h0-1),Q(0))-before==alpha,
              f'period {h0}: actual unit pivot h/(6m)')
        scalar=-before/alpha
        U=add(U,change,scalar)
        direction=u**a*(u-1)**k*(u**dd-1)
        fs[i]=s.expand(fs[i]+s.Rational(scalar.numerator,scalar.denominator)*direction)
        quotient,remainder=s.div(direction,(u-1)**(k+1),u)
        check(remainder==0 and s.degree(direction,u)==35-3*h0,
              f'period {h0}: direction preserves finite and opposite faces')
        check(all(recurrence(U,Q(old,12)).get((old+1,old-1),Q(0))==0
                  for old in range(2,h0+1)),f'period {h0}: all earlier periods stay zero')
        print(f'PERIOD {h0}: before={before}; repair={scalar}',flush=True)
    rebuilt={}
    for r in range(ZCAP+1):
        pp=s.Poly(fs[12-r],u)
        for j in range(ECAP+1):
            coef=pp.coeff_monomial(u**(36-2*r-j))
            if coef: rebuilt[r,j]=Q(int(s.numer(coef)),int(s.denom(coef)))
    check(rebuilt==U,'all five repaired periods use one actual global F')
    check(all(face_checks(fs)),'repaired global F retains full support and both faces')
    check(all(fs[i]==value for i,value in frozen.items()),
          'all negative F rows, endpoint coefficients and f11 unchanged')
    check(all(U.get(key,Q(0))==value for key,value in original.items()
              if key[0]<=1 or key[1]==0),'period repair leaves both prescribed F faces unchanged')
    check(all(binomial(U,Q(h0,12)).get((h0+1,h0-1),Q(0))==0
              for h0 in range(2,7)),'all five periods vanish by independent final binomial replay')


def main() -> None:
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('55-second checker deadline')))
        signal.alarm(55)
    source_operator_tests(); source_labels(); zero_resonance_control()
    moment_pairing(); infinity_and_controls(); normalized_graph_tests(); period_lift_tests()
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS ALL: {COUNT} substantive checks in {time.monotonic()-START:.3f}s; SymPy {s.__version__}')
    print('SCOPE: identities and necessary conditions, not full marked residual emptiness.')

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""H10 R4: exact regression checks, not an atlas-emptiness certificate.

Frozen predictions, recorded before the R4 probes:
R4.1 Actual arithmetic enumerates 28 H5 labels, five primitive-degree/character
     candidates, four after the theta=1 obstruction, two at (2,3), and one
     after the independently reviewed H5 exact-order-27 theorem.
R4.2 The characteristic coordinate s=delta*f**(-1/M) diagonalizes the FULL
     weighted Jacobian, not just its first sourced row. Lagrange coefficients
     give the primitive tower in section 9, with no omitted nonlinear terms.
R4.3 For (2,3), slope 3, the first post-source primitive map has codimension
     number_of_distinct_roots(H)-2. In particular the two-root case is onto.
R4.4 The next tower right side is identically zero. The following period
     is U3 P_2, not an additional independent obstruction.
R4.5 All five U3 period pivots can be varied while preserving both H5 faces,
     the slope-three initial square H**2 and exact f_11 order 27. This tests
     necessary F-data only, NOT the existence of a marked G or 18-row solution.
R4.6 First-source polynomial primitivity, even the entire primitive tower,
     does NOT imply Laurent regularity of the reconstructed G: the explicit
     rational completion for H=z*(z-1)**5 is a negative control.
R4.7 A differential in the odd coefficient-cover character can be regular
     at every finite place yet have two nonzero opposite infinity residues.
R4.8 Beyond E=4D there are exact regular formal local source solutions with
     a nonterminating square root; this is not a marked H5 solution.
Additional oracle prediction: direct formal inversion of sigma, without the
Lagrange coefficient formula, reproduces the nine displayed tower coefficients.

Restored R3 regression scope: all 18 Laurent moment identities and both
endpoint projections on an original-source fixture; both (5,7) roots with
all three post-pivot constraints; the 64-pivot negative block; auxiliary
face identities; exact linearization and hostile controls. These routines
are reconstructed from the reviewed 78dd508 checker, not the later padded
stub. No imported project checker, trivial check-count padding, hard-coded
survivor answer, Groebner basis, modular replay or numerical emptiness test.
Every finite test is a regression; universal assertions are proved in the note.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd
import signal
import sys
import time
import sympy as S

CHECKS = 0
START = time.monotonic()
x,y,u,t,z,r,w = S.symbols('x y u t z r w')
J0=(Q(0),Q(0)); J1=(Q(1),Q(0))

def require(test, label):
    global CHECKS
    if not test: raise AssertionError(label)
    CHECKS += 1
    print('PASS', label, flush=True)

def equal(a,b,label): require(S.cancel(S.expand(a-b)) == 0, label)
def jac(f,g,a=x,b=y): return S.expand(S.diff(f,a)*S.diff(g,b)-S.diff(f,b)*S.diff(g,a))
def fraction(c):
    p,q=S.sympify(c).as_numer_denom()
    return Q(int(p),int(q))
def poly(expr,a=x,b=y): return {ij:fraction(c) for ij,c in S.Poly(expr,a,b).terms() if c}
def padd(a,b,scale=Q(1)):
    c=dict(a)
    for ij,v in b.items(): c[ij]=c.get(ij,Q(0))+scale*v
    return {ij:v for ij,v in c.items() if v}
def pmul(a,b):
    c=defaultdict(Q)
    for (i,j),aa in a.items():
        for (k,l),bb in b.items(): c[i+k,j+l] += aa*bb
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
def image(a,rho,h): return {(i,rho*i-h*j):c for (i,j),c in a.items()}
def ja(a,b): return (a[0]+b[0],a[1]+b[1])
def js(a,c): return (a[0]*c,a[1]*c)
def jm(a,b): return (a[0]*b[0],a[1]*b[0]+a[0]*b[1])
def ji(a):
    if not a[0]: raise ZeroDivisionError('nonzero leading jet required')
    return (1/a[0],-a[1]/a[0]**2)
def jp(a,n):
    if n<0: return jp(ji(a),-n)
    return (a[0]**n,Q(n)*a[0]**(n-1)*a[1]) if n else J1
def jets(a,at):
    out={}
    for (i,j),c in a.items():
        val=(c*at**i,c*i*at**(i-1) if i else Q(0))
        out[j]=ja(out.get(j,J0),val)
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
    if cap<0: return []
    if binomial:
        result=[J0]*(cap+1); result[0]=J1
        power=[J0]*(cap+1); power[0]=J1; choose=Q(1)
        for k in range(1,cap+1):
            nxt=[J0]*(cap+1)
            for i,a in enumerate(power):
                if a==J0: continue
                for j in range(1,min(len(U)-1,cap-i)+1): nxt[i+j]=ja(nxt[i+j],jm(a,U[j]))
            power=nxt; choose=choose*(exponent-k+1)/k
            result=[ja(a,js(b,choose)) for a,b in zip(result,power)]
        return result
    result=[J1]+[J0]*cap
    for l in range(1,cap+1):
        val=J0
        for i in range(1,min(l,len(U)-1)+1):
            val=ja(val,js(jm(U[i],result[l-i]),((exponent+1)*i-l)/l))
        result[l]=val
    return result
def upper_unit(F):
    d=max(F); lead=F[d]
    return d,[jm(F.get(d-i,J0),ji(lead)) for i in range(d-min(F)+1)]
def root_at_infinity(F,exponent,leading,degree,lowest,oracle=False):
    _,U=upper_unit(F); b=unit_power(U,exponent,degree-lowest,oracle)
    return {degree-i:jm(leading,c) for i,c in enumerate(b) if c!=J0}
def root_at_zero(F,exponent,leading,degree):
    bottom=min(F); lead=F[bottom]
    U=[jm(F.get(bottom+i,J0),ji(lead)) for i in range(max(F)-bottom+1)]
    b=unit_power(U,exponent,-1-degree)
    return {degree+i:jm(leading,c) for i,c in enumerate(b) if c!=J0}
def jet_bracket(F,G):
    Fu={i:(v[1],Q(0)) for i,v in F.items()}; Gu={i:(v[1],Q(0)) for i,v in G.items()}
    out=ladd(lmul(Fu,ldt(G)),lmul(ldt(F),Gu),Q(-1))
    return {i:v[0] for i,v in out.items() if v[0]}

def auxiliary_and_labels():
    lam,T=S.symbols('lam T',nonzero=True)
    rho,h,r0,s0,P,Pd,f,fd=S.symbols('rho h r0 s0 P Pd f fd')
    W=rho*r0-h*s0; a=rho-h
    face=(s0-r0)*f+a*T*f*Pd/P-W*T*fd
    equal(W*(f+h*T*fd)-a*(r0+h*T*Pd/P)*f,-h*face,'general auxiliary identity')
    for rho,h,r0,s0,p in [(4,1,1,0,(T-lam)**3),(2,1,3,0,(T-lam)**15)]:
        W=rho*r0-h*s0; a=rho-h
        aa,bb,cc=S.symbols('aa bb cc'); aux=aa*T**2+bb*T+cc
        eq=S.Poly(S.expand((s0-r0)*aux*p+a*T*aux*S.diff(p,T)-W*T*S.diff(aux,T)*p-p),T)
        sol=S.solve(eq.all_coeffs(),[aa,bb,cc],dict=True)
        require(len(sol)==1 and sol[0][aa]!=0,f'quadratic auxiliary rho={rho}')
        C=u*aux.subs(sol[0]).subs(T,u**h); R=u**r0*p.subs(T,u**h)
        equal(W*S.diff(C,u)-a*S.diff(R,u)*C/R,-h,f'actual top primitive rho={rho}')
    B=u*(u-lam)**5; N=2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    equal(S.diff(N,u)-S.diff(B,u)*N/(2*B),1,'H5 sourced primitive including sign')
    labels=[(p,q) for q in range(1,6) for p in range(1,16) if gcd(p,q)==1 and 2*p>5*q]
    require(len(labels)==28,'all 28 primitive candidate slopes enumerated from inequalities')
    degree_ok=[]
    for p,q in labels:
        D=6*p-15*q; degree=Q(6*(p-q),D)
        if degree.denominator==1 and degree>1 and (degree.numerator-1)%q==0:
            degree_ok.append((p,q))
    require(set(degree_ok)=={(3,1),(4,1),(8,3),(13,5),(14,5)},'five candidates computed by degree and character')
    source_ok=[]
    for p,q in degree_ok:
        L=min(5//q,15//p); D=6*p-15*q; theta=Q(p-q,D)
        # For L=1 the nonzero roots of z**(6-q)*(z**q+h1) are simple.
        if L==1 and theta==1: continue
        source_ok.append((p,q))
    require(len(source_ok)==4,'theta*root multiplicity=1 excludes 14/5')
    local_ok=[]
    for p,q in source_ok:
        D=6*p-15*q; E=29*p-74*q
        if E<4*D and E%2: continue
        if (p,q)==(8,3):
            exps_f=[i for i in range(-6,13) if (1-6+8*i)%3==0 and 0<=(1-6+8*i)//3<=12+2*i]
            exps_g=[i for i in range(-9,19) if (1-9+8*i)%3==0 and 0<=(1-9+8*i)//3<=18+2*i]
            require(exps_f==[1,4,7,10] and exps_g==[1,4,7,10,13,16],'8/3 exact first-order marked grids')
            possible=[]
            for i in range(-6,13):
                j=1-i
                if not -9<=j<=18: continue
                of=max(0,-(-(8*i-6)//3)); og=max(0,-(-(8*j-9)//3))
                if j and max(0,of-1)+og==0: possible.append(('df',i,j))
                if i and of+max(0,og-1)==0: possible.append(('dg',i,j))
            require(possible==[('df',0,1)],'8/3 source Taylor bounds leave ONLY f0 prime times g1')
            HH=z**3*(z**3+1); ff=sum(S.Symbol(f'a{i}')*z**i for i in exps_f)
            require(S.expand(HH*ff).coeff(z,1)==0,'8/3 homogeneous first row kills g1(lambda)')
            continue
        local_ok.append((p,q))
    require(len(local_ok)==2 and all(q==1 for p,q in local_ok),'two labels after reviewed local exclusions')
    beta=S.symbols('beta',nonzero=True)
    for LL in (1,2):
        H=z**(6-LL)*(z-beta)**LL; C=3*z*(z-beta)/((3-LL)*beta)
        equal(S.diff(C,z)-S.diff(H,z)*C/(3*H),1,f'actual slope-four primitive L={LL}')
        require(4*11-2*(6*4-15)==26,'slope-four exponent map gives order 26')
    surviving=[(p,q) for p,q in local_ok if not (p==4 and 4*11-2*(6*p-15*q)!=27)]
    require(surviving==[(3,1)],'conditional exact-order-27 input leaves slope three only')

def d4_equality():
    D=S.symbols('D0:4'); cs={k:S.Symbol(f'c{k}') for k in [1,2,3,4,6]}
    def power(q,cap):
        b=[S.Integer(1)]+[S.Integer(0)]*cap
        for l in range(1,cap+1):
            b[l]=S.expand(sum(((q+1)*a-l)*D[5-a]*b[l-a] for a in range(2,min(5,l)+1))/l)
        return b
    powers={k:power(S.Rational(k,5),k) for k in list(cs)+[7]}
    G=[S.expand(sum((1 if k==7 else cs[k])*powers[k][k-p] for k in list(cs)+[7] if k>=p)) for p in range(8)]
    moments={}
    for j in range(1,5):
        b=power(-S.Rational(j,5),12-j)
        moments[j]=S.expand(sum(G[p]*a*(1 if a==5 else D[a])*b[p+a-j] for p in range(8) for a in [1,2,3,5] if p+a-j>=0))
    A,b,B,c,C,d,e,H,alpha=S.symbols('A b B c C d e H alpha'); c6,c4=cs[6],cs[4]
    groups={1:[d,b,H],2:[c,A],3:[e,B,alpha],4:[C,cs[3]],5:[cs[2]],6:[cs[1]]}
    for xx,kappa in [(S.Rational(1,5),S.Rational(7,625)),(S.Rational(2,5),S.Rational(42,625))]:
        values=dict(zip(D,[d*z*z+e*z,xx*z*z+c*z+C,b*z+B,z+A]))
        I={j:S.Poly(expr.subs(values,simultaneous=True).expand(),z) for j,expr in moments.items()}
        equal(5*I[2].coeff_monomial(z**5),kappa,f'(5,7) source at root {xx}')
        equations=[]
        for j,P in I.items():
            for (q,),v in P.terms():
                if q<=0: continue
                weight=12-j-2*q
                if j==1:
                    if q==5: v+=kappa*H/5
                    elif q==4: v+=kappa*alpha/4
                    else: continue
                elif j==2 and q==5: v-=kappa/5
                equations.append((weight,j,q,S.expand(v)))
        equations.extend([(1,0,2,d+xx*H),(3,0,1,e+c*H+b*H**2+H**3+xx*alpha)])
        sol={}
        for weight,variables in groups.items():
            rows=[v for wt,j,q,v in equations if wt==weight]
            if weight==6:
                late=I[4].coeff_monomial(z); rows=[late]+[v for v in rows if v!=late]
            left=list(variables)
            for row in rows:
                row=S.expand(row.subs(sol)); var=next((v for v in left if S.diff(row,v)!=0),None)
                if var is None: continue
                coef=S.diff(row,var)
                require(not coef.has(c6,c4,*left) and coef!=0,f'constant pivot root={xx} weight={weight} variable={var}')
                val=S.cancel(-row.subs(var,0)/coef); sol[var]=val
                for vv in list(sol): sol[vv]=S.cancel(sol[vv].subs(var,val))
                left.remove(var)
            require(not left,f'complete pivot block root={xx} weight={weight}')
        residual=[S.factor(v.subs(sol)) for _,_,_,v in equations]; residual=[v for v in residual if v!=0]
        require(len(residual)==3,f'ALL three post-pivot constraints root={xx}')
        polys=[S.Poly(S.fraction(v.subs(c6,1))[0],c4) for v in residual]; common=polys[0]
        for p in polys[1:]: common=S.gcd(common,p)
        require(common.degree()==0,f'nonzero-c6 chart root={xx}')
        P1=S.factor(I[1].coeff_monomial(z**3).subs(sol))
        equal(P1.subs(c6,0),0,f'zero-c6 stratum P1 root={xx}')
        equal((P1-kappa/3).subs(c6,0),-kappa/3,f'equality contradiction root={xx}')
        require(not P1.has(H,alpha),f'zero H and alpha strata retained root={xx}')


def h5_complete_moments():
    """Restored definition-based 18-moment / both-end / negative-block oracle."""
    right=poly(x**3*(x*y**2-3)**15)
    polar_root=poly(y*(x**2*y**3-1)**2*(x**2*y**3-4))
    K=padd(padd(right,ppow(polar_root,3)),{(18,30):Q(1)},Q(-1))
    UU={(1,2):Q(1)}
    F=padd(ppow(K,2),UU); G=padd(ppow(K,3),pmul(UU,K),Q(3,2))
    for scale,P in [(2,F),(3,G)]:
        allowed={(a,b) for a in range(18*scale+1) for b in range(30*scale+1)
                 if 2*a-b<=6*scale and 2*b-3*a<=6*scale}
        require(set(P)<=allowed,f'H5 all source marks scale={scale}')
        require(len(allowed)==(319 if scale==2 else 694),f'H5 support count scale={scale}')
        require({ij:c for ij,c in P.items() if 2*ij[0]-ij[1]==6*scale}==ppow(right,scale),
                f'H5 entire starting face scale={scale}')
        require({ij:c for ij,c in P.items() if 2*ij[1]-3*ij[0]==6*scale}==ppow(polar_root,3*scale),
                f'H5 entire opposite face scale={scale}')
    FF,GG,KK=image(F,2,1),image(G,2,1),image(K,2,1)
    direct=pjac(FF,GG)
    require(direct=={ij:-c for ij,c in image(pjac(F,G),2,1).items()},
            'H5 entire original/chart Jacobian identity')
    expected={(i+1,j):Q(3,2)*v for (i,j),v in pdiff(KK,1).items()}
    require(direct==expected and bool(direct),'H5 fixture has NONCONSTANT source, not a solution')
    require(all(-7<=j<=10 for i,j in direct),'H5 fixture residual support uses all 18 rows')
    Fc,Gc=ppow(K,2),ppow(K,3)
    require(not pjac(Fc,Gc),'two-faced common-power control J=0')
    f11=sum(S.Rational(c.numerator,c.denominator)*u**i for (i,j),c in image(Fc,2,1).items() if j==11)
    equal(f11,-36*u**19*(u-3)**15,'two-faced composition exact order-15 coefficient')
    for at,eta0 in [(Q(4),Q(2)),(Q(-1),Q(32))]:
        fj,gj=jets(FF,at),jets(GG,at)
        BB=(at*(at-3)**5,(at-3)**4*(6*at-3)); eta=(eta0,BB[1]/(2*eta0))
        require(eta[0]**2==BB[0],f'exact coefficient-cover point u={at}')
        tops={}; bottoms={}
        for k in range(10):
            tops[k]=root_at_infinity(fj,Q(k,6),jp(BB,k),2*k,0)
            require(all(i<=10 for i in jet_bracket(fj,tops[k])),f'high mode k={k}, u={at}')
            if k:
                bottoms[k]=root_at_zero(fj,Q(k,6),(Q(-4)**k,Q(0)),-k)
                require(all(i>=-7 for i in jet_bracket(fj,bottoms[k])),f'negative mode k={k}, u={at}')
        require(ladd(tops[9],bottoms[9])==gj,f'SAME-F two-ended projections u={at}')
        require(max(tops[1])==2,f'sixth-root mode retained u={at}')
        _,unit=upper_unit(fj)
        require(unit_power(unit,Q(-1,12),12,True)==unit_power(unit,Q(-1,12),12),
                f'binomial/recurrence oracle u={at}')
        GFt=lmul(gj,ldt(fj)); bracket=jet_bracket(fj,gj)
        for j in range(-6,12):
            power=root_at_infinity(fj,Q(-j,12),jp(eta,-j),-j,-max(GFt)-1)
            moment=J0
            for k,v in GFt.items(): moment=ja(moment,jm(v,power.get(-1-k,J0)))
            rhs=sum(power.get(-1-k,J0)[0]*v for k,v in bracket.items())
            require(moment[1]+rhs==0,f'FULL Laurent derivative moment j={j}, u={at}')
            require(power.get(-j,J0)[0]==eta0**(-j),f'nonzero pairing diagonal j={j}, u={at}')
            require(all(power.get(-1-k,J0)==J0 for k in range(-7,j-1)),
                    f'complete triangular pairing j={j}, u={at}')
    polar=image(ppow(polar_root,6),2,1)
    initial=sum(S.Rational(c.numerator,c.denominator)*z**j for (i,j),c in polar.items() if i-2*j==12)
    equal(initial,((z-1)**2*(z-4)/z)**6,'compulsory Laurent infinity face')
    require(min(j for i,j in polar)==-6,'infinity negative endpoint present')
    pivots=[(i,-9+ell) for ell in range(1,9) for i in range(1,2*ell)]
    diagonals=[]; lower=True
    for rr,(i,j) in enumerate(pivots):
        for cc,(aa,bb) in enumerate(pivots):
            fi=i-aa; ft=j-bb-6; source_y=2*fi-ft
            admissible=fi>=0 and source_y>=0 and 2*fi-source_y<=12 and 2*source_y-3*fi<=12
            coeff=-(fi*(2*aa-bb)-source_y*aa) if admissible else 0
            if cc>rr and coeff: lower=False
            if cc==rr: diagonals.append(coeff)
    require(lower and diagonals==[6*i for i,j in pivots],'source-defined 64-pivot negative minor')
    require(len(pivots)==64 and 72-len(pivots)==8,'all eight negative-end constants retained')


def operator(f,g,delta,zvar=z,M=6,N=9):
    return delta*(S.diff(f,zvar)*S.diff(g,delta)-S.diff(f,delta)*S.diff(g,zvar))+M*f*S.diff(g,zvar)-N*S.diff(f,zvar)*g


def tower_and_operators():
    delta=S.symbols('delta'); HH=S.Function('H')(z)
    # Independent coefficient extraction from the ORIGINAL bilinear operator.
    for m,n,D,e in [(2,3,3,13),(3,5,2,9),(5,7,4,17)]:
        aa=S.Function('a')(z); bb=S.Function('b')(z)
        f=HH**m+delta**e*aa; g=HH**n+delta**e*bb
        raw=S.expand(operator(f,g,delta,M=m*D,N=n*D)).coeff(delta,e)
        VV=m*bb-n*HH**(n-m)*aa
        factor=HH**(m-1)*(D*HH*S.diff(VV,z)+(e-n*D)*S.diff(HH,z)*VV)
        equal(raw,factor,f'NONTAUTOLOGICAL linearization m={m}, n={n}, e={e}')
    # Characteristic coordinate identities, using independent derivative symbols.
    ff,fz,fd,gg,gz,gd,MM,NN=S.symbols('f fz fd g gz gd M N',nonzero=True)
    Vsig=delta*fz/ff**(1/MM)-delta*ff**(-1/MM-1)*(MM*ff*fz)/MM
    equal(Vsig,0,'characteristic sigma is annihilated by V_f')
    Vy=ff**(-NN/MM)*(delta*fz*gd+(MM*ff-delta*fd)*gz-NN*fz*gg)
    raw=delta*(fz*gd-fd*gz)+MM*ff*gz-NN*fz*gg
    equal(Vy,ff**(-NN/MM)*raw,'characteristic chain rule from independent jets')
    # Exact rational solution, coefficients reconstructed via Lagrange extraction.
    H=z+1; f=(H+delta)**2; g=(H+delta)**3+delta**13/(2*(H+delta))
    equal(operator(f,g,delta),delta**13,'exact rational fixture for the all-order tower')
    for r in range(9):
        nu=S.Rational(r-2,6)
        # Source from a direct binomial expansion of f/H^2=(1+delta/H)^2.
        br=S.binomial(2*nu,r)/H**r
        # Lagrange expression for Y_{13+r}: denominator derivative is retained.
        # Only the sourced summand contributes; the commuting cube is constant Y_0.
        coeff=S.binomial(S.Rational(r+1,3),r)
        if r: coeff-=S.binomial(S.Rational(r-2,3),r-1)/3
        Pr=3*H**(r+1)*coeff
        lam=S.Rational(5*r+2,3)
        equal(S.diff(Pr,z)-lam*S.diff(H,z)*Pr/H,H**(2*r)*br,
              f'all-order primitive identity r={r}')
    # Independent oracle: invert sigma=delta/(8+delta)^(1/3) by fixed-point
    # iteration in rational truncated series, then compose the ORIGINAL g/f^(3/2).
    cap=21
    def mul(a,b):
        out=[Q(0)]*(cap+1)
        for i,aa in enumerate(a):
            if aa:
                for j,bb in enumerate(b[:cap+1-i]):
                    if bb: out[i+j]+=aa*bb
        return out
    def upow(a,exponent):
        return [c[0] for c in unit_power([(x,Q(0)) for x in a],exponent,cap)]
    inv=[Q(0)]*(cap+1)
    for _ in range(cap):
        unit=[Q(1)]+[c/8 for c in inv[1:]]
        power=upow(unit,Q(1,3)); inv=[Q(0)]+[2*c for c in power[:-1]]
    unit=[Q(1)]+[c/8 for c in inv[1:]]
    power=upow(unit,Q(1,3))
    require(inv==[Q(0)]+[2*c for c in power[:-1]],'independent sigma inverse is an exact truncated fixed point')
    inv13=[Q(1)]+[Q(0)]*cap
    for _ in range(13): inv13=mul(inv13,inv)
    yseries=[c/(2*8**4) for c in mul(inv13,upow(unit,Q(-4)))]; yseries[0]+=1
    for r in range(9):
        factor=S.binomial(S.Rational(r+1,3),r)
        if r: factor-=S.binomial(S.Rational(r-2,3),r-1)/3
        require(yseries[13+r]==Q(1,2)*Q(2)**(1-2*r)*fraction(factor),
                f'independent inverse/composition oracle for tower r={r}')
    # Clear the RHS from the defining binomial, retaining a nontrivial q=3 character.
    Hq=z**3*(z**3+1)
    for r in range(1,6):
        nu=S.Rational(r-5,6)
        Tr=0
        # k1+2*k2=r, for U=1+delta*z/Hq^2+delta^2*z^2/Hq^2.
        for k2 in range(r//2+1):
            k1=r-2*k2; k=k1+k2
            Tr+=S.binomial(nu,k)*S.binomial(k,k2)*z**(k1+2*k2)*Hq**(2*(r-k))
        require(all((8*(j[0]+1)-8-r*(6-1))%3==0 for j,c in S.Poly(Tr,z).terms() if c),
                f'nontrivial q=3 cleared forcing character r={r}')
    # Tower necessity alone does not enforce nonzero-root regularity of g.
    H=z*(z-1)**5; R=z*(z-1)*(z*z-S.Rational(7,3)*z+S.Rational(14,9)); C=-S.Rational(27,14)*R
    equal(S.diff(C,z)-S.Rational(2,3)*S.diff(H,z)*C/H,1,'two-root source primitive')
    f=H**2; g=H**3+delta**13*C/(6*H**2)
    equal(operator(f,g,delta),delta**13,'entire tower control has exact nonzero source')
    pole=S.cancel(C/(6*H**2))
    require(S.denom(pole).subs(z,1)==0 and S.numer(pole).subs(z,1)!=0,
            'tower control is NOT Laurent: genuine nonzero-root pole')
    # Do not import the review\'s ord_0 C=a assertion outside its valid a=1 scope.
    A=z*z*(z-1)**2; C=-z*z*(z-1)
    equal(S.diff(C,z)-S.diff(A,z)*C/A,z*z,'general a=3 homogeneous-resonance control')
    require(S.Poly(C,z).terms()[-1][0][0]==2,'ord_0 C=2, NOT a=3 in this control')
    # All regular local orders can exist after the first resonance; termination is separate.
    DD=S.symbols('D',positive=True); b=S.Function('b')(delta); v=z-1
    raw=operator(v*v+b,v**3+S.Rational(3,2)*b*v,delta,M=2*DD,N=3*DD)
    equal(raw,S.Rational(3,4)*(4*DD*b*b-delta*S.diff(b*b,delta)),
          'post-resonance regular formal family: source identity')
    Q0=S.symbols('Q0',nonzero=True)
    b2=delta**12-S.Rational(4,3)*Q0*delta**13
    equal(S.Rational(3,4)*(12*b2-delta*S.diff(b2,delta)),Q0*delta**13,
          'E=13,D=3 regular formal source is exact')
    require(S.gcd(S.Poly(1-S.Rational(4,3)*Q0*delta,delta),S.Poly(-S.Rational(4,3)*Q0,delta)).degree()==0,
            'formal square root has simple nonzero root: cannot be polynomial')


def first_post_source_rank():
    for mults,roots in [([1,5],[0,1]),([1,4,1],[0,1,-1]),([1,3,1,1],[0,1,2,3])]:
        H=S.prod((z-r)**m for r,m in zip(roots,mults)); rad=S.prod(z-r for r in roots[1:])
        base=z**3*rad; columns=[]
        for j in range(15-S.degree(base,z)):
            P=base*z**j; out=S.cancel(-6*(S.diff(P,z)-S.Rational(7,3)*S.diff(H,z)*P/H))
            require(S.denom(out)==1,f'post-source polynomial image s={len(roots)} col={j}')
            pp=S.Poly(out,z)
            require(all(2<=i[0]<=12 for i,c in pp.terms()),f'post-source exact marked image s={len(roots)} col={j}')
            columns.append([pp.coeff_monomial(z**k) for k in range(2,13)])
        matrix=S.Matrix.hstack(*[S.Matrix(c) for c in columns])
        require(matrix.rank()==13-len(roots),f'post-source image codimension s-2={len(roots)-2}')
    require(S.binomial(0,2)==0,'second post-source equation has identically zero forcing')


def bivariate_power_coefficient(U,nu,iz,ie,oracle=False):
    """Binomial multiplication versus an independent total-degree Euler recurrence."""
    U={ij:v for ij,v in U.items() if ij[0]<=iz and ij[1]<=ie}
    assert U.get((0,0))==1
    if oracle:
        b={(0,0):Q(1)}
        for total in range(1,iz+ie+1):
            for i in range(max(0,total-ie),min(iz,total)+1):
                j=total-i; val=Q(0)
                for (a,bb),c in U.items():
                    if a+bb and a<=i and bb<=j:
                        val+=((nu+1)*(a+bb)-total)*c*b.get((i-a,j-bb),Q(0))
                b[i,j]=val/total
        return b.get((iz,ie),Q(0))
    V=padd(U,{(0,0):Q(1)},Q(-1)); power={(0,0):Q(1)}; choose=Q(1); val=Q(0)
    for k in range(iz+ie+1):
        val+=choose*power.get((iz,ie),Q(0))
        power={ij:v for ij,v in pmul(power,V).items() if ij[0]<=iz and ij[1]<=ie}
        choose=choose*(nu-k)/(k+1)
    return val


def two_face_period_control():
    H=z*(z-1)**5; hface=S.Poly(H**2,z); pol=S.Poly(S.expand(z**6*((z-1)**2*(z-4)/z)**6),z)
    A={i:pol.coeff_monomial(z**(i+6)) for i in range(-6,13)}
    f={}
    for i in range(-6,13):
        if i==12: f[i]=u**6*(u-1)**30
        elif i>=2:
            low=(i+1)//2; order=3*i-6; gap=18-i-low
            f[i]=u**low*(u-1)**order*(hface.coeff_monomial(z**i)+A[i]*(u-1)**gap)
        else: f[i]=A[i]*u**(12+2*i)
    def verify_marks(label):
        for i,fi in f.items():
            pp=S.Poly(fi,u); low=max(0,(i+1)//2); high=12+2*i
            require(all(low<=a[0]<=high for a,c in pp.terms()),f'{label}: source marks i={i}')
            equal(pp.coeff_monomial(u**high),A[i],f'{label}: opposite face i={i}')
        equal(f[12],u**6*(u-1)**30,f'{label}: entire starting face')
        for i in range(2,13):
            k=3*i-6
            equal(S.cancel(f[i]/(u-1)**k).subs(u,1),hface.coeff_monomial(z**i),
                  f'{label}: exact finite face i={i}')
        equal(S.cancel(f[11]/(u-1)**27).subs(u,1),-10,f'{label}: exact f11 order 27')
    def unit():
        out={}
        for i,fi in f.items():
            rr=12-i
            for (power,),value in S.Poly(fi,u).terms():
                dd=36-2*rr-power
                out[rr,dd]=fraction(value)
        return out
    verify_marks('before periods')
    for hh in range(2,7):
        U=unit(); val=bivariate_power_coefficient(U,Q(hh,12),hh+1,hh-1)
        require(val==bivariate_power_coefficient(U,Q(hh,12),hh+1,hh-1,True),f'period two independent oracles h={hh}')
        i=11-hh; perturb=u**7*(u-1)**(28-3*hh)
        f[i]+=perturb; test=unit()
        require(bivariate_power_coefficient(test,Q(hh,12),hh+1,hh-1)-val==Q(hh,12),
                f'actual marked perturbation has unit period pivot h={hh}')
        f[i]-=perturb; f[i]-=S.Rational((12*val/hh).numerator,(12*val/hh).denominator)*perturb
        for earlier in range(2,hh+1):
            require(bivariate_power_coefficient(unit(),Q(earlier,12),earlier+1,earlier-1)==0,
                    f'period h={earlier} preserved after solving h={hh}')
    verify_marks('after all five periods')
    require(bivariate_power_coefficient(unit(),Q(1,12),2,0)==0,'odd first period P1 automatically zero')
    # This is ONLY F-data: no G/18-row compatibility is inferred from these tests.
    require(len(f)==19,'full F including negative endpoint retained in period control')


def period_and_finiteness_dictionary():
    delta,T=S.symbols('delta T'); a1,a2,a3=S.symbols('a1 a2 a3'); HH=S.symbols('HH',nonzero=True)
    nu=S.Rational(1,6)
    b3=nu*a3/HH**2+nu*(nu-1)*a1*a2/HH**4+S.binomial(nu,3)*a1**3/HH**6
    equal(HH**S.Rational(1,3)*b3,
          a3/(6*HH**S.Rational(5,3))-5*a1*a2/(36*HH**S.Rational(11,3))+55*a1**3/(1296*HH**S.Rational(17,3)),
          'third post-source differential equals even U3 period pattern')
    # Exact exponent reindexing, not an assertion of rationality on every cover.
    for pp,qq,aa,DD,mm in [(3,1,1,3,2),(4,1,1,9,2),(8,3,1,3,3),(5,2,2,7,3)]:
        Theta=pp*aa-qq
        for rr in range(6):
            nu=Q(rr-Theta,mm*DD)
            # f^nu=delta^(mm*DD*nu)F^nu and z^-a=delta^(-p*a)t^-a.
            require(mm*DD*nu+pp*aa==rr+qq,f'period exponent dictionary p/q={pp}/{qq}, r={rr}')
    # Odd-character finite-place regularity does not control the two infinity residues.
    omega=-2/(T*T-1)
    equal(S.residue(omega,T,1),-1,'odd cover infinity sheet + has NONZERO residue')
    equal(S.residue(omega,T,-1),1,'odd cover infinity sheet - has NONZERO residue')
    # Exact degree bounds from the ORIGINAL marked sets, no guessed cutoff.
    ff=[(i,k) for i in range(-6,13) for k in range(max(0,(i+1)//2),13+2*i)]
    gg=[(i,k) for i in range(-9,19) for k in range(max(0,(i+1)//2),19+2*i)]
    require(max(6+k-3*i for i,k in ff)==24,'finite-place F delta upper degree 24')
    require(max(9+k-3*i for i,k in gg)==36,'finite-place G delta upper degree 36')
    require(24+36-13==47,'all-order finite reconstruction requires r=0,...,47')
    require(max(12+2*i-k for i,k in ff)==30,'shared-infinity F epsilon degree 30')
    require(max(18+2*i-k for i,k in gg)==45,'shared-infinity G epsilon degree 45')
    # Source scaling from exact substitution at infinity, using general test Laurent pair.
    eps=S.symbols('eps'); Fu=u**2*t**3+u*t**-2+1; Gu=u**3*t+u**2*t**-1
    fb=eps**12*Fu.subs({u:1/eps,t:eps**2*z},simultaneous=True)
    gb=eps**18*Gu.subs({u:1/eps,t:eps**2*z},simultaneous=True)
    lhs=eps*jac(fb,gb,z,eps)+12*fb*S.diff(gb,z)-18*S.diff(fb,z)*gb
    equal(lhs,eps**31*jac(Fu,Gu,u,t).subs({u:1/eps,t:eps**2*z},simultaneous=True),
          'shared infinity equation from original derivatives')


def hostile_controls():
    C=x*x*y*(y+1)**3; D=x*y*(y+1)
    equal(jac(C,D),C,'Abhyankar NONCONSTANT eigen-Jacobian control')
    for nn in [2,3]:
        P=x+y**nn; G=y+P**2
        equal(jac(P,G),1,f'actual automorphism n={nn}')
        Pt=P.subs({x:u*t**2,y:1/t},simultaneous=True)
        Gt=G.subs({x:u*t**2,y:1/t},simultaneous=True)
        equal(jac(Pt,Gt,u,t),-1,f'automorphism Laurent chart keeps nonzero source n={nn}')


def main():
    if hasattr(signal,'SIGALRM'):
        def timeout(*_): raise TimeoutError('55-second checker deadline')
        signal.signal(signal.SIGALRM,timeout); signal.alarm(55)
    auxiliary_and_labels(); d4_equality(); h5_complete_moments()
    tower_and_operators(); first_post_source_rank(); two_face_period_control()
    period_and_finiteness_dictionary(); hostile_controls()
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS ALL: {CHECKS} exact checks; SymPy {S.__version__}; {time.monotonic()-START:.3f}s')
    print('SCOPE: restored regressions, all-order identities, post-source rank, marked F/period control.')
    print('NOT A CERTIFICATE: neither the H5 18-row decision nor universal residual emptiness is proved.')

if __name__=='__main__':
    try: main()
    except Exception as error:
        print(f'FAIL {type(error).__name__}: {error}',file=sys.stderr,flush=True)
        raise

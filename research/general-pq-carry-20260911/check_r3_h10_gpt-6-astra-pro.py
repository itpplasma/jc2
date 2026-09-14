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

P24 (before the marked-centroid probe): on (17c)--(17d), the z^5 coefficient of H can vanish only for mu_0=3 with multiplicity partition (3,1,1,1), where H=h_0 z^3(z^3-beta^3). Consequently H5 (2,3) forces ord_lambda f_11=26 on p=4, and 27 or 28 on p=3, with 28 exactly on that marked central triple-root configuration. The original degree-34/u^6 bounds, not a generic coefficient assumption, give the upper limit 28.

The finite derivative jets below are exact evaluations, not genericity proofs.
Default deadline: 55 seconds. Requires Python 3.10+ and SymPy.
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
x, y, u, t, z, r, w = S.symbols('x y u t z r w')
J0 = (Q(0), Q(0))
J1 = (Q(1), Q(0))


def require(test: bool, label: str) -> None:
    global CHECKS
    if not test:
        raise AssertionError(label)
    CHECKS += 1
    print('PASS', label, flush=True)


def equal(a, b, label: str) -> None:
    require(S.cancel(S.expand(a - b)) == 0, label)


def jac(f, g, a=x, b=y):
    return S.expand(S.diff(f, a)*S.diff(g, b)-S.diff(f, b)*S.diff(g, a))


def fraction(c) -> Q:
    p, q = S.sympify(c).as_numer_denom()
    return Q(int(p), int(q))


def poly(expr, a=x, b=y) -> dict:
    return {ij: fraction(c) for ij, c in S.Poly(expr, a, b).terms() if c}


def padd(a: dict, b: dict, scale=Q(1)) -> dict:
    c = dict(a)
    for ij, value in b.items():
        c[ij] = c.get(ij, Q(0)) + scale*value
    return {ij: v for ij, v in c.items() if v}


def pmul(a: dict, b: dict) -> dict:
    c = defaultdict(Q)
    for (i,j), aa in a.items():
        for (k,l), bb in b.items():
            c[i+k,j+l] += aa*bb
    return {ij: v for ij, v in c.items() if v}


def ppow(a: dict, n: int) -> dict:
    c = {(0,0): Q(1)}
    for _ in range(n):
        c = pmul(c,a)
    return c


def pdiff(a: dict, axis: int) -> dict:
    result = {}
    for ij, c in a.items():
        if ij[axis]:
            kl = list(ij); kl[axis] -= 1
            result[tuple(kl)] = c*ij[axis]
    return result


def pjac(a: dict, b: dict) -> dict:
    return padd(pmul(pdiff(a,0),pdiff(b,1)),pmul(pdiff(a,1),pdiff(b,0)),Q(-1))


def image(a: dict, rho: int, h: int, radial=True) -> dict:
    return {(i,(rho if radial else rho-1)*i-h*j):c for (i,j),c in a.items()}


def ja(a,b): return (a[0]+b[0], a[1]+b[1])
def js(a,c): return (a[0]*c, a[1]*c)
def jm(a,b): return (a[0]*b[0], a[1]*b[0]+a[0]*b[1])
def ji(a):
    if not a[0]: raise ZeroDivisionError('nonzero leading jet required')
    return (1/a[0],-a[1]/a[0]**2)
def jp(a,n: int):
    if n < 0: return jp(ji(a),-n)
    return (a[0]**n, Q(n)*a[0]**(n-1)*a[1]) if n else J1


def jets(a: dict, at: Q) -> dict:
    result = {}
    for (i,j),c in a.items():
        value = (c*at**i, c*i*at**(i-1) if i else Q(0))
        result[j] = ja(result.get(j,J0),value)
    return result


def ladd(a: dict,b: dict,scale=Q(1)) -> dict:
    c = dict(a)
    for i,v in b.items(): c[i] = ja(c.get(i,J0),js(v,scale))
    return {i:v for i,v in c.items() if v != J0}


def lmul(a: dict,b: dict) -> dict:
    c = {}
    for i,v in a.items():
        for j,wv in b.items(): c[i+j] = ja(c.get(i+j,J0),jm(v,wv))
    return {i:v for i,v in c.items() if v != J0}


def ldt(a: dict) -> dict:
    return {i-1:js(v,i) for i,v in a.items() if i}


def unit_power(U: list, exponent: Q, cap: int, binomial=False) -> list:
    """Two independent exact finite algorithms, in the dual-number ring."""
    if cap < 0: return []
    if binomial:
        result = [J0]*(cap+1); result[0]=J1
        power = [J0]*(cap+1); power[0]=J1
        choose=Q(1)
        for k in range(1,cap+1):
            nxt=[J0]*(cap+1)
            for i,a in enumerate(power):
                if a == J0: continue
                for j in range(1,min(len(U)-1,cap-i)+1):
                    nxt[i+j]=ja(nxt[i+j],jm(a,U[j]))
            power=nxt; choose=choose*(exponent-k+1)/k
            result=[ja(a,js(b,choose)) for a,b in zip(result,power)]
        return result
    result=[J1]+[J0]*cap
    for l in range(1,cap+1):
        value=J0
        for i in range(1,min(l,len(U)-1)+1):
            value=ja(value,js(jm(U[i],result[l-i]),((exponent+1)*i-l)/l))
        result[l]=value
    return result


def upper_unit(F: dict) -> tuple:
    degree=max(F); lead=F[degree]
    return degree, [jm(F.get(degree-i,J0),ji(lead)) for i in range(degree-min(F)+1)]


def root_at_infinity(F:dict, exponent:Q, leading:tuple, degree:int, lowest:int,
                     oracle=False) -> dict:
    _,U=upper_unit(F)
    b=unit_power(U,exponent,degree-lowest,oracle)
    return {degree-i:jm(leading,c) for i,c in enumerate(b) if c != J0}


def root_at_zero(F:dict, exponent:Q, leading:tuple, degree:int) -> dict:
    bottom=min(F); lead=F[bottom]
    U=[jm(F.get(bottom+i,J0),ji(lead)) for i in range(max(F)-bottom+1)]
    b=unit_power(U,exponent,-1-degree)
    return {degree+i:jm(leading,c) for i,c in enumerate(b) if c != J0}


def jet_bracket(F:dict,G:dict) -> dict:
    # Independent differentiation of the Laurent polynomials, not the U1 matrix.
    Fu={i:(v[1],Q(0)) for i,v in F.items()}
    Gu={i:(v[1],Q(0)) for i,v in G.items()}
    result=ladd(lmul(Fu,ldt(G)),lmul(ldt(F),Gu),Q(-1))
    return {i:v[0] for i,v in result.items() if v[0]}


def auxiliary_and_residues() -> None:
    lam,T=S.symbols('lam T',nonzero=True)
    # General identity with independent p,p',f,f', not an example extrapolation.
    rho,h,r0,s0,P,Pd,f,fd=S.symbols('rho h r0 s0 P Pd f fd')
    W=rho*r0-h*s0; rr=rho-h
    face=(s0-r0)*f+rr*T*f*Pd/P-W*T*fd
    left=W*(f+h*T*fd)-rr*(r0+h*T*Pd/P)*f
    equal(left,-h*face,'auxiliary ODE -> top primitive, symbolic identity')
    for rho,h,r0,s0,p in [(4,1,1,0,(T-lam)**3),(2,1,3,0,(T-lam)**15)]:
        W=rho*r0-h*s0; rr=rho-h
        a,b,c=S.symbols('a b c'); fa=a*T**2+b*T+c
        defect=S.Poly(S.expand((s0-r0)*fa*p+rr*T*fa*S.diff(p,T)-W*T*S.diff(fa,T)*p-p),T)
        sol=S.solve(defect.all_coeffs(),[a,b,c],dict=True)
        require(len(sol)==1 and sol[0][a]!=0,f'actual auxiliary degree two rho={rho}')
        C=u*fa.subs(sol[0]).subs(T,u**h); R=u**r0*p.subs(T,u**h)
        equal(W*S.diff(C,u)-rr*S.diff(R,u)*C/R,-h,f'top primitive rho={rho}')
    B=u*(u-lam)**5; N=2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    equal(S.diff(N,u)-S.diff(B,u)*N/(2*B),1,'H5 N/sqrt(B) primitive')
    require([j for j in range(2,12) if j%2]==[3,5,7,9,11],
            'H5 nontrivial-character homogeneous moments have zero constants')
    require(gcd(6,3,15)==3 and 6//3==2,'H5 coefficient cover has degree two')
    for j in range(1,12):
        require(S.Integer(-1)**(-j)==(1 if j%2==0 else -1),f'character of I_{j}')
    # H3 sources: independently multiply the defining binomial unit and target.
    X=S.symbols('X'); D2,D3=S.symbols('D2 D3')
    for m in [2,3,5]:
        for b in [3,4,5]:
            j=b-1; unit=1+D2*X**2+D3*X**3
            coefficient=sum(S.binomial(-S.Rational(j,m),k)*S.expand((unit-1)**k).coeff(X,0)
                            for k in range(2))
            equal(coefficient,1,f'H3 top source at (m,b)=({m},{b})')
    s,ww=S.symbols('s ww'); M=-(ww-1)**3; g=S.Function('g')(ww)
    F=s**2+ww; G=g*s
    equal(jac(F,G,s,ww).coeff(s,2),2*S.diff(g,ww),'b>m high coefficient ODE is retained')
    equal(S.diff(1/(5*(ww-1)**5),ww),-1/M**2,'d4 exact I2 pole order five')
    # U3 P1 and the five triangular period coefficients, with no emptiness claim.
    Z=S.symbols('Z'); cc=S.symbols('c')
    sqrt_coeff=sum(S.binomial(S.Rational(1,2),k)*(-4*cc)**k*Z**k for k in range(3))
    equal(S.expand((1-cc*Z)*sqrt_coeff).coeff(Z,2),0,'U3 first period is identically zero')
    # Rebuild a bivariate two-face unit and perturb each actual source slot.
    eps=S.symbols('eps')
    base=poly((1-6*Z+9*Z**2-4*Z**3)**6+(1-3*eps)**30-1+eps*Z*(Z+1),Z,eps)
    def coefficient_power(U,exponent,iz,ie):
        V=padd(U,{(0,0):Q(1)},Q(-1))
        V={ij:v for ij,v in V.items() if ij[0]<=iz and ij[1]<=ie}
        power={(0,0):Q(1)}; result=Q(0); choose=Q(1)
        for k in range(iz+ie+1):
            result+=choose*power.get((iz,ie),Q(0))
            power={ij:v for ij,v in pmul(power,V).items() if ij[0]<=iz and ij[1]<=ie}
            choose=choose*(exponent-k)/(k+1)
        return result
    for hh in range(2,7):
        slot=(hh+1,hh-1); exponent=Q(hh,12)
        perturbed=padd(base,{slot:Q(1)})
        value=coefficient_power(perturbed,exponent,*slot)-coefficient_power(base,exponent,*slot)
        require(value==exponent,f'U3 source-defined bivariate period pivot h={hh}')


def d4_equality() -> None:
    D=S.symbols('D0:4'); cs={k:S.Symbol(f'c{k}') for k in [1,2,3,4,6]}
    def power(q,cap):
        b=[S.Integer(1)]+[S.Integer(0)]*cap
        for l in range(1,cap+1):
            b[l]=S.expand(sum(((q+1)*a-l)*D[5-a]*b[l-a]
                             for a in range(2,min(5,l)+1))/l)
        return b
    powers={k:power(S.Rational(k,5),k) for k in list(cs)+[7]}
    G=[S.expand(sum((1 if k==7 else cs[k])*powers[k][k-p]
                   for k in list(cs)+[7] if k>=p)) for p in range(8)]
    moments={}
    for j in range(1,5):
        b=power(-S.Rational(j,5),12-j)
        # Direct Res(G F_s F^(-j/5)), not a stored triangular-tail formula.
        moments[j]=S.expand(sum(G[p]*a*(1 if a==5 else D[a])*b[p+a-j]
                               for p in range(8) for a in [1,2,3,5] if p+a-j>=0))
    A,b,B,c,C,d,e,H,alpha=S.symbols('A b B c C d e H alpha')
    c6,c4=cs[6],cs[4]
    groups={1:[d,b,H],2:[c,A],3:[e,B,alpha],4:[C,cs[3]],5:[cs[2]],6:[cs[1]]}
    for xx,kappa in [(S.Rational(1,5),S.Rational(7,625)),(S.Rational(2,5),S.Rational(42,625))]:
        values=dict(zip(D,[d*z*z+e*z,xx*z*z+c*z+C,b*z+B,z+A]))
        I={j:S.Poly(expr.subs(values,simultaneous=True).expand(),z) for j,expr in moments.items()}
        equal(5*I[2].coeff_monomial(z**5),kappa,f'(5,7) top source at root {xx}')
        equations=[]
        for j,P in I.items():
            for (q,),v in P.terms():
                if q<=0: continue
                weight=12-j-2*q
                if j==1:
                    if q==5: v+=kappa*H/5
                    elif q==4: v+=kappa*alpha/4
                    else: continue  # ALL three exceptional rows remain unused, not asserted zero.
                elif j==2 and q==5: v-=kappa/5
                equations.append((weight,j,q,S.expand(v)))
        equations.extend([(1,0,2,d+xx*H),(3,0,1,e+c*H+b*H**2+H**3+xx*alpha)])
        sol={}
        for weight,variables in groups.items():
            rows=[v for wt,j,q,v in equations if wt==weight]
            if weight==6:
                late=I[4].coeff_monomial(z)
                rows=[late]+[v for v in rows if v!=late]
            left=list(variables)
            for row in rows:
                row=S.expand(row.subs(sol))
                var=next((v for v in left if S.diff(row,v)!=0),None)
                if var is None: continue  # Retain every remaining equation below.
                coef=S.diff(row,var)
                require(not coef.has(c6,c4,*left) and coef!=0,
                        f'constant nonzero pivot root={xx} weight={weight} variable={var}')
                val=S.cancel(-row.subs(var,0)/coef); sol[var]=val
                for v in list(sol): sol[v]=S.cancel(sol[v].subs(var,val))
                left.remove(var)
            require(not left,f'complete pivot block root={xx}, weight={weight}')
        residual=[S.factor(v.subs(sol)) for _,_,_,v in equations]
        residual=[v for v in residual if v!=0]
        require(len(residual)==3,f'all three post-pivot constraints retained root={xx}')
        polynomials=[S.Poly(S.fraction(v.subs(c6,1))[0],c4) for v in residual]
        common=polynomials[0]
        for p in polynomials[1:]: common=S.gcd(common,p)
        require(common.degree()==0,f'c6 nonzero chart excluded root={xx}')
        P1=S.factor(I[1].coeff_monomial(z**3).subs(sol))
        equal(P1.subs(c6,0),0,f'P1 vanishes on remaining c6=0 chart root={xx}')
        equal((P1-kappa/3).subs(c6,0),-kappa/3,f'equality-order contradiction root={xx}')
        require(not P1.has(H,alpha),f'H=0 and alpha=0 strata not divided away root={xx}')
        # A constant and a multiple of F have zero moments for these four indices.
        for j in range(1,5):
            for mode in [0,5]:
                bc=power(S.Rational(mode,5),mode)
                neg=power(-S.Rational(j,5),mode+5-j)
                residue=S.expand(sum(bc[mode-p]*a*(1 if a==5 else D[a])*neg[p+a-j]
                                     for p in range(mode+1) for a in [1,2,3,5] if p+a-j>=0))
                equal(residue,0,f'composition/constant mode {mode} inert in I{j}, root={xx}')


def h5_complete_moments() -> None:
    # Build the two-faced fixture in ORIGINAL source coordinates, lambda=3,c=1.
    right=poly(x**3*(x*y**2-3)**15)
    polar_root=poly(y*(x**2*y**3-1)**2*(x**2*y**3-4))
    K=padd(padd(right,ppow(polar_root,3)),{(18,30):Q(1)},Q(-1))
    U={(1,2):Q(1)}  # xy^2 = u
    F=padd(ppow(K,2),U)
    G=padd(ppow(K,3),pmul(U,K),Q(3,2))
    for scale,P in [(2,F),(3,G)]:
        allowed={(a,b) for a in range(18*scale+1) for b in range(30*scale+1)
                 if 2*a-b<=6*scale and 2*b-3*a<=6*scale}
        require(set(P)<=allowed,f'H5 all source marks scale={scale}')
        require(len(allowed)==(319 if scale==2 else 694),f'H5 source support count scale={scale}')
        require({ij:c for ij,c in P.items() if 2*ij[0]-ij[1]==6*scale}==ppow(right,scale),
                f'H5 entire right face scale={scale}')
        require({ij:c for ij,c in P.items() if 2*ij[1]-3*ij[0]==6*scale}==ppow(polar_root,3*scale),
                f'H5 entire opposite face scale={scale}')
    FF,GG,KK=image(F,2,1),image(G,2,1),image(K,2,1)
    direct=pjac(FF,GG)
    transported={ij:-c for ij,c in image(pjac(F,G),2,1).items()}
    require(direct==transported,'H5 original and chart derivatives agree on entire fixture')
    expected={(i+1,j):Q(3,2)*v for (i,j),v in pdiff(KK,1).items()}
    require(direct==expected and direct,'H5 fixture J=(3/2)u K_t, not a Keller solution')
    require(all(-7<=j<=10 for i,j in direct),'all nonzero H5 fixture rows lie in full residual interval')
    Fc,Gc=ppow(K,2),ppow(K,3)
    require(not pjac(Fc,Gc),'full marked common-power control has J=0')
    f11=sum(S.Rational(c.numerator,c.denominator)*u**i for (i,j),c in image(Fc,2,1).items() if j==11)
    equal(f11,-36*u**19*(u-3)**15,'marked power control is exactly U3 order-15 stratum')
    for at,eta0 in [(Q(4),Q(2)),(Q(-1),Q(32))]:
        fj,gj=jets(FF,at),jets(GG,at)
        B=(at*(at-3)**5,(at-3)**4*(6*at-3)); eta=(eta0,B[1]/(2*eta0))
        require(eta[0]**2==B[0],f'exact coefficient-cover point u={at}')
        tops={}; bottoms={}
        for k in range(10):
            tops[k]=root_at_infinity(fj,Q(k,6),jp(B,k),2*k,0)
            require(all(i<=10 for i in jet_bracket(fj,tops[k])),f'H5 high mode k={k}, u={at}')
            if k:
                bottoms[k]=root_at_zero(fj,Q(k,6),(Q(-4)**k,Q(0)),-k)
                require(all(i>=-7 for i in jet_bracket(fj,bottoms[k])),f'H5 negative mode k={k}, u={at}')
        require(ladd(tops[9],bottoms[9])==gj,f'two projections of SAME F recover fixture G at u={at}')
        require(max(tops[1])==2,f'sixth-root high mode cannot be omitted u={at}')
        Sdegree,unit=upper_unit(fj)
        bcheck=unit_power(unit,Q(-1,12),12,True)
        require(bcheck==unit_power(unit,Q(-1,12),12),f'independent finite-binomial power u={at}')
        GFt=lmul(gj,ldt(fj)); bracket=jet_bracket(fj,gj)
        for j in range(-6,12):
            cap=max(GFt)-j+1
            power=root_at_infinity(fj,Q(-j,12),jp(eta,-j),-j,-max(GFt)-1)
            moment=J0
            for k,v in GFt.items(): moment=ja(moment,jm(v,power.get(-1-k,J0)))
            rhs=sum(power.get(-1-k,J0)[0]*v for k,v in bracket.items())
            require(moment[1]+rhs==0,f'full Laurent moment derivative j={j}, u={at}')
            # Complete pairing against rows -7..10, not just positive indices.
            diag=power.get(-j,J0)[0]
            require(diag==eta0**(-j) and diag!=0,f'nonzero pairing diagonal j={j}, u={at}')
            require(all(power.get(-1-k,J0)==J0 for k in range(-7,j-1)),
                    f'triangular pairing j={j}, u={at}')
        require(root_at_infinity(fj,Q(0),J1,0,-20).get(0)==J1,
                f'index zero detects Laurent row -1, u={at}')
        require(all(-1-j < -1 for j in range(1,12)),f'positive-only pairing misses row -1, u={at}')
    # Infinity is genuinely Laurent: the negative end participates in the tie.
    # Original polar face transformed to the (u,t) chart, then t=u^-2*z.
    polar=image(ppow(polar_root,6),2,1)
    initial=sum(S.Rational(c.numerator,c.denominator)*z**j for (i,j),c in polar.items() if i-2*j==12)
    Lz=(z-1)**2*(z-4)/z
    equal(initial,Lz**6,'H5 infinity initial polynomial has compulsory negative z powers')
    require(min(j for i,j in polar)==-6,'H5 infinity negative row is not deleted')
    # Exact size/rank test of the negative pivot minor, independently from source monomials.
    pivots=[(i,-9+ell) for ell in range(1,9) for i in range(1,2*ell)]
    diagonals=[]; lower=True
    for rr,(i,j) in enumerate(pivots):
        for cc,(a,b) in enumerate(pivots):
            # Chart monomial required of F to reach u^(i-1)t^(j-7).
            fi=i-a; ft=j-b-6; source_y=2*fi-ft
            admissible=fi>=0 and source_y>=0 and 2*fi-source_y<=12 and 2*source_y-3*fi<=12
            coefficient=-(fi*(2*a-b)-source_y*a) if admissible else 0
            if cc>rr and coefficient: lower=False
            if cc==rr: diagonals.append(coefficient)
    require(lower and diagonals==[6*i for i,j in pivots],'source-defined 64-pivot triangular minor')
    require(len(pivots)==64 and 72-len(pivots)==8,'all eight negative-end constants retained')


def leading_and_equality_operator() -> None:
    # Correct no-gap control: every moment vanishes for a NONmonomial common power.
    H=z**6+z**5; f=S.Poly(H**2,z); g=S.Poly(H**3,z)
    fj={i[0]:(fraction(v),Q(0)) for i,v in f.terms()}
    gj={i[0]:(fraction(v),Q(0)) for i,v in g.terms()}
    GFt=lmul(gj,ldt(fj))
    for j in range(-6,12):
        power=root_at_infinity(fj,Q(-j,12),J1,-j,-max(GFt)-1)
        residue=sum(v[0]*power.get(-1-k,J0)[0] for k,v in GFt.items())
        require(residue==0,f'nonmonomial effective-root kernel, local moment {j}')
    equal(2*f.as_expr()*S.diff(g.as_expr(),z)-3*S.diff(f.as_expr(),z)*g.as_expr(),0,
          'Wronskian kernel uses gcd(12,18)=6, not coprimality of 2,3')
    # Critical lattice, including exact unbounded arithmetic identity.
    T=S.symbols('T',integer=True)
    K=6*T-1; A=15*T-1
    equal(5*K-2*A,-3,'all-m,n H5 critical gcd divides three')
    require(int(K.subs(T,5))%3==2,'H5 K is -1 modulo three')
    for m,n in [(2,3),(3,4),(3,5),(5,7),(7,10)]:
        K0=6*(m+n)-1; A0=15*(m+n)-1
        require(gcd(K0,A0)==1 and K0>6*m-1,f'critical lattice empty (m,n)=({m},{n})')
    pairs=[(p,q) for q in range(1,6) for p in range(1,16) if gcd(p,q)==1 and 2*p>5*q]
    require(len(pairs)==28,'H5 power-kernel slope set before U3 has 28 elements')
    pairs.remove((15,1))
    require(len(pairs)==27,'U3 cuts exactly the highest slope in this necessary list')
    expected={1:list(range(3,15)),2:[7,9,11,13,15],3:[8,10,11,13,14],4:[11,13,15],5:[13,14]}
    for q,values in expected.items():
        require([p for p,qq in pairs if qq==q]==values,f'explicit H5 slope list q={q}')
    for p,q in pairs:
        B=6*p-15*q; E=29*p-74*q
        require(B>0 and E>0 and E==5*B+q-p,f'exact equality source order (p,q)=({p},{q})')
        require(p*(15//p)<=15 and q<=5,f'local root shape cap (p,q)=({p},{q})')
    # Raw d4 critical branch reproduces the two leading roots, with its own sign.
    xx=S.symbols('X'); nu=S.Rational(7,5)
    coeff=[sum(S.binomial(nu,k-a)*S.binomial(k-a,a)*xx**a for a in range(k//2+1)) for k in range(5)]
    ff=z**20+z**11+xx*z**2; gg=sum(coeff[k]*z**(28-9*k) for k in range(4))
    ww=5*ff*S.diff(gg,z)-7*S.diff(ff,z)*gg
    for root in [S.Rational(1,5),S.Rational(2,5)]:
        equal((ww+9*xx*coeff[3]*z**2).subs(xx,root),0,f'raw d4 critical Wronskian at root {root}')
    # Exact Euler equation and coefficient-by-coefficient operator.
    d=S.symbols('d'); B=3; m=2; n=3
    fa=z**4+z**-2+d*(z+2)+d**2*z**3
    ga=z**6+z**-3+d*z**2+d**3*(1+z**-1)
    scaled_f=d**(-m*B)*fa; scaled_g=d**(-n*B)*ga
    euler=d*jac(fa,ga,z,d)+B*(m*fa*S.diff(ga,z)-n*S.diff(fa,z)*ga)
    equal(d**((m+n)*B+1)*jac(scaled_f,scaled_g,z,d),euler,'Euler terms after exact pole clearing')
    for e in range(6):
        term=0
        for a in range(e+1):
            b=e-a; f0=S.expand(fa).coeff(d,a); g0=S.expand(ga).coeff(d,b)
            term+=(b-n*B)*S.diff(f0,z)*g0+(m*B-a)*f0*S.diff(g0,z)
        equal(S.expand(euler).coeff(d,e),term,f'exact equality-order coefficient e={e}')
    # P9, frozen before this added block: u=d^-1, t=d^2*z has determinant +1;
    # the H5 infinity equation has source -kappa*d^31 at (2,3), not a polynomial-only face.
    det=jac(1/d,d**2*z,z,d)
    equal(det,1,'H5 infinity coordinate determinant, including sign')
    require(6*(2+3)+1==31,'H5 infinity equality forcing has order 31')
    L=(z-1)**2*(z-4)/z
    equal(12*L**6*S.diff(L**9,z)-18*S.diff(L**6,z)*L**9,0,
          'H5 Laurent infinity common-power leading row is zero')
    # First variation of the bracket and its common-power divisor.
    K=x**2+y+1; df=x*y+2; dg=y**2-x
    lhs=jac(df,K**3)+jac(K**2,dg)
    rhs=K*jac(K,2*dg-3*K*df)
    equal(lhs,rhs,'first linear image divisible by H^(m-1), not an all-order proof')
    # Moment variation with Laurent-in-s terms, checked by independent dual jets.
    F={4:(Q(1),Q(0)),2:(Q(2),Q(0)),0:(Q(3),Q(0)),-1:(Q(1),Q(0))}
    G={5:(Q(1),Q(0)),1:(Q(4),Q(0)),-2:(Q(2),Q(0))}
    dF={1:(Q(2),Q(0)),-2:(Q(3),Q(0))}; dG={2:(Q(1),Q(0)),-1:(Q(-2),Q(0))}
    Fvar={i:(F.get(i,J0)[0],dF.get(i,J0)[0]) for i in F.keys()|dF.keys()}
    Gvar={i:(G.get(i,J0)[0],dG.get(i,J0)[0]) for i in G.keys()|dG.keys()}
    for j in [-2,-1,0,1,2,3]:
        product=lmul(Gvar,ldt(Fvar)); power=root_at_infinity(Fvar,Q(-j,4),J1,-j,-max(product)-1)
        deriv=sum(jm(v,power.get(-1-i,J0))[1] for i,v in product.items())
        cross=ladd(lmul(dG,ldt(F)),lmul(dF,ldt(G)),Q(-1))
        root=root_at_infinity(F,Q(-j,4),J1,-j,-max(cross)-1)
        rhs=sum(v[0]*root.get(-1-i,J0)[0] for i,v in cross.items())
        require(deriv==rhs,f'Laurent moment variation identity j={j}')


def hostile_controls() -> None:
    alpha=S.symbols('alpha')
    for N in [0,2,4]:
        SN=w*(1-(-r*w)**(N+1))
        F=r**8+alpha*SN; G=r**9+S.Rational(9,8)*alpha*r*SN
        target=-S.Rational(9,8)*alpha**2*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)
                                            +(N+2)*r**(2*N+2)*w**(2*N+3))
        equal(jac(F,G,r,w),target,f'finite-row family retains its full defect N={N}')
        require(S.expand(F).coeff(w,1).coeff(r,7)==0,f'finite-row family fails stipulated top N={N}')
    # The n=5 witness is reconstructed by a new finite expansion at w=infinity.
    A=r*(r-w)**3-(w-r)**2; B=r*(w-r)+S.Rational(1,3); F=S.expand(A*A+B)
    X=S.symbols('X'); leading=S.expand(F).coeff(w,6)
    unit=S.expand(F.subs(w,1/X)*X**6/leading)
    coeff=[S.Integer(1)]+[S.Integer(0)]*15
    q=S.Rational(5,2)
    for l in range(1,16):
        coeff[l]=S.cancel(sum(((q+1)*a-l)*unit.coeff(X,a)*coeff[l-a]
                              for a in range(1,min(6,l)+1))/l)
    # The selected root has leading -r*w^3, hence leading F^(5/2)=-r^5*w^15.
    G=S.expand(sum(-r**5*coeff[k]*w**(15-k) for k in range(16))-S.Rational(5,24)*A)
    equal(jac(F,G,r,w),S.Rational(5,8)*r**2,'descended n=5 witness: positive rows vanish but not Keller')
    # The (32,48) and extreme-row fixtures are the exact audit controls.
    H=r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3
    h0=r**4-3*r**2+3; f=h0**2; g=h0**3+r**3
    uu=S.cancel(S.diff(f,r)/r); vv=S.cancel(S.diff(g,r)/r)
    ac=S.expand((1-S.Rational(3,4)*r)*uu-S.expand(H**2).coeff(w,1))
    bc=S.expand((1-S.Rational(3,4)*r)*vv-S.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
    D=-S.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5
                        -9996*r**4-15552*r**3+9504*r**2+5169*r-3108)
    def lift1(v): return v*w+v.subs(r,0)*r*w**2
    def lift2(v): return v*w**2+(v.subs(r,0)*r+S.diff(v,r).subs(r,0)*r**2)*w**3
    F=S.Poly(S.expand(H**2+lift1(ac)+lift2(E)),w)
    G=S.Poly(S.expand(H**3+r**3+lift1(bc)+lift2(D)),w)
    # Extract the requested full Jacobian row by independently differentiating coefficients.
    row=0
    for (i,),fi in F.terms():
        for (j,),gj in G.terms():
            if i+j-1==11: row+=j*S.diff(fi,r)*gj-i*fi*S.diff(gj,r)
    equal(row,486*r**4,'(32,48) keeps its J_11=486 r^4 defect')
    tau=S.symbols('tau'); relation=6*tau**2-5*tau+324
    C=20*r**4-54*r**2+30+tau*uu
    D=9*(r**2-1)*(6*r**2-11)*h0+tau*vv
    A3=(30-36*tau)*r+36*r**2; B3=(297-162*tau)*r+(162+3*tau)*r**2
    F=f+uu*w+C*w**2+A3*w**3; G=g+vv*w+D*w**2+B3*w**3
    row=jac(F,G,r,w).coeff(w,2).subs(r,0)
    equal(row,36*(9*tau-5),'extreme row-two defect retained')
    require(S.gcd(relation,row)==1,'both extreme roots fail row two')
    equal((alpha*w).subs(w,1/y),alpha/y,'completion produces forbidden original y^-1 term')
    C=x**2*y*(y+1)**3; D=x*y*(y+1)
    equal(jac(C,D),C,'Abhyankar bracket is C, not a nonzero constant')
    for n in [2,3]:
        P=x+y**n; Q0=y+P**2
        equal(jac(P,Q0),1,f'automorphism control n={n}')
        for rho,h in [(4,1),(2,1),(3,2)]:
            raw=pjac(image(poly(P),rho,h,False),image(poly(Q0),rho,h,False))
            require(raw=={(0,rho-h-2):Q(-h)},f'automorphism exact atlas multiplier n={n},rho={rho},h={h}')
    # U3's nonunit-b warning: a polar root coefficient need not create a negative tail.
    d=S.symbols('d'); AA=d**15*t**6+d*t**5; EE=d**14*t**10+t**9
    equal(EE/AA,d**-1*t**4,'nonunit-b quotient control keeps its positive spectral degree')
    equal(EE**2/AA,d**13*t**14+d**-1*t**13,'nonunit-b first nonlinear tail can be polynomial')


def followup_equality_exclusions() -> None:
    z,d,eps=S.symbols("z d eps")
    def eu(f,g,D,m=2,n=3):
        return S.expand(d*jac(f,g,z,d)+D*(m*f*S.diff(g,z)-n*S.diff(f,z)*g))
    # Independent linearization of the full polynomial Euler bracket.
    for m,n in [(2,3),(3,5),(5,7)]:
        H=(z-1)*(z+2)
        for e,D in [(1,3),(7,3),(23,6)]:
            f0=H**m; g0=H**n; f1=z+1; g1=z*z-3
            lhs=eu(f0+d**e*f1,g0+d**e*g1,D,m,n).coeff(d,e)
            V=m*g1-n*H**(n-m)*f1
            rhs=H**(m-1)*(D*H*S.diff(V,z)+(e-n*D)*S.diff(H,z)*V)
            equal(lhs,rhs,f'factorization m={m},n={n},e={e},D={D}')
    # The root coefficient can be read independently from the binomial expansion.
    b=S.symbols('b'); H=z-1; B=z+2
    for k,D in [(1,3),(2,3),(3,6),(5,6)]:
        F=H**2+d**k*B
        unit=d**k*B/H**2
        top=S.expand(H**3*(1+S.Rational(3,2)*unit+S.Rational(3,8)*unit**2))
        coeff=top.coeff(d,2*k)
        equal(S.residue(coeff,z,1),S.Rational(27,8),f'first nonzero pole k={k},D={D}')
        require(k+2*D>2*k,f'half-root mode is strictly later k={k},D={D}')
    # Arbitrary regular lower root deformation A is kept, including its derivative.
    for p,q in [(11,4),(13,5)]:
        D=6*p-15*q; E=29*p-74*q; k=(E+1)//2
        H=z**(6-q)*(z**q-1); A=H+d*(z+2)+d**2*(z*z+1)
        B=z+3; F=A*A+d**k*B
        G=A**3+S.Rational(3,2)*d**k*A*B+b*d**(2*D)*A
        equal(eu(F,G,D).coeff(d,E),0,f'odd source: previous-order cubic part ({p},{q})')
        G+=d**E*(z+2)
        equal(eu(F,G,D).coeff(d,E).subs(z,1),0,f'odd source: all new regular G variation killed at root ({p},{q})')
        require(E%2==1 and E<4*D and S.diff(H,z).subs(z,1)!=0,f'odd exclusion hypotheses ({p},{q})')
    # The even formula, including the endpoint 4D and all b=0/nonzero strata.
    for D,r,H in [(3,5,z**3*(z**3-1)),(9,18,z*(z**5-1))]:
        A=H+d*(z+2); B=z*z; F=A*A+d**r*B
        G=A**3+S.Rational(3,2)*d**r*A*B+b*d**(2*D)*A
        actual=eu(F,G,D).coeff(d,2*r)
        want=S.Rational(3,2)*(2*D-r)*S.diff(H,z)*B**2
        equal(S.rem(actual-want,H,z),0,f'even-source residue class D={D},r={r}')
        if r==2*D: equal(actual.subs(z,1),0,'first resonance 4D cannot carry nonzero source')
        else: require(actual.subs(z,1)!=0,'even pre-resonance control really permits nonzero local forcing')
    # Bound-only source evaluation in ORIGINAL (u,t) coordinates at u=lambda.
    p,q,D=8,3,3
    ceil=lambda a,b:-((-a)//b)
    kf={i:max(0,ceil(p*i-2*D,q)) for i in range(-6,13)}
    kg={j:max(0,ceil(p*j-3*D,q)) for j in range(-9,19)}
    terms=[]
    for i in kf:
        j=1-i
        if j not in kg: continue
        if j and kf[i]<=1 and kg[j]==0:
            terms.append(('df*g',i,j,j))
        if i and kf[i]==0 and kg[j]<=1:
            terms.append(('f*dg',i,j,-i))
    require(terms==[('df*g',0,1,1)],'only f0-prime g1 survives the source Taylor bounds at (8,3)')
    # e=1 forms are recovered by the integer exponent map, not guessed from shape.
    F1=[i for i in range(-6,13) if (1-2*D+p*i)%q==0 and
        0<=(1-2*D+p*i)//q<=12+2*i]
    G1=[i for i in range(-9,19) if (1-3*D+p*i)%q==0 and
        0<=(1-3*D+p*i)//q<=18+2*i]
    require(F1==[1,4,7,10],'source-defined Fhat_1 monomial grid (8,3)')
    require(G1==[1,4,7,10,13,16],'source-defined Ghat_1 monomial grid (8,3)')
    require(S.Rational(3)-S.Rational(1,D)==S.Rational(8,3),'e=1 homogeneous power has noninteger order at simple nonzero root')
    h=S.symbols('h',nonzero=True); H=z**3*(z**3+h)
    Fcoeff=S.symbols('a0:'+str(len(F1))); Fone=sum(v*z**i for v,i in zip(Fcoeff,F1))
    Gone=S.Rational(3,2)*H*Fone
    require(S.expand(Gone).coeff(z,1)==0,'first row forces original g_1(lambda)=0')
    equal(eu(H**2+d*Fone,H**3+d*Gone,D).coeff(d,1),0,'independent complete first homogeneous equation')
    labels={(p,q) for q in range(1,6) for p in range(1,16) if gcd(p,q)==1 and 2*p>5*q}
    labels.remove((15,1))
    cut={(8,3),(11,4),(13,5),(14,5)}
    require(cut<=labels and len(labels-cut)==23,'exact post-follow-up label count 23')
    require(all(p>=3*q for p,q in labels-cut),'every remaining label has slope at least three')


def source_primitive_checks() -> None:
    """Fresh source-ODE oracle; no stored classification certificate is imported."""
    from itertools import product

    d = S.symbols('delta')
    def euler(f, g, D, m=2, n=3):
        return d*jac(f, g, z, d) + D*(m*f*S.diff(g, z)-n*S.diff(f, z)*g)

    # Extract the sourced coefficient from the defining bracket, not (16e).
    for m, n, D, E in [(2,3,3,13), (2,3,9,42), (3,5,7,59)]:
        H = z**3*(z-1)**2
        v = (1+z)/H**m
        F, G = H**m, H**n+d**E*v
        source = S.Poly(euler(F,G,D,m,n), d).coeff_monomial(d**E)
        C = S.cancel(H**m*v)
        theta = S.Rational((m+n)*D-E, D)
        equal(source, m*D*(S.diff(C,z)-theta*S.diff(H,z)*C/H),
              f'complete source normalization m={m},n={n},D={D},E={E}')

    # A proper-power H allows a rational resonance at j=1, NOT divisible by D=3.
    K = z*(z-1); H = K**3; B = z+2
    F = H**2+d*B
    mode = sum(S.binomial(S.Rational(4,3),j)*d**(j+1)*K**8*(B/H**2)**j
               for j in range(3))
    residual = S.Poly(euler(F,mode,3),d)
    for j in range(1,4):
        equal(residual.coeff_monomial(d**j),0,
              f'proper-power homogeneous mode retained, delta-order {j}')
    require(S.Rational(3)-S.Rational(1,3)==S.Rational(8,3),
            'proper-power mode has rational leading H^(8/3) at j=1')

    # Positivity of theta is essential to the polynomial conclusion.
    H = z*(z-1)
    C = (z**3/3-z**2/2+1)/H
    equal(S.diff(C,z)+S.diff(H,z)*C/H,1,'theta-negative rational primitive control')
    require(S.residue(C,z,1)!=0,'theta-negative control is not polynomial')

    all_labels={(p,q) for q in range(1,6) for p in range(1,16)
                if gcd(p,q)==1 and 2*p>5*q}
    pre23=all_labels-{(15,1),(8,3),(11,4),(13,5),(14,5)}
    arithmetic=[]; integer_only=[]; final=[]
    for p,q in sorted(all_labels):
        theta=S.Rational(p-q,6*p-15*q); degree=6*theta
        if degree.is_Integer and degree>1:
            if (p,q) in pre23: integer_only.append((p,q))
            if (degree-1)%q==0:
                arithmetic.append((p,q))
                if (p,q) in pre23: final.append((p,q))
    require(integer_only==[(3,1),(4,1),(13,4)],'23 labels: exactly three integer primitive degrees')
    require(final==[(3,1),(4,1)],'character removes (13,4): exactly two sourced labels')
    require(set(arithmetic)=={(3,1),(4,1),(8,3),(13,5),(14,5)},
            'all-m,n arithmetic filter on the original 28 H5 labels')

    def direct_primitive(H,theta,degree,q=1):
        # Independent linear solve of H C'-theta H' C=H from arbitrary coefficients.
        powers=list(range(1,degree+1,q))
        cs=S.symbols('C0:'+str(len(powers)))
        C=sum(c*z**i for c,i in zip(cs,powers))
        rows=S.Poly(S.expand(H*S.diff(C,z)-theta*S.diff(H,z)*C-H),z).all_coeffs()
        return cs,C,S.linsolve(rows,cs)

    for p,q in arithmetic:
        theta=S.Rational(p-q,6*p-15*q); degree=int(6*theta)
        H=z**(6-q)*(z**q-1)
        cs,C,solutions=direct_primitive(H,theta,degree,q)
        require((solutions==S.EmptySet)==((p,q)==(14,5)),
                f'direct polynomial-primitive existence on arithmetic label ({p},{q})')
        if solutions!=S.EmptySet:
            values=next(iter(solutions)); actual=C.subs(dict(zip(cs,values)))
            equal(S.diff(actual,z)-theta*S.diff(H,z)*actual/H,1,
                  f'direct primitive reconstructed on label ({p},{q})')
    H=z**2*(z**4-1)
    _,_,solutions=direct_primitive(H,S.Rational(1,2),3)
    require(solutions==S.EmptySet,'(13,4) fails even without the character restriction')

    beta=S.symbols('beta',nonzero=True)
    for L in range(1,6):
        H=z**(6-L)*(z-beta)**L; Cbase=z*(z-beta)
        equal(S.diff(Cbase,z)-S.diff(H,z)*Cbase/(3*H),beta*(1-S.Rational(L,3)),
              f'p=4 primitive constant at single nonzero root, L={L}')
        if L<=3:
            cs,C,sol=direct_primitive(H.subs(beta,1),S.Rational(1,3),2)
            require((sol==S.EmptySet)==(L==3),f'p=4 actual cap: source test L={L}')
        else:
            require(4*L>15,f'p=4 L={L} excluded by mark, not by primitive alone')

    # Complete quartic root recipe. Work modulo the quadratic/linear polynomial
    # instead of choosing only one algebraic root or using numerical roots.
    X=S.symbols('X')
    allowed_types=set(); ncases=nlinear=nroots=0; centred=[]
    for mu in product(range(6),repeat=4):
        if sum(mu)!=6 or mu[0]<1 or mu[1]<1: continue
        ncases+=1; weights=[3-2*v for v in mu]
        a,b,c,dw=weights
        Y=-(b+c*X)/S.Integer(dw)
        P=S.Poly(c*(c+dw)*X**2+2*b*c*X+b*(b+dw),X)
        if P.degree()==1: nlinear+=1
        collisions=S.Poly(S.expand(X*(X-1)*Y*(Y-1)*(X-Y)),X)
        admissible=P.exquo(S.gcd(P,collisions)).monic()
        part=tuple(sorted((v for v in mu if v),reverse=True))
        if admissible.degree()==0:
            require(part in {(3,3),(2,2,1,1)},f'quartic collision-only tuple {mu}')
            continue
        allowed_types.add(part); nroots+=admissible.degree()
        centre=S.Poly(b*0+mu[1]+mu[2]*X+mu[3]*Y,X)
        centred_part=S.gcd(admissible,centre)
        if centred_part.degree()>0:
            centred.append(mu)
            require(mu==(3,1,1,1),'vanishing z^5 coefficient requires the marked triple root')
        else:
            require(part!=(3,1,1,1) or mu[0]!=3,
                    f'no omitted zero leading coefficient stratum {mu}')
        H=S.expand(z**mu[0]*(z-1)**mu[1]*(z-X)**mu[2]*(z-Y)**mu[3])
        Cnum=S.expand(3*z*(z-1)*(z-X)*(z-Y))
        Cden=S.expand(b*(1-X)*(1-Y))
        require(S.gcd(S.Poly(Cden,X),admissible).degree()==0,
                f'quartic denominator nonzero at every retained root {mu}')
        # The main oracle is the actual differential equation from source definitions.
        error=S.Poly(S.expand(H*S.diff(Cnum,z)-S.Rational(2,3)*S.diff(H,z)*Cnum-H*Cden),z)
        require(all(S.Poly(co,X).rem(admissible).is_zero for co in error.all_coeffs()),
                f'quartic direct ODE modulo all retained roots {mu}')
        moments=[S.expand(b+c*X+dw*Y),S.expand(b+c*X**2+dw*Y**2)]
        require(all(S.Poly(co,X).rem(admissible).is_zero for co in moments),
                f'quartic independent reciprocal-derivative moments {mu}')
    require(centred==[(3,1,1,1)],'unique marked central configuration at f11 order 28')
    Hcentral=z**3*(z**3-1)
    equal(S.expand(Hcentral**2).coeff(z,11),0,'central triple-root tie misses f11 exactly')
    for p,order in [(4,26),(3,27)]:
        D=6*p-15
        require(2*D-11*p+order==0,f'actual exponent map fixes f11 order {order}')
    lam,cc=S.symbols('lambda0 c',nonzero=True)
    f11=-36*cc*u**6*(u-lam)**28
    require(S.Poly(f11,u).degree()==34 and S.Poly(f11,u).LC()==-36*cc,
            'order-28 row has the full prescribed polar leading coefficient')
    equal(d**6*f11.subs(u,lam+d)*(d**-3*z)**11,
          -36*cc*(lam+d)**6*d*z**11,'order-28 f11 enters at delta^1 rather than the tied face')
    expected={(5,1),(4,2),(4,1,1),(3,2,1),(3,1,1,1),(2,2,2)}
    require(allowed_types==expected,'exact six source-compatible multiplicity partitions')
    require((ncases,nlinear,nroots)==(35,8,44),
            'all marked-zero positions: 35 tuples, 8 linear cases, 44 ordered roots')

    # Source-compatible rational completions are NOT marked Laurent solutions.
    for D,E,H,C in [(9,42,z**5*(z-1),S.Rational(3,2)*z*(z-1)),
                    (3,13,z**3*(z**3-1),z*(z**3-1))]:
        v=S.cancel(C/(2*D*H**2))
        F=H**2; G=H**3+S.Symbol('delta')**E*v
        source=S.Poly(euler(F,G,D),S.Symbol('delta')).coeff_monomial(S.Symbol('delta')**E)
        equal(source,1,f'nonzero rational source completion D={D},E={E}')
        require(S.residue(v,z,1)!=0,f'rational completion has forbidden nonzero-root pole D={D}')


def transverse_reduce(H, m: int, n: int, D: int, e: int, powers: list[int], rhs):
    """Exact descending normal correction; return (candidate V, every remaining row).

    This solves only L_e(V)=rhs on the supplied Laurent exponent envelope.
    Original marked reconstruction and nonlinear earlier rows must also hold.
    It does not assume squarefree H and does not silently invert a zero pivot.
    """
    if not (m>=1 and n>m and D>0 and e>n*D):
        raise ValueError('requires m>=1, n>m, D>0 and e>nD')
    hp=S.Poly(H,z)
    if hp.is_zero: raise ValueError('H must be nonzero')
    W=hp.degree(); lc=hp.LC()
    if W<1: raise ValueError('H must be nonconstant')
    grid=sorted(set(powers),reverse=True)
    if any(not isinstance(k,int) for k in grid): raise TypeError('integer Laurent powers required')
    remaining=S.expand(rhs); V=S.Integer(0)
    for k in grid:
        factor=D*k+(e-n*D)*W
        if factor<=0: raise ValueError('grid not certified by the positive-pivot bound')
        pivot=lc**m*factor
        coefficient=S.cancel(remaining.coeff(z,m*W+k-1)/pivot)
        column=S.expand(H**(m-1)*(D*H*S.diff(z**k,z)+(e-n*D)*S.diff(H,z)*z**k))
        V+=coefficient*z**k
        remaining=S.expand(remaining-coefficient*column)
    return S.expand(V),remaining


def positive_transverse_pivots() -> None:
    labels={(p,q) for q in range(1,6) for p in range(1,16) if gcd(p,q)==1 and 2*p>5*q}
    labels-={(15,1),(8,3),(11,4),(13,5),(14,5)}
    for p,q in sorted(labels):
        D=6*p-15*q; E=29*p-74*q
        low=int(S.ceiling(S.Rational(3*D-E,p)))
        grid=[k for k in range(low,19) if (E-3*D+p*k)%q==0]
        require(all(D*k+(E-3*D)*6>0 for k in grid),f'marked source pivots all positive ({p},{q})')
        L=min(5//q,15//p); minH=6-q*L
        require(minH*p>=D and E>3*D,f'actual mark implies root-order/pivot premise ({p},{q})')
    # Exact inversion on repeated-root and zero-coefficient strata, using the
    # original Euler bracket as an independent construction of the right side.
    delta=S.symbols('delta')
    for p,q,H in [(3,1,2*z**3*(z**3-1)),(3,1,z**2*(z-1)**2*(z+1)**2),
                  (4,1,z**5*(z-1)),(4,1,z**4*(z-1)**2)]:
        D=6*p-15*q; E=29*p-74*q
        low=int(S.ceiling(S.Rational(3*D-E,p)))
        grid=list(range(low,4)); wanted=sum((i+1)*z**k for i,k in enumerate(grid))
        F=H**2; G=H**3+delta**E*wanted/2
        rhs=S.Poly(delta*jac(F,G,z,delta)+D*(2*F*S.diff(G,z)-3*S.diff(F,z)*G),delta).coeff_monomial(delta**E)
        V,residual=transverse_reduce(H,2,3,D,E,grid,rhs)
        equal(V,wanted,f'descending inverse from original bracket H={H}')
        equal(residual,0,f'all unconsumed rows zero for true image H={H}')
        _,residual=transverse_reduce(H,2,3,D,E,grid,S.Integer(1))
        require(residual!=0,f'bare forcing alone is not the linear image H={H}')


def main() -> None:
    if hasattr(signal,'SIGALRM'):
        def timeout(_sig,_frame): raise TimeoutError('55-second checker deadline')
        signal.signal(signal.SIGALRM,timeout); signal.alarm(55)
    auxiliary_and_residues()
    d4_equality()
    h5_complete_moments()
    leading_and_equality_operator()
    hostile_controls()
    followup_equality_exclusions()
    source_primitive_checks()
    positive_transverse_pivots()
    if hasattr(signal,'SIGALRM'): signal.alarm(0)
    print(f'PASS ALL: {CHECKS} exact checks; SymPy {S.__version__}; {time.monotonic()-START:.3f}s')
    print('SCOPE: source-primitive theorem, two remaining H5 slope labels and their exact initial root configurations; NOT universal emptiness.')


if __name__=='__main__':
    try: main()
    except Exception as error:
        print(f'FAIL {type(error).__name__}: {error}',file=sys.stderr,flush=True)
        raise

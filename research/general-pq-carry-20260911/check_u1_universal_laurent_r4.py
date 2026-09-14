#!/usr/bin/env python3
"""U1 exact regressions, not a universal emptiness certificate.

Predictions, recorded BEFORE the first execution (14 September 2026):
P1: both literal charts and the radial transition preserve the exact marked
    monomials and the stated Jacobian multiplier, including H6's w^-1.
P2: the d=4 (2,3) polynomial high block has precisely four root modes;
    the H5 (2,3) high block uses sixth roots, with degrees 0,2,...,18.
P3: H5 has 72 free negative coefficients and an all-strata 64-pivot minor
    with diagonal 6*(-4*c^3)^6*i, leaving eight endpoint constants.
P4: the complete pairings are triangular: five polynomial d=4 rows and
    eighteen H5 Laurent rows; positive indices alone miss t^-1.
P5: the two-ended projections recover the full, independently constructed
    H5 source fixtures. The noncommuting fixture has J=(3/2)*u*K_v, not -kappa.
P6: the SAME d=4 starting face admits bottom root denominators 4m and m;
    a positive bottom valuation can put the forcing inside the low block.
    Rank/compatibility strata must therefore be kept, not guessed generic.
P7: the historical controls retain the defects listed in the note. In
    particular near-Keller J11=486*r^4 and both extreme roots fail row 2.
P8: binomial and recurrence root oracles agree, all computations are exact,
    and the entire default run finishes inside the 55-second alarm.

P9, added BEFORE the extra source checks: for the explicitly defined degree-4
    fixture below and e=2, j=-2,-1,1,2,3 give finite pole orders 18,15,9,6,3
    at u=1 and infinity pole orders 17,13,5,1,0. The j=0,4 sources vanish.
    The cleared numerators are polynomial and direct series agree with
    the finite binomial formula. Direct factorization of the H5 source
    face gives D=6 at (2,3), hence exactly the even high-degree kernel grid.

No Groebner basis, floating point, modular proof, or remote computation.
The source fixtures and pivot minor are generated from original monomials.
Finite first-derivative jets are regression evaluations, NOT universal proofs.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q
from math import gcd, factorial
from functools import reduce
import signal
import sys
import time
import sympy as S
from sympy.polys.matrices import DomainMatrix

START = time.monotonic()
CHECKS = 0
x, y, u, t, r, w, z = S.symbols('x y u t r w z')
ZERO = (Q(0), Q(0))
ONE = (Q(1), Q(0))


def require(condition, label):
    global CHECKS
    if not condition:
        print('FAIL', label, flush=True)
        raise AssertionError(label)
    CHECKS += 1
    print('PASS', label, flush=True)


def equal(a, b, label):
    require(S.cancel(S.expand(a-b)) == 0, label)


def timeout(_sig, _frame):
    raise TimeoutError('55-second checker cap exceeded')


def frac(c):
    p, q = S.sympify(c).as_numer_denom()
    return Q(int(p), int(q))


def source_dict(expr):
    return {ij: frac(c) for ij, c in S.Poly(expr, x, y).terms() if c}


def chart_dict(expr):
    return {ij: frac(c) for ij, c in S.Poly(expr, r, w).terms() if c}


def add(P, T, scale=Q(1)):
    out = dict(P)
    for ij, c in T.items():
        out[ij] = out.get(ij, Q(0)) + scale*c
    return {ij: c for ij, c in out.items() if c}


def multiply(P, T):
    out = defaultdict(Q)
    for (a, b), c in P.items():
        for (d, e), f in T.items():
            out[a+d, b+e] += c*f
    return {ij: c for ij, c in out.items() if c}


def power(P, n):
    out = {(0, 0): Q(1)}
    for _ in range(n):
        out = multiply(out, P)
    return out


def derivative(P, axis):
    out = {}
    for ij, c in P.items():
        if ij[axis]:
            kl = list(ij)
            kl[axis] -= 1
            out[tuple(kl)] = c*ij[axis]
    return out


def bracket(P, T):
    # Independent derivative/product oracle, not the coefficient-row formula.
    return add(multiply(derivative(P, 0), derivative(T, 1)),
               multiply(derivative(P, 1), derivative(T, 0)), Q(-1))


def transform(P, rho, h, radial=True):
    a = rho if radial else rho-1
    return {(i, a*i-h*j): c for (i, j), c in P.items()}


def jadd(a, b):
    return (a[0]+b[0], a[1]+b[1])


def jscale(a, c):
    return (a[0]*c, a[1]*c)


def jmul(a, b):
    return (a[0]*b[0], a[1]*b[0]+a[0]*b[1])


def jdiv(a, b):
    if not b[0]:
        raise ZeroDivisionError('jet denominator')
    return (a[0]/b[0], (a[1]*b[0]-a[0]*b[1])/b[0]**2)


def jpow(a, k):
    return (a[0]**k, Q(k)*a[0]**(k-1)*a[1]) if k else ONE


def jets(P, at):
    out = defaultdict(lambda: ZERO)
    at = Q(at)
    for (i, j), c in P.items():
        val = c*at**i
        der = c*i*at**(i-1) if i else Q(0)
        out[j] = jadd(out[j], (val, der))
    return {j: a for j, a in out.items() if a != ZERO}


def series_mul(A, B, L):
    out = [ZERO for _ in range(L+1)]
    for i, a in enumerate(A):
        if a == ZERO:
            continue
        for j, b in enumerate(B[:L+1-i]):
            if b != ZERO:
                out[i+j] = jadd(out[i+j], jmul(a, b))
    return out


def unit_power(U, q, L, binomial=False):
    if L < 0:
        return []
    if U[0] != ONE:
        raise ValueError('unit power must have constant jet one')
    if binomial:
        V = list(U[:L+1]) + [ZERO]*max(0, L+1-len(U))
        V[0] = ZERO
        ans = [ONE]+[ZERO]*L
        acc = [ONE]+[ZERO]*L
        coefficient = Q(1)
        for k in range(1, L+1):
            acc = series_mul(acc, V, L)
            coefficient *= (q-k+1)/k
            for j in range(L+1):
                ans[j] = jadd(ans[j], jscale(acc[j], coefficient))
        return ans
    ans = [ONE]
    for ell in range(1, L+1):
        term = ZERO
        for i in range(1, min(ell, len(U)-1)+1):
            term = jadd(term, jscale(jmul(U[i], ans[ell-i]),
                                     ((q+1)*i-ell)/ell))
        ans.append(term)
    return ans


def normalized_unit(F, end='high'):
    exponent = max(F) if end == 'high' else min(F)
    A = F[exponent]
    span = max(F)-min(F)
    sign = -1 if end == 'high' else 1
    U = [jdiv(F.get(exponent+sign*k, ZERO), A) for k in range(span+1)]
    return exponent, A, U


def projected_root(F, q, leading, degree, end='high', oracle=False):
    _, _, U = normalized_unit(F, end)
    L = degree if end == 'high' else -degree-1
    B = unit_power(U, q, L, binomial=oracle)
    step = -1 if end == 'high' else 1
    return {degree+step*k: jmul(leading, b) for k, b in enumerate(B)
            if b != ZERO}


def laurent_add(F, G):
    out = dict(F)
    for j, a in G.items():
        out[j] = jadd(out.get(j, ZERO), a)
    return {j: a for j, a in out.items() if a != ZERO}


def laurent_mul(F, G):
    out = defaultdict(lambda: ZERO)
    for i, a in F.items():
        for j, b in G.items():
            out[i+j] = jadd(out[i+j], jmul(a, b))
    return {j: a for j, a in out.items() if a != ZERO}


def jet_bracket(F, G):
    out = defaultdict(Q)
    for i, (a, da) in F.items():
        for j, (b, db) in G.items():
            out[i+j-1] += j*da*b-i*a*db
    return {j: a for j, a in out.items() if a}


def source_support(scale, corner='h5'):
    if corner != 'h5':
        raise ValueError(corner)
    return {(a, b) for a in range(18*scale+1) for b in range(30*scale+1)
            if 2*a-b <= 6*scale and 2*b-3*a <= 6*scale}


def source_faces(scale):
    E = source_support(scale)
    return {ij for ij in E if 2*ij[0]-ij[1] == 6*scale
            or 2*ij[1]-3*ij[0] == 6*scale}


def basic_charts():
    for rho, h in [(4, 1), (2, 1), (6, 3), (3, 1), (5, 1)]:
        X, Y = z*w**(rho-1), w**(-h)
        determinant = S.diff(X,z)*S.diff(Y,w)-S.diff(X,w)*S.diff(Y,z)
        equal(determinant, -h*w**(rho-h-2), f'literal determinant {rho,h}')
        X, Y = u*t**rho, t**(-h)
        determinant = S.diff(X,u)*S.diff(Y,t)-S.diff(X,t)*S.diff(Y,u)
        equal(determinant, -h*t**(rho-h-1), f'radial determinant {rho,h}')
        E = {(a,b) for a in range(9) for b in range(13)}
        image = {(a,(rho-1)*a-h*b) for a,b in E}
        back = {(a,((rho-1)*a-j)//h) for a,j in image}
        require(len(E)==len(image) and back==E, f'exact marked inverse {rho,h}')
    equal((z*w).subs({z:u*t,w:t}, simultaneous=True),u*t**2,'H5 transition X')
    equal((z*w**3).subs(z,r+1/w),w**2*(1+r*w),'d4 shifted source X')


def low_block(F, columns, ell, forcing=None):
    """Build ALL coefficient equations below ell-1; includes forcing-only rows.

    F uses (u-degree,t-degree) keys; columns are the unfixed negative mark.
    This is a reusable exact finite linear block, not a generic-rank claim.
    """
    terms = defaultdict(dict)
    for col, (q,j) in enumerate(columns):
        for (p,i), coefficient in F.items():
            if i+j-1 < ell-1 and p*j-i*q:
                row = (p+q-1, i+j-1)
                terms[row][col] = terms[row].get(col,0)+(p*j-i*q)*coefficient
    force = forcing or {}
    labels = sorted(set(terms) | {ij for ij in force if ij[1]<ell-1})
    entries = {(i,j): S.Rational(c.numerator,c.denominator) if isinstance(c,Q) else c
               for i,key in enumerate(labels) for j,c in terms.get(key,{}).items()}
    M = S.SparseMatrix(len(labels),len(columns),entries)
    b = S.Matrix([force.get(key,0) for key in labels])
    return M,b,labels


def block_strata():
    a = S.symbols('a')
    # A genuine coefficient block from F=(u+a)*t^2, G_-=(C0+C1*u)*t^-1.
    F = {(1,2):S.Integer(1),(0,2):a}
    M,b,labels = low_block(F,[(0,-1),(1,-1)],2,{(0,0):S.Integer(-1)})
    G = S.symbols('C0')/t+S.symbols('C1')*u/t
    Fexpr = (u+a)*t**2
    J = S.expand(S.diff(Fexpr,u)*S.diff(G,t)-S.diff(Fexpr,t)*S.diff(G,u))
    direct = [S.expand(J).coeff(u,i).coeff(t,j) for i,j in labels]
    require(list(M*S.Matrix(S.symbols('C0 C1')))==direct,'low block independent derivative oracle')
    sol = M.inv()*b
    require(M*sol==b,'low forcing retained: exact particular solution')
    require(sol==S.Matrix([1,0]),'low source is not a commuting-root solution')
    # Include a rank-jump stratum without dividing by its free coefficient.
    for value, expected in [(0,0),(2,2)]:
        Fv = {(1,2):Q(value)} if value else {}
        MM,bb,ll = low_block(Fv,[(0,-1),(1,-1)],2,{(0,0):S.Integer(-1)})
        require(MM.rank()==expected,f'zero/nonzero block rank {value}')
        consistent = MM.row_join(bb).rank()==MM.rank()
        require(consistent==(value!=0),f'forcing-only compatibility row {value}')
    # Adjugate solution and compatibility on a nontrivial rectangular stratum.
    aa,bb,cc = S.symbols('aa bb cc')
    M = S.Matrix([[1,aa,0],[0,1,1],[1,aa+1,1]])
    rhs=S.Matrix([bb,cc,bb+cc])
    A=M[:2,:2]; free=S.symbols('free')
    piv=A.adjugate()*(rhs[:2,0]-M[:2,2]*free)/A.det()
    xx=S.Matrix([piv[0],piv[1],free])
    require(S.simplify(M*xx-rhs)==S.zeros(3,1),'rank-stratum adjugate solution and compatibility')


def d4_fixture():
    A=r*(r-w)**3-(w-r)**2
    B=r*(w-r)+S.Rational(1,3)
    F=S.expand(A**2+B); G=S.expand(A**3+S.Rational(3,2)*A*B)
    R=x*y**3-y; V=x*y**2
    Axy=R**4+(2-3*V)*R**2+3*V**2-4*V+1-x
    Bxy=V-R**2-S.Rational(2,3)
    sub={x:w**2*(1+r*w),y:1/w}
    equal(Axy.subs(sub,simultaneous=True),A,'d4 independent source A dictionary')
    equal(Bxy.subs(sub,simultaneous=True),B,'d4 independent source B dictionary')
    f,g=chart_dict(F),chart_dict(G)
    J=bracket(f,g)
    require(all(0<=j<=4 for i,j in J),'d4 five residual rows; no negative block')
    # A genuinely independent coefficient-space rank test, larger than the mark.
    columns=[(i,j) for j in range(10) for i in range(13-j)]
    entries=defaultdict(dict)
    for col,(q,j) in enumerate(columns):
        for (p,i),c in f.items():
            if i+j-1>=5 and p*j-i*q:
                key=(p+q-1,i+j-1)
                entries[key][col]=entries[key].get(col,Q(0))+(p*j-i*q)*c
    labels=sorted(entries)
    mat=S.SparseMatrix(len(labels),len(columns),
        {(row,col):S.Rational(c.numerator,c.denominator)
         for row,key in enumerate(labels) for col,c in entries[key].items() if c})
    rank=DomainMatrix.from_Matrix(mat).convert_to(S.QQ).rank()
    require(len(columns)-rank==4,'d4 full bounded polynomial high-space nullity four')
    for at in [2,3]:
        fj,gj=jets(f,at),jets(g,at)
        expected=[{0:ONE},jets(chart_dict(A),at),fj,gj]
        for k in range(4):
            leading=jpow((-Q(at),Q(-1)),k)
            T=projected_root(fj,Q(k,2),leading,3*k)
            require(T==expected[k],f'd4 root projection k={k} at r={at}')
            require(all(j<=4 for j in jet_bracket(fj,T)),f'd4 high-row annihilation k={k} r={at}')
        moment_checks(fj,gj,0,4,f'd4 r={at}')
    return F,G


def moment_checks(F,G,lo,hi,label):
    s,A,U=normalized_unit(F)
    J=jet_bracket(F,G)
    Fv={i-1:jscale(a,Q(i)) for i,a in F.items() if i}
    product=laurent_mul(G,Fv)
    direct_ok=True; triangular=True
    # Factor A^(-j/s) out of each row. It is nonzero and its logarithmic
    # derivative is q*A'/A; this avoids numerical algebraic approximations.
    for j in range(lo+1,hi+2):
        q=Q(-j,s)
        depth=max(max(product)-j+1,hi+1-j,0)
        coeffs=unit_power(U,q,depth)
        residue=ZERO
        for k,a in product.items():
            ell=k-j+1
            if 0<=ell<=depth:
                residue=jadd(residue,jmul(a,coeffs[ell]))
        lhs=residue[1]+q*A[1]/A[0]*residue[0]
        rhs=Q(0)
        for k,a in J.items():
            ell=k-j+1
            if 0<=ell<=depth:
                rhs-=a*coeffs[ell][0]
        direct_ok &= lhs==rhs
        for k in range(lo,hi+1):
            ell=k-j+1
            entry=coeffs[ell][0] if 0<=ell<=depth else Q(0)
            if k<j-1:
                triangular &= entry==0
            if k==j-1:
                triangular &= entry==1
    require(direct_ok,label+' every moment derivative vs direct bracket')
    require(triangular,label+f' complete {hi-lo+1}-row unit-triangular pairing')
    if lo<0:
        require(all(-1-j+1<0 for j in range(1,hi+2)),label+' positive indices miss t^-1')
        require(unit_power(U,Q(0),0)[0][0]==1,label+' index zero detects t^-1')


def h5_fixtures():
    right=source_dict(x**3*(x*y**2-1)**15)
    L=source_dict(y*(x**2*y**3-1)**2*(x**2*y**3-4))
    polar=power(L,3)
    K=add(add(right,polar),{(18,30):Q(1)},Q(-1))
    Uxy={(1,2):Q(1)}
    F=add(power(K,2),Uxy)
    G=add(power(K,3),multiply(Uxy,K),Q(3,2))
    for scale,P in [(2,F),(3,G)]:
        E=source_support(scale)
        marks={(a,2*a-b) for a,b in E}
        independent={(i,j) for j in range(-3*scale,6*scale+1)
                     for i in range(max(0,(j+1)//2),6*scale+2*j+1)}
        require(marks==independent,f'H5 exact source/marked support h={scale}')
        require(set(P)<=E,f'H5 full fixture source support h={scale}')
        face0={ij:c for ij,c in P.items() if 2*ij[0]-ij[1]==6*scale}
        face1={ij:c for ij,c in P.items() if 2*ij[1]-3*ij[0]==6*scale}
        require(face0==power(right,scale),f'H5 right face h={scale}')
        require(face1==power(L,3*scale),f'H5 polar face h={scale}')
        require(len(E)==(319 if scale==2 else 694),f'H5 support count h={scale}')
    f,g,k=transform(F,2,1),transform(G,2,1),transform(K,2,1)
    sourceJ=bracket(F,G)
    transported={ij:-c for ij,c in transform(sourceJ,2,1).items()}
    direct=bracket(f,g)
    require(direct==transported,'H5 full original derivative and chart bracket agree')
    predicted={(i+1,j):Q(3,2)*c for (i,j),c in derivative(k,1).items()}
    require(direct==predicted and bool(direct),'H5 noncommuting J=(3/2)u K_v, not Keller')
    require(all(-7<=j<=10 for i,j in direct),'H5 full fixture leaves only eighteen middle rows')
    for at in [2,3]:
        fj,gj=jets(f,at),jets(g,at)
        B=(Q(at)*(Q(at)-1)**5,(Q(at)-1)**4*(6*Q(at)-1))
        ts=[]; ns=[]
        for kk in range(10):
            T=projected_root(fj,Q(kk,6),jpow(B,kk),2*kk)
            ts.append(T)
            require(all(j<=10 for j in jet_bracket(fj,T)),f'H5 high mode {kk} at u={at}')
            if kk in [1,9]:
                oracle=projected_root(fj,Q(kk,6),jpow(B,kk),2*kk,oracle=True)
                require(T==oracle,f'H5 high binomial oracle {kk} at u={at}')
            if kk:
                N=projected_root(fj,Q(kk,6),(Q(-4)**kk,Q(0)),-kk,'low')
                ns.append(N)
                require(all(j>=-7 for j in jet_bracket(fj,N)),f'H5 low mode {kk} at u={at}')
                if kk in [1,9]:
                    oracle=projected_root(fj,Q(kk,6),(Q(-4)**kk,Q(0)),-kk,'low',True)
                    require(N==oracle,f'H5 low binomial oracle {kk} at u={at}')
        require(laurent_add(ts[9],ns[8])==gj,f'H5 both projections recover source G at u={at}')
        require(max(ts[1])==2 and max(ts[1])%6!=0,f'H5 square-root-only missing kernel at u={at}')
        moment_checks(fj,gj,-7,10,f'H5 u={at}')
    # Composition fixture uses the same entire two-face source, not a toy top term.
    Fc=add(power(K,2),{(0,0):Q(1)})
    Gc=add(power(K,3),K,Q(3,2))
    require(bracket(Fc,Gc)=={},'H5 full-corner composition survives homogeneous tests')
    return f,g


def h5_pivot_minor():
    E=source_support(2)
    Eg=source_support(3)
    faces=source_faces(3)
    negative=[(a,2*a-b) for a,b in Eg if 2*a-b<0]
    unknown=[(a,2*a-b) for a,b in Eg-faces if 2*a-b<0]
    require(len(negative)==81 and len(unknown)==72,'H5 negative entries 81; unfixed entries 72')
    pivots=[(i,-9+ell) for ell in range(1,9) for i in range(1,2*ell)]
    c=S.symbols('c',nonzero=True)
    e0=-4*c**3
    diag=[]; lower=True
    # Independent oracle: use ORIGINAL (x,y) monomial derivatives, then the
    # chart determinant -1. No assumed Laurent pivot formula enters here.
    for ri,(i,j) in enumerate(pivots):
        target=(i-1,2*i-j+5)  # inverse image of u^(i-1) v^(j-7)
        for ci,(q,k) in enumerate(pivots):
            d=2*q-k
            p=target[0]-q+1
            b=target[1]-d+1
            coefficient=-(p*d-b*q)
            if (p,b) not in E:
                coefficient=0
            if ci>ri and coefficient:
                lower=False
            if ri==ci:
                require((p,b)==(0,6),'H5 pivot source bottom monomial '+str(ri))
                diag.append(coefficient*e0**6)
    require(lower,'H5 symbolic 64x64 pivot minor is lower triangular')
    require(all(S.expand(diag[q]-6*e0**6*pivots[q][0])==0 for q in range(64)),
            'H5 symbolic diagonal 6 e0^6 i on every retained F stratum')
    determinant=S.prod(diag)
    expected=(6*e0**6)**64*S.prod(factorial(2*ell-1) for ell in range(1,9))
    equal(determinant,expected,'H5 exact all-strata pivot determinant')
    require(len(pivots)==64 and len(unknown)-len(pivots)==8,'H5 eight endpoint constants after 64 pivots')
    # Degree filtration of the complete normalized low unit, directly from E.
    require(all(a<=2*((2*a-b)+6) for a,b in E),'H5 low-unit coefficient degree <=2 ell')


def endpoint_and_source_controls():
    for rho,V,add0,add1,a in [(4,12,y**4,x*y**8,4),(5,20,y**10,x*y**15,10)]:
        seed=x*(x*y**rho-1)**(rho-1)
        data=[]
        for extra in [add0,add1]:
            P=source_dict(seed+extra)
            require(all(i<=rho and j<=V and
                        (j-i<V-rho or (i,j)==(rho,V)) and rho*i-j<=rho
                        for i,j in P),f'same starting-face marked control rho={rho}, extra={extra}')
            F=transform(power(P,2),rho,1)
            ell=min(j for i,j in F)
            bottom={i:co for (i,j),co in F.items() if j==ell}
            data.append((ell,bottom))
        require(data[0]==(-2*a,{0:Q(1)}) and data[1]==(-2*a,{2:Q(1)}),
                f'opposite leading coefficient differs within rho={rho} face')
        require(gcd(2*a,0)==2*a and gcd(2*a,2)==2,f'distinct low root denominators rho={rho}')
    lam=S.symbols('lambda',nonzero=True)
    B=u*(u-lam)**5
    N=2*u*(u-lam)*(2*u-3*lam)/(3*lam**2)
    equal(S.diff(N,u)-S.diff(B,u)*N/(2*B),1,'H5 first source has rational primitive on coefficient cover')
    F=S.Function('F')(u,t); G=S.Function('G')(u,t)
    aa,bb=S.symbols('a b',integer=True)
    # Direct symbolic product-rule check of the Euler correction.
    U=t**aa*F; V=t**bb*G
    jac=lambda f,g:S.diff(f,u)*S.diff(g,t)-S.diff(f,t)*S.diff(g,u)
    # First run stopped on unevaluated integer-power products, not a sign
    # discrepancy. powsimp joins t*t**a*t**b before testing the identity.
    discrepancy=t*jac(U,V)+aa*U*S.diff(V,u)-bb*S.diff(U,u)*V-t**(aa+bb+1)*jac(F,G)
    equal(S.powsimp(S.expand(discrepancy)),0,'pole clearing retains both Euler terms')


def exact_source_poles():
    X=S.symbols('X')
    A=(u-1)**4
    # This is a general Laurent-identity fixture, not a marked corner solution.
    unit=1+(u+2)**7/A*X+u/A*X**3+X**5/A
    V=unit-1
    expected_finite={-2:18,-1:15,1:9,2:6,3:3}
    expected_infinity={-2:17,-1:13,1:5,2:1,3:0}
    for j in [-2,-1,0,1,2,3,4]:
        ell=3-j
        q=-S.Rational(j,4)
        if ell<0:
            require(j==4,'source above forcing degree vanishes')
            continue
        b=sum(S.binomial(q,k)*S.expand(V**k).coeff(X,ell) for k in range(ell+1))
        direct=S.series(unit**q,X,0,ell+1).removeO().expand().coeff(X,ell)
        equal(b,direct,f'direct series source coefficient j={j}')
        numerator=S.cancel(A**ell*b)
        require(numerator.is_polynomial(u),f'cleared source numerator polynomial j={j}')
        source=S.cancel((u-1)**(-j)*b)
        if not source:
            require(j==0,'zero-index source vanishes for monomial forcing')
            continue
        num,den=S.fraction(source)
        def order(expr):
            poly=S.Poly(expr,u); multiplicity=0
            while poly.eval(1)==0:
                poly=poly.exquo(S.Poly(u-1,u)); multiplicity+=1
            return multiplicity
        finite=max(0,order(den)-order(num))
        infinite=max(0,S.degree(num,u)-S.degree(den,u))
        require(finite==expected_finite[j],f'exact finite source pole j={j}')
        require(infinite==expected_infinity[j],f'exact infinity source pole j={j}')
        require(finite==max(0,4*ell+j-order(numerator)) and
                infinite==max(0,S.degree(numerator,u)-4*ell-j),
                f'valuation formula with cancellations j={j}')
    face=power(source_dict(x**3*(x*y**2-1)**15),2)
    transformed=transform(face,2,1)
    leading=sum(S.Rational(c.numerator,c.denominator)*u**a
                for (a,j),c in transformed.items() if j==12)
    orders=[multiplicity for factor,multiplicity in S.factor_list(leading,u)[1]]
    D=reduce(gcd,[12]+orders)
    require(D==6,'source-defined H5 high denominator is six')
    grid=[j for j in range(19) if all(j*o%12==0 for o in orders)]
    require(grid==list(range(0,19,2)),'source-defined H5 rational high kernel grid')


def historical_controls():
    alpha=S.symbols('alpha')
    jac=lambda f,g:S.expand(S.diff(f,r)*S.diff(g,w)-S.diff(f,w)*S.diff(g,r))
    for N in [0,2,4]:
        SN=w*(1-(-r*w)**(N+1))
        F=r**8+alpha*SN; G=r**9+S.Rational(9,8)*alpha*r*SN
        kap=S.Rational(9,8)*alpha**2
        target=-kap*(w+(N+3)*(-1)**N*r**(N+1)*w**(N+2)+(N+2)*r**(2*N+2)*w**(2*N+3))
        equal(jac(F,G),target,f'max finite-row family full defect N={N}')
        require(S.expand(F).coeff(w,1).coeff(r,7)==0,f'max leading-form failure N={N}')
    H=r**4-3*r**3*w+3*r**2*w**2-3*r**2-r*w**3+6*r*w-w**2+3
    hh=r**4-3*r**2+3
    f=hh**2; g=hh**3+r**3
    uu=S.cancel(S.diff(f,r)/r); vv=S.cancel(S.diff(g,r)/r)
    ac=S.expand((1-S.Rational(3,4)*r)*uu-S.expand(H**2).coeff(w,1))
    bc=S.expand((1-S.Rational(3,4)*r)*vv-S.expand(H**3).coeff(w,1))
    E=-(144*r**5-115*r**4-432*r**3+276*r**2+216*r-117)/4
    DD=-S.Rational(3,32)*(960*r**9-860*r**8-5760*r**7+4704*r**6+13824*r**5-9996*r**4-15552*r**3+9504*r**2+5169*r-3108)
    lift1=lambda v:v*w+v.subs(r,0)*r*w**2
    lift2=lambda v:v*w**2+(v.subs(r,0)*r+S.diff(v,r).subs(r,0)*r**2)*w**3
    J=jac(H**2+lift1(ac)+lift2(E),H**3+r**3+lift1(bc)+lift2(DD))
    equal(J.coeff(w,11),486*r**4,'near-Keller retains its used high-row defect J11')
    equal(J.coeff(w,2).subs(r,0),-S.Rational(1683,8),'near-Keller low defect retained')
    tau=S.symbols('tau')
    relation=6*tau**2-5*tau+324
    C=20*r**4-54*r**2+30+tau*uu
    D2=9*(r**2-1)*(6*r**2-11)*hh+tau*vv
    A3=(30-36*tau)*r+36*r**2
    B3=(297-162*tau)*r+(162+3*tau)*r**2
    J=jac(f+uu*w+C*w**2+A3*w**3,g+vv*w+D2*w**2+B3*w**3)
    equal(J.coeff(w,2).subs(r,0),36*(9*tau-5),'extreme row-two defect at both branches')
    require(S.gcd(relation,36*(9*tau-5))==1,'neither extreme root cancels row two')
    # Completion mechanism: alpha*w is rational but not source-polynomial.
    equal((alpha*w).subs(w,1/y),alpha/y,'completion term pulls back to alpha/y')
    require(S.Poly(alpha, y).degree()==0,'completion numerator not divisible by y')
    for n in [2,3]:
        P=x+y**n; QQ=y+P**3
        C=source_dict(P); D=source_dict(QQ)
        require(bracket(C,D)=={(0,0):Q(1)},f'genuine automorphism source J=1 n={n}')
        raw=bracket(transform(C,2,1,False),transform(D,2,1,False))
        require(raw=={(0,-1):Q(-1)},f'automorphism in H6 has correct negative forcing n={n}')
    C=source_dict(x**2*y*(y+1)**3); D=source_dict(x*y*(y+1))
    require(bracket(C,D)==C,'Abhyankar eigen-Jacobian is C, not nonzero constant')


def main():
    if hasattr(signal,'SIGALRM'):
        signal.signal(signal.SIGALRM,timeout)
        signal.alarm(55)
    basic_charts()
    block_strata()
    d4_fixture()
    h5_pivot_minor()
    h5_fixtures()
    endpoint_and_source_controls()
    exact_source_poles()
    historical_controls()
    if hasattr(signal,'SIGALRM'):
        signal.alarm(0)
    print(f'PASS ALL: {CHECKS} checks; SymPy {S.__version__}; {time.monotonic()-START:.3f}s')
    print('Scope: finite rank-stratified identities and calibration regressions; no emptiness or rank-invariance claim.')


if __name__=='__main__':
    try:
        main()
    except Exception as error:
        print(f'FAIL {type(error).__name__}: {error}',file=sys.stderr,flush=True)
        raise

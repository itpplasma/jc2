#!/usr/bin/env python3
"""Exact regressions; not an all-b proof. SymPy only, no Groebner bases.
Predictions, fixed before computation:
P1: direct Jacobians give the scaling W=m*lambda*f*g'-mu*f'*g.
P2: the two b=3,j=2 roots yield polynomial leading faces with J=eta*r,
    but both fail the COMPLETE source eta*(r+v) by -eta*v.
P3: the central coefficient orders add to one; the all-regular and
    source-dominated alternatives have the stated strict integer gaps.
The manuscript proves the universal statements; these are independent
coefficient/Jacobian oracles. Every test raises on failure.
"""
from __future__ import annotations
import time
from math import gcd
import sympy as S

START = time.perf_counter()
COUNT = 0
r, v, z, t = S.symbols('r v z t')

def check(name: str, condition: bool) -> None:
    global COUNT
    if not bool(condition):
        raise AssertionError('FAIL ' + name)
    COUNT += 1
    print('PASS ' + name)

def jac(f: S.Expr, g: S.Expr, x: S.Symbol, y: S.Symbol) -> S.Expr:
    return S.expand(S.diff(f, x)*S.diff(g, y)-S.diff(f, y)*S.diff(g, x))

def coeff_power(poly: S.Expr, exponent: S.Expr, length: int) -> list[S.Expr]:
    # Independent binomial expansion from the definition, not an ODE recurrence.
    u = S.Poly(S.expand(poly-1), t, domain="EX")
    power = S.Poly(1, t, domain="EX")
    acc = S.Poly(1, t, domain="EX")
    for j in range(1, length+1):
        power = power*u
        power = S.Poly.from_dict({mon: c for mon, c in power.terms()
                                 if mon[0] <= length}, t, domain="EX")
        acc += power.mul_ground(S.binomial(exponent, j))
    return [S.factor(acc.nth(j)) for j in range(length+1)]

def physical(poly: S.Expr, degree: int, b: int, lam: S.Rational) -> S.Expr:
    ans = 0
    for (i,), a in S.Poly(poly, z).terms():
        power = (b+lam)*i-degree*lam
        if power.q != 1:
            raise ValueError('nonintegral physical lattice')
        ans += a*r**i*v**int(power)
    return S.expand(ans)

def initial_checks() -> None:
    for b, m, n, lam in [(3,5,7,S.Rational(1,2)),
                         (4,7,18,S.Rational(1,2)),
                         (5,9,33,S.Rational(1,2))]:
        # Lattice-compatible arbitrary faces; no source identity is assumed.
        q = int(lam.q)
        f = z**m+2*z**(m-q)+3*z**(m-2*q)
        g = z**n+5*z**(n-q)+7*z**(n-2*q)
        F, G = physical(f,m,b,lam), physical(g,n,b,lam)
        W = S.expand(lam*(m*f*S.diff(g,z)-n*S.diff(f,z)*g))
        for (i,), c in S.Poly(W,z).terms():
            exponent = b-1-(m+n-1)*lam+(b+lam)*i
            check(f'scaling exponent b={b},i={i}', exponent.q == 1)
        expected = sum(c*r**i*v**int(b-1-(m+n-1)*lam+(b+lam)*i)
                       for (i,),c in S.Poly(W,z).terms())
        check(f'direct physical Jacobian b={b}', S.expand(jac(F,G,r,v)-expected)==0)
    for x in [S.Rational(1,5), S.Rational(2,5)]:
        c = coeff_power(1+t+x*t*t,S.Rational(7,5),5)
        check(f'b3 c4 zero x={x}', c[4]==0)
        check(f'b3 c5 nonzero x={x}', c[5]!=0)
        f = z**5+z**3+x*z
        g = z**7+c[1]*z**5+c[2]*z**3+c[3]*z
        F,G = physical(f,5,3,S.Rational(1,2)),physical(g,7,3,S.Rational(1,2))
        eta = -x*c[3]
        check(f'both faces descend x={x}', F.is_polynomial(r,v) and G.is_polynomial(r,v))
        check(f'leading source x={x}', S.expand(jac(F,G,r,v)-eta*r)==0)
        check(f'full-source hostile control x={x}', S.expand(jac(F,G,r,v)-eta*(r+v))==-eta*v)
        check(f'central orders 1,0 x={x}', S.Poly(F,r).nth(1)==x*v and S.Poly(G,r).nth(1)==c[3])
    for b in range(3,13):
        C = b*(b-1)-1
        for m in range(2,b+1):
            q = b-m-1
            check(f'regular-stratum strict gap b={b},m={m}', q<0 or C>b*q)
        for n in range(3,14):
            for m in range(2,n):
                if b>m+n or gcd(m,n)>1:
                    continue
                lam = S.Rational(C,m+n-b+1)
                for a in range(1,b-1):
                    c=b-1-a
                    eF=b*a-(m-a)*lam
                    eG=b*c-(n-c)*lam
                    check(f'order sum b={b},m={m},n={n},a={a}', eF+eG==1)
    try:
        physical(z**5+z**2,5,3,S.Rational(1,2))
    except ValueError:
        check('integrality bridge rejects fractional coefficient',True)
    else:
        check('integrality bridge rejects fractional coefficient',False)
    # Named algebraic controls, computed rather than treated as hypotheses.
    C=r*r*v*(v+1)**3; D=r*v*(v+1)
    check('Abhyankar J=C not prescribed source',S.expand(jac(C,D,r,v)-C)==0)
    H=r*v**3+1
    check('composition has zero Jacobian',jac(H**2,H**3,r,v)==0)
    P=r+v**3; Q=v+P**2
    check('automorphism has constant source, not shifted source',jac(P,Q,r,v)==1)

if __name__=='__main__':
    initial_checks()
    elapsed=time.perf_counter()-START
    check('runtime below 60 seconds',elapsed<60)
    print(f'PASS ALL {COUNT} checks; {elapsed:.3f} s')

# Checkpoint 2 predictions: (5.1) equals direct central-order enumeration;
# b=3 has only (2q+1,3q+1); b=4 and b=5 have precisely the displayed
# congruence restrictions; the P=5,b=8 label must NOT be lost.
def labels(b: int) -> list[tuple[int,int,int,int,int,int]]:
    C=b*(b-1)-1
    result=[]
    for a in range(1,b-1):
        c=b-1-a
        for e in (0,1):
            for p in S.divisors(C):
                if (b*a-e)%p or (b*c-1+e)%p:
                    continue
                k=(b*a-e)//p; ell=(b*c-1+e)//p
                if c>a or (c==a and e==1):
                    result.append((a,c,e,int(p),int(k),int(ell)))
    return result

def arithmetic_checks() -> None:
    N=100
    for b in range(3,17):
        C=b*(b-1)-1
        direct=set()
        for m in range(2,N):
            for n in range(m+1,N+1):
                if b>m+n or gcd(m,n)!=1:
                    continue
                d=m+n-b+1
                for a in range(1,min(m,b-1)):
                    c=b-1-a
                    if not 1<=c<n:
                        continue
                    numerator=b*a*d-(m-a)*C
                    if numerator in (0,d):
                        direct.add((m,n))
        produced=set()
        for a,c,e,p,k,ell in labels(b):
            for q in range(1,N+1):
                m,n=k*q+a,ell*q+c
                if n<=N and gcd(p,q)==gcd(m,n)==1:
                    produced.add((m,n))
        check(f'direct central orders vs labels b={b}',direct==produced)
    check('b3 complete label',labels(3)==[(1,1,1,1,2,3)])
    check('b4 complete labels',labels(4)==[(1,2,0,1,4,7),(1,2,1,1,3,8)])
    check('b5 complete labels',labels(5)==[(1,3,0,1,5,14),(1,3,1,1,4,15),(2,2,1,1,9,10)])
    for q in range(1,61):
        check(f'b4 parity q={q}',(gcd(3*q+1,8*q+2)==1)==(q%2==0))
        check(f'b5 mod3 q={q}',(gcd(4*q+1,15*q+3)==1)==(q%3!=2))
        check(f'b5 parity q={q}',(gcd(9*q+2,10*q+2)==1)==(q%2==1))
    check('nonunit numerator P retained',(2,5,1,5,3,8) in labels(8))
    check('b>m example is arithmetically admissible',gcd(5,13)==1 and 8>5 and 8<=5+13)

if __name__=='__main__':
    arithmetic_checks()
    elapsed=time.perf_counter()-START
    check('checkpoint 2 runtime below 60 seconds',elapsed<60)
    print(f'PASS ALL {COUNT} checks through checkpoint 2; {elapsed:.3f} s')

# Checkpoint 3 predictions (recorded before these computations):
# P4: independently differentiated local polynomials agree with the
# compressed profile ODE, including zero middle-coefficient strata.
# P5: the ODE/tail triangular multipliers are exactly m*j, with eta=m*C*beta_N.
# P6: the b=3 quadratic and its two roots have the stated nonzero resultant.
# P7: a rational regular-F control satisfies the leading source but fails
# the polynomial G budget; the completion bounds retain both physical faces.
def profile_equations(b: int, a: int, e: int, p: int, q: int) -> dict:
    """Exact T9 input constructor, no solving and no generic specialization.

    Return beta[L+1:N], x_K*beta_L*beta_N, and the source coefficient.
    For profile existence ONLY, callers may set x_K=1 and saturate beta_N.
    Full-source completion must retain all coefficients and original marks.
    """
    c=b-1-a
    if min(b-2,a,c,p,q)<1 or e not in (0,1):
        raise ValueError('invalid discrete label')
    if (b*a-e)%p or (b*c-1+e)%p:
        raise ValueError('P divisibility fails')
    k=(b*a-e)//p; ell=(b*c-1+e)//p
    m,n=k*q+a,ell*q+c
    if not (2<=m<n and b<=m+n and gcd(p,q)==gcd(m,n)==1):
        raise ValueError('scope or gcd condition fails')
    xs=S.symbols(f'x1:{k+1}')
    A=1+sum(x*t**i for i,x in enumerate(xs,1))
    beta=coeff_power(A,S.Rational(n,m),k+ell)
    return {'b':b,'m':m,'n':n,'K':k,'L':ell,'P':p,'Q':q,
            'variables':xs,'A':A,'beta':beta,
            'equations':beta[ell+1:k+ell],
            'nonzero':xs[-1]*beta[ell]*beta[k+ell],
            'eta':m*(b*(b-1)-1)*beta[k+ell]}

def completion_bounds(b: int, degree: int, p: int, q: int) -> list[tuple[int,int,int]]:
    """All lower-coefficient intervals in (8.1); top coefficient is fixed."""
    if min(b,degree,p,q)<1:
        raise ValueError('positive parameters required')
    return [(i,max(0,-(-((b*q+p)*i-degree*p)//q)),b*degree-1)
            for i in range(degree)]

def profile_checks() -> None:
    cases=[(3,1,1,1,2),(4,1,0,1,1),(4,1,1,1,2),(8,2,1,5,1)]
    for b,a,e,p,q in cases:
        c=b-1-a; k=(b*a-e)//p; ell=(b*c-1+e)//p
        m,n=k*q+a,ell*q+c; N=k+ell
        for tag,A in [('dense',1+sum((h+1)*t**h for h in range(1,k+1))),
                      ('zero-middle',1+t**k)]:
            beta=coeff_power(A,S.Rational(n,m),N)
            B0=sum(beta[h]*t**h for h in range(ell+1))
            D=S.Poly(S.expand(n*S.diff(A,t)*B0-m*A*S.diff(B0,t)),t)
            f=S.expand(z**m*A.subs(t,z**(-q)))
            g=S.expand(z**n*B0.subs(t,z**(-q)))
            W=S.expand(S.Rational(p,q)*(m*f*S.diff(g,z)-n*S.diff(f,z)*g))
            independent=sum(p*coef*z**(m+n-1-q*(i+1))
                            for (i,),coef in D.terms())
            check(f'profile derivative b={b},a={a},e={e},{tag}',S.expand(W-independent)==0)
            check(f'profile initial ODE rows b={b},e={e},{tag}',all(D.nth(i)==0 for i in range(ell)))
            AP=S.Poly(A,t)
            for j in range(ell+1,N+1):
                predicted=m*j*beta[j]+sum((m*h-n*(j-h))*AP.nth(j-h)*beta[h]
                                          for h in range(ell+1,j))
                check(f'tail/ODE triangular j={j},b={b},e={e},{tag}',S.expand(D.nth(j-1)-predicted)==0)
            F,G=physical(f,m,b,S.Rational(p,q)),physical(g,n,b,S.Rational(p,q))
            check(f'profile lift polynomial b={b},e={e},{tag}',F.is_polynomial(r,v) and G.is_polynomial(r,v))
            for degree,H in [(m,F),(n,G)]:
                bounds=dict((i,(lo,hi)) for i,lo,hi in completion_bounds(b,degree,p,q))
                for (ri,vi),coef in S.Poly(H,r,v).terms():
                    if ri==degree:
                        check(f'completion top b={b},degree={degree},{tag}',vi==b*degree and coef==1)
                    else:
                        lo,hi=bounds[ri]
                        check(f'completion bound b={b},degree={degree},i={ri},{tag}',lo<=vi<=hi)
    nu,x,j=S.symbols('nu x j')
    beta=[S.factor(S.expand_func(y)) for y in coeff_power(1+t+x*t*t,nu,5)]
    quadratic=x*x+(nu-2)*x+(nu-2)*(nu-3)/12
    check('quadratic derived from binomial definition',S.expand(beta[4]-nu*(nu-1)*quadratic/2)==0)
    res=S.factor(S.resultant(beta[4],beta[5],x))
    resj=j**4*(j+1)**2*(3*j+1)**4*(3*j+2)*(4*j+1)/(43200*(2*j+1)**14)
    check('all-j resultant identity',S.factor(res.subs(nu,(3*j+1)/(2*j+1))-resj)==0)
    qj=S.factor(quadratic.subs(nu,(3*j+1)/(2*j+1)))
    for sign in [-1,1]:
        root=((j+1)+sign*S.sqrt((j+1)/3))/(2*(2*j+1))
        check(f'both roots symbolic sign={sign}',S.simplify(qj.subs(x,root))==0)
    # The source coefficient identity is checked modulo the exact quadratic,
    # so both roots, not a selected embedding, are checked simultaneously.
    nval=S.Rational(7,5)
    bv=[S.factor(y.subs(nu,nval)) for y in beta]
    check('eta=m*C*beta_N at both b3 roots',
          S.rem(S.Poly(-x*bv[3]-25*bv[5],x),S.Poly(bv[4],x)).is_zero)
    F=r**5*v**40; G=r**13*v**104+r**2/v**39
    check('regular-F rational control leading source',jac(F,G,r,v)==-275*r**6)
    check('regular-F rational control rejected by G descent',not G.is_polynomial(r,v))
    # Nonunit epsilon is independent of the local profile calculation.
    xval=S.Rational(1,5); cv=coeff_power(1+t+xval*t*t,S.Rational(7,5),5)
    F=physical(z**5+z**3+xval*z,5,3,S.Rational(1,2)).subs(r,2*r)
    G=physical(z**7+cv[1]*z**5+cv[2]*z**3+cv[3]*z,7,3,S.Rational(1,2)).subs(r,2*r)
    check('epsilon source scaling from direct Jacobian',jac(F,G,r,v)==-4*xval*cv[3]*r)

if __name__=='__main__':
    profile_checks()
    elapsed=time.perf_counter()-START
    check('complete checker runtime below 60 seconds',elapsed<60)
    print(f'PASS ALL {COUNT} checks through checkpoint 3; {elapsed:.3f} s')

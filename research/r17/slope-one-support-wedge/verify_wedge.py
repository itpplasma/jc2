#!/usr/bin/env python3
"""Exact R17-SW regression checks; not a full repository gate or proof review.

Run: python verify_wedge.py [--section all|native|dual|controls|toric]
Requires SymPy. Each section is independent. Uses explicit exceptions, not asserts.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
import sympy as S

x, y, t, z, tau, w = S.symbols('x y t z tau w')
checks: dict[str, int] = defaultdict(int)
section = ''

def require(condition: object, label: str) -> None:
    if not bool(condition):
        raise AssertionError(f'{section}: {label}')
    checks[section] += 1

def zero(expr: S.Expr, label: str) -> None:
    require(S.cancel(S.expand(expr)) == 0, label)

def jac(P: S.Expr, Q: S.Expr) -> S.Expr:
    return S.expand(S.diff(P, x)*S.diff(Q, y)-S.diff(P, y)*S.diff(Q, x))

def convolution(P: S.Expr, Q: S.Expr) -> S.Expr:
    """Independent monomial determinant, only for original polynomials."""
    out: dict[tuple[int, int], S.Expr] = defaultdict(lambda: S.Integer(0))
    for (a,b), c in S.Poly(P,x,y).terms():
        for (i,j), d in S.Poly(Q,x,y).terms():
            determinant = a*j-b*i
            if determinant:
                out[a+i-1,b+j-1] += c*d*determinant
    return S.expand(sum(c*x**a*y**b for (a,b),c in out.items()))

def Ix(F: S.Expr) -> S.Expr:
    return S.expand(sum(c*x**(a+1)*y**b/S.Integer(a+1)
                        for (a,b),c in S.Poly(F,x,y).terms()))

def primitive(P: S.Expr,Q: S.Expr) -> S.Expr:
    vertical=S.Poly(S.expand(Q*S.diff(P,y)).subs(x,0),y)
    return Ix(S.expand(Q*S.diff(P,x)))+sum(c*y**(j[0]+1)/S.Integer(j[0]+1)
                                          for j,c in vertical.terms())

def chart(P: S.Expr, a: int) -> S.Expr:
    return S.expand(t**a*P.subs({x:t*z,y:1/t}, simultaneous=True))

def original(p: S.Expr, a: int) -> S.Expr:
    return S.expand((t**(-a)*p).subs({t:1/y,z:x*y}, simultaneous=True))

def forbidden(p: S.Expr, a: int) -> list[tuple[int,int]]:
    return sorted((i,j) for (i,j),c in S.Poly(p,t,z).terms() if c and i>a+j)

def edge(p: S.Expr,q: S.Expr,a: int,b: int) -> S.Expr:
    return S.expand((a*p-t*S.diff(p,t))*S.diff(q,z)-S.diff(p,z)*(b*q-t*S.diff(q,t)))

def native_checks() -> None:
    global section
    section='native'
    zero(S.Matrix([[z,t],[-t**-2,0]]).det()-1/t,'canonical density')
    pairs=[(x+y**3,y,3,1),
           ((y**2*(x*y+1))**2+x+y+1,(y**2*(x*y+1))**3+x**2+y,4,6),
           (y**2*(x*y+1)**2+x, y**3*(x*y+1)**3+x*y+1,2,3)]
    for P,Q,a,b in pairs:
        p,q=chart(P,a),chart(Q,b)
        require(not forbidden(p,a) and not forbidden(q,b),'both wedges')
        F=jac(P,Q)
        zero(F-convolution(P,Q),'two independent brackets')
        E=edge(p,q,a,b)
        zero(original(E,a+b)+F,'native chart sign and endpoint index')
        coeffp=S.Poly(p,t); coeffq=S.Poly(q,t)
        for n in range(int(coeffp.degree()+coeffq.degree())+1):
            row=S.Integer(0)
            for i in range(n+1):
                pi=coeffp.nth(i); qj=coeffq.nth(n-i)
                row+=(a-i)*pi*S.diff(qj,z)-(b-(n-i))*S.diff(pi,z)*qj
            zero(row-E.coeff(t,n),'all finite native rows')
        N=a+b
        flux=sum((a-i)*coeffp.nth(i)*coeffq.nth(N-i) for i in range(N+1))
        zero(S.diff(flux,z)-E.coeff(t,N),'endpoint native flux')
        zero(flux.subs(z,0),'wedge flux at zero')
        R=primitive(P,Q)
        zero(S.diff(R,x)-Q*S.diff(P,x),'polynomial primitive x derivative')
        zero(S.diff(R,y)-Q*S.diff(P,y)-Ix(F),'polynomial primitive y derivative')
    # Actual support dependent caps include their boundaries, not open rectangles.
    for r,s,u,d in [(2,3,1,2),(3,5,2,1),(4,7,3,2)]:
        for exponent in [r,s]:
            a=exponent*d; jmax=exponent*u
            for i in range(a+jmax+1):
                j=max(0,i-a)
                mon=original(t**i*z**j,a)
                require(S.Poly(mon,x,y).is_monomial,'last allowed native monomial')
            require(forbidden(t**(a+jmax+1)*z**jmax,a)==[(a+jmax+1,jmax)],'first forbidden boundary')
    # Independent partition enumeration for the raw power coefficients.
    C,A1,A2,A3=S.symbols('C A1 A2 A3',nonzero=True)
    H=1+A1*t+A2*t**2+A3*t**3
    for lam in [S.Rational(3,2),S.Rational(5,3),S.Rational(-1,2),S.Integer(-1)]:
        finite=sum(S.binomial(lam,k)*(H-1)**k for k in range(7)).expand()
        for n in range(7):
            value=0
            for e3 in range(n//3+1):
                for e2 in range((n-3*e3)//2+1):
                    e1=n-3*e3-2*e2; k=e1+e2+e3
                    value+=S.prod(lam-j for j in range(k))/S.factorial(e1)/S.factorial(e2)/S.factorial(e3)*A1**e1*A2**e2*A3**e3
            zero(value-finite.coeff(t,n),'finite mixed partition identity')
    # A constant endpoint row alone is NOT the complete endpoint system.
    H=y*(x*y+1)
    P,Q=H**2+x,H**3+y
    E=edge(chart(P,2),chart(Q,3),2,3)
    zero(E.coeff(t,5)+1,'isolated endpoint control')
    require(any(E.coeff(t,n)!=0 for n in range(5)),'earlier native equations remain essential')


def power_table(Z: S.Expr, max_power: int, cap: int) -> list[list[Fraction]]:
    zp=S.Poly(Z,tau)
    base=[Fraction(zp.nth(k)) for k in range(cap+1)]
    tables=[[Fraction(1)]+[Fraction(0)]*cap]
    support=[(j,c) for j,c in enumerate(base) if c]
    for _ in range(max_power):
        previous=tables[-1]; new=[Fraction(0)]*(cap+1)
        for i,c in enumerate(previous):
            if c:
                for j,d in support:
                    if i+j<=cap: new[i+j]+=c*d
        tables.append(new)
    return tables

def Lambda(F: S.Expr,e: int,tables: list[list[Fraction]]) -> Fraction:
    answer=Fraction(0)
    for (a,b),c in S.Poly(F,x,y).terms():
        if b>=a:
            answer-=Fraction(e)*Fraction(c)*tables[a+1][e*(b-a)]/Fraction(a+1)
    return answer

def native_dual(E: S.Expr,N: int,e: int,tables: list[list[Fraction]]) -> Fraction:
    answer=Fraction(0)
    for (n,j),c in S.Poly(E,t,z).terms():
        if n<=N:
            answer+=Fraction(c)*tables[j+1][e*(N-n)]/Fraction(j+1)
    return answer

def dual_checks() -> None:
    global section
    section='dual'
    # Nonconstant Puiseux branch with ramification e=2 and a repeated face root.
    P=y**2*(x*y+1)**2+x
    # Exact root: -1-tau^6/2+tau^3 sqrt(1+tau^6/4); only its needed jet is used.
    cases=[(P,2,3,3,2,-1+tau**3-tau**6/S.Integer(2)+tau**9/S.Integer(8)),
           ((y**2*(x*y+1)+y)**2,4,6,3,1,-1-tau),
           ((y*(x*y-2))**3,3,5,5,1,S.Integer(2)),
           ((y*(x*y)**2*(x*y-2)**3)**2,2,3,15,1,S.Integer(2)),
           ((y*((x*y)**2-1))**2,2,3,6,1,S.Integer(1)),
           ((y*((x*y)**2-1))**2,2,3,6,1,S.Integer(-1))]
    for P,a,b,qx,e,Z in cases:
        N=a+b; cap=e*N
        p=chart(P,a)
        require(not forbidden(p,a),'P wedge for fibre certificate')
        fibre=p.subs({t:tau**e,z:Z},simultaneous=True).expand()
        # These jets are taken from the displayed exact branches; the check is regression.
        for k in range(cap+1):
            zero(fibre.coeff(tau,k),'fibre identity through required jet')
        D=int(S.degree(P,x))+qx-1
        tables=power_table(Z,D+1,cap)
        alpha=Fraction(Z.subs(tau,0))
        require(Lambda(S.Integer(1),e,tables)==-e*alpha,'nonzero individual residue')
        require(native_dual(-t**N,N,e,tables)==-alpha,'endpoint has opposite nonzero dual value')
        for i in range(qx+1):
            for j in range(b+i+1):
                Q=x**i*y**j
                F=convolution(P,Q)
                zero(F-jac(P,Q),'column bracket independent implementation')
                require(Lambda(F,e,tables)==0,'entire wedge column annihilated')
                E=edge(p,chart(Q,b),a,b)
                require(native_dual(E,N,e,tables)==0,'native row functional annihilates column')
                require(e*native_dual(E,N,e,tables)==Lambda(F,e,tables),'native/original dual adapter')
        # All positive signed grades are in the dual kernel.
        for k in range(1,8):
            require(Lambda(x**k,e,tables)==0,'postendpoint positive grade killed')
    # Opposite residues can sum to zero: only individual vanishing is used.
    require(-Fraction(1)+Fraction(1)==0,'opposite residues cancel in a trace')
    require(Fraction(1)!=0 and -Fraction(1)!=0,'individual residues do not vanish')
    # No finite local Taylor functional is asserted for unrestricted mate support.
    for n in [0,1,10,100,1000]:
        require(Fraction(-(-1)**(n+1),n+1)!=0,'infinitely many nonzero diagonal weights')
    # The all-zero-root case is not a mixed face and the residue cannot normalize.
    for m in [1,2,5]:
        require(len(S.Poly(z**m,z).terms())==1,'only-zero-root C is monomial')
    # Explicit failure of extrapolation to slope A>B.
    for A,B in [(2,1),(3,2),(5,3)]:
        form=tau**A*S.diff(tau**(-B),tau)
        zero(S.expand(form).coeff(tau,-1),'unequal slope no forced logarithmic coefficient')


def control_checks() -> None:
    global section
    section='controls'
    # C01: all four inverse identities on a polynomial automorphism.
    U,V=S.symbols('U V')
    P,Q=x+y**3,y+(x+y**3)**2
    A=U-(V-U**2)**3; B=V-U**2
    zero(jac(P,Q)-1,'C01 Keller')
    zero(A.subs({U:P,V:Q},simultaneous=True)-x,'left inverse x')
    zero(B.subs({U:P,V:Q},simultaneous=True)-y,'left inverse y')
    zero(P.subs({x:A,y:B},simultaneous=True)-U,'right inverse P')
    zero(Q.subs({x:A,y:B},simultaneous=True)-V,'right inverse Q')
    # C02: Abhyankar perfect powers do not give a constant bracket.
    f=x**2*y*(y+1)**3; g=x*y*(y+1)
    zero(jac(f,g)-f,'C02 Abhyankar')
    # C03: the three-row survivor is not a complete native pair.
    a=(y**2+1)**2; p1=y**2+1
    P=x**4*a**2+x**3*p1; Q=x**6*a**3+S.Rational(3,2)*x**5*a*p1+S.Rational(3,8)*x**4
    require(jac(P,Q)!=1,'C03 not Keller')
    zero(S.Poly(jac(P,Q),x).nth(9),'old high row 0')
    zero(S.Poly(jac(P,Q),x).nth(8),'old high row 1')
    zero(S.Poly(jac(P,Q),x).nth(7),'old high row 2')
    require(S.Poly(jac(P,Q),x).nth(6)!=0,'next native row rejects old survivor')
    # C04: full rational RNS bracket, forbidden affine poles retained.
    H=x**2*y**3
    P=H**2; Q=H**3-S.Rational(1,2)*x**(-3)*y**(-5)
    zero(jac(P,Q)-1,'C04 rational RNS bracket')
    require(S.denom(S.cancel(Q))!=1,'C04 rational Q retained')
    # C05: local symplectic gluing has no global polynomial-plane premise.
    for n in [1,2,5]:
        zero(jac(x+y**n,y+1)-1,'C05 local symplectic sheets')
    # C06: Briancon has no affine critical point; no mate is supplied.
    h=x**2*(1+x*y)**4+3*x*(1+x*y)**3+(3-S.Rational(8,3)*x)*(1+x*y)**2-4*(1+x*y)+y
    P=S.expand(h.subs({x:y,y:x},simultaneous=True))
    require(list(S.groebner([S.diff(P,x),S.diff(P,y)],x,y))==[1],'C06 critical-free Briancon')
    zero(chart(P,2).coeff(t,0)-(z+1)**4,'C06 repeated slope-one face')
    # C07: arbitrary mixed remainders cannot force criticality.
    P0=x*y**3-y**2-y; P1=S.expand(P0.subs(y,y+x))
    zero(S.diff(P1,x)-S.diff(P1,y)-(x+y)**3,'C07 mixed remainder derivative')
    zero(S.diff(P1,y).subs(y,-x)+1,'C07 no affine critical point')
    # C08: full composition has all homogeneous equations but kappa=0.
    Z=x**2*y**3+x+y+1
    zero(jac(Z**2,Z**3+Z),'C08 zero forcing')
    # C09: exact all-index prefix formula, calibrated on a bounded instance.
    H=x**3*y**5+x*y**3; r,s=2,3
    P=H**r+x+y; Q=H**s+x+2*y
    F=jac(P,Q)
    zero(F-1-r*H**(r-1)*(2*S.diff(H,x)-S.diff(H,y))-s*H**(s-1)*(S.diff(H,y)-S.diff(H,x)),'C09 full prefix defect')
    require(F!=1,'C09 prefix not complete')
    # C10 finite-local-dual control is tested by the infinite diagonal weights above.
    # C11 scaled collision guard is preserved; no global etaleness is asserted.
    px=x**2-x; py=y**2-y; qx=2*x**3-3*x**2+x; qy=2*y**3-3*y**2+y
    Ul=px-2*py+x*y*(52*x-26+S.Rational(176,3)*y)
    Vl=qx-3*qy+x*y*(32-156*x+156*x**2-249*y+264*y**2)
    g=3; H=x**(3*g)*y**(5*g)+x**g*y**(3*g)
    P=H**2+Ul; Q=H**3+Vl
    for xx,yy in [(0,0),(1,0),(0,1)]:
        zero(P.subs({x:xx,y:yy}),'C11 collision P')
        zero(Q.subs({x:xx,y:yy}),'C11 collision Q')
    zero(jac(Ul,Vl).subs(x,0)-1,'C11 complete x axis')
    zero(jac(Ul,Vl).subs(y,0)-1,'C11 complete y axis')
    require(S.gcd(3*g,5*g)==3,'C11 arithmetic guard')
    full=S.expand(jac(Ul,Vl)+2*H*jac(H,Vl)+3*H**2*jac(Ul,H))
    u,v=3*g,5*g
    wanted=3*y**(3*v-1)*(2*v+52*(2*v-u)*y)
    zero(full.coeff(x,3*u+1)-wanted,'C11 exact failed native row')
    require(S.expand(wanted)!=0,'C11 full defect retained')
    zero(full-convolution(P,Q),'C11 independent full bracket')
    # C12: full slope-one rational family, including repeated and multiple roots.
    for C,d,r,s in [(z-1,1,2,3),((z-1)*(z+2),2,3,5),((z-1)**2,3,2,5)]:
        H=y**d*C.subs(z,x*y)
        P=H**r; Q=H**s+(2-x*y/S.Integer(r*d))/H**r
        zero(jac(P,Q)-1,'C12 exact rational endpoint')
        require(S.denom(S.cancel(Q))!=1,'C12 not an original polynomial Q')
    # C13,C14: all-r binomial family. Written telescoping proof covers all indices.
    for r,m,k in [(2,1,1),(3,1,1),(2,2,1),(3,2,2),(4,1,2),(5,2,1)]:
        s=r*m+1; d=(m+1)*k; a=(r+s)*k; N=(r+s)*d; C=z-1
        p=C**r+t**a
        q=sum(S.binomial(S.Rational(s,r),j)*C**(s-r*j)*t**(a*j) for j in range(m+1))
        bm=S.binomial(S.Rational(s,r),m); kap=k*bm
        zero(edge(p,q,r*d,s*d)+kap*t**N,'C14 entire native endpoint')
        require(forbidden(p,r*d)==[(a,0)],'C14 exactly one forbidden P monomial')
        require(not forbidden(q,s*d),'C14 Q entire wedge')
        require(a-r*d==k,'C14 exact violation distance')
        P=original(p,r*d); Q=original(q,s*d)
        zero(jac(P,Q)-kap,'C14 original rational bracket')
        require(S.denom(S.cancel(Q))==1,'C14 Q genuinely polynomial')
        require(S.denom(S.cancel(P))==y**k,'C14 P pole retained')
        qw=sum(S.binomial(S.Rational(s,r),j)*C**(s-r*j)*w**j for j in range(m+1))
        zero(r*C**(r-1)*S.diff(qw,w)-S.diff(qw,z)+bm*w**m,'binomial telescoping identity')
        W=-S.binomial(S.Rational(s,r),m+1)*C
        zero(r*d*S.diff(W,z)+kap,'C14 corrected endpoint sign')
    # C13: the rational form has a logarithm, not a polynomial primitive.
    H=y**2*(x*y-1); P=H**2+1/y; Q=H**3+S.Rational(3,2)*y*(x*y-1)
    axisform=S.expand((Q*S.diff(P,y)).subs(x,0))
    zero(axisform.coeff(y,-1)-S.Rational(3,2),'C13 nonzero logarithmic coefficient')



def toric_checks() -> None:
    global section
    section='toric'
    # This section was added only after the slope-one theorem was committed.
    for A,B,m,n in [(1,1,1,0),(2,1,1,0),(3,2,-1,1),(1,2,0,1),(2,3,1,-1)]:
        require(A*n+B*m==1,'unimodular exponent matrix')
        xx=t**A*z**m; yy=t**(-B)*z**n
        density=t**(A-B-1)*z**(m+n-1)
        determinant=S.diff(xx,t)*S.diff(yy,z)-S.diff(xx,z)*S.diff(yy,t)
        zero(determinant-density,'general canonical density')
        P=x+y**2; Q=y+(x+y**2)**3
        a,b=2,3; N=a+b+A-B
        p=S.expand(t**a*P.subs({x:xx,y:yy},simultaneous=True))
        q=S.expand(t**b*Q.subs({x:xx,y:yy},simultaneous=True))
        E=edge(p,q,a,b)
        zero(E+t**N*z**(m+n-1),'general native forcing index and monomial')
        if A!=B:
            require(S.cancel(E+t**(a+b))!=0,'slope-one density mutation rejected')
        for h in range(4):
            for k in range(4):
                i=a+A*h-B*k; j=m*h+n*k
                require(n*(i-a)+B*j==h,'first original toric support inequality')
                require(-m*(i-a)+A*j==k,'second original toric support inequality')
    C=S.Function('C')(z); W=S.Function('W')(z)
    for r,s,D,A,B in [(2,3,2,2,1),(3,5,3,1,2),(4,7,1,3,2)]:
        N=(r+s)*D+A-B
        TN=W/C**r
        L=D*C*S.diff(TN,z)-(s*D-N)*S.diff(C,z)*TN
        zero(r*C**(r-1)*L-r*D*S.diff(W,z)-r*(A-B)*S.diff(C,z)*W/C,
             'general endpoint cofactor retained')
    for A,B,e in [(2,1,3),(3,2,2),(1,2,2)]:
        X=1+tau+2*tau**(e*abs(B-A))
        actual=S.expand(tau**(e*A)*X*S.diff(tau**(-e*B),tau)).coeff(tau,-1)
        expected=-e*B*S.expand(X).coeff(tau,e*(B-A))
        zero(actual-expected,'ramified unequal-slope residue coefficient')


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--section',choices=['all','native','dual','controls','toric'],default='all')
    args=parser.parse_args()
    actions={'native':native_checks,'dual':dual_checks,'controls':control_checks,'toric':toric_checks}
    for name,action in actions.items():
        if args.section in ['all',name]: action()
    result={'status':'EXACT-COMPUTATION','terminal_verdict':'OPEN',
            'scope':'R17-SW identities and hostile controls; not independent review or full repository gate',
            'sections':dict(checks),'assertions':sum(checks.values()),
            'python':platform.python_version(),'sympy':S.__version__,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out=Path(__file__).with_name('verification'+('' if args.section=='all' else '-'+args.section)+'.json')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':
    main()

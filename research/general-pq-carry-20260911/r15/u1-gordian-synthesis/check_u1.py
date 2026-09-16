#!/usr/bin/env python3
"""Exact U1 calibrations; proofs are in the adjacent notes.
Independent oracles: ambient quotient bracket, chart Jacobian, mixed r-row sums.
No finite check here asserts an unrestricted no-pair theorem.
"""
from __future__ import annotations
import hashlib, json, platform, random
from pathlib import Path
import sympy as S
q,w,r,v,x,y,z=S.symbols('q w r v x y z')
checks: list[str]=[]

def require(name: str, expression: S.Expr) -> None:
    if S.expand(expression) != 0:
        raise AssertionError((name,S.factor(expression)))
    checks.append(name)

def normal(a: S.Expr,n: int) -> S.Expr:
    return S.Poly(S.expand(a),w,domain=S.QQ.poly_ring(q,r)).rem(
        S.Poly(w*w-w-q**n*r,w,domain=S.QQ.poly_ring(q,r))).as_expr().expand()

def bracket(a: S.Expr,b: S.Expr,n: int) -> S.Expr:
    raw=q**n*(S.diff(a,q)*S.diff(b,w)-S.diff(a,w)*S.diff(b,q))
    raw+=(2*w-1)*(S.diff(a,q)*S.diff(b,r)-S.diff(a,r)*S.diff(b,q))
    raw+=n*r*q**(n-1)*(S.diff(a,w)*S.diff(b,r)-S.diff(a,r)*S.diff(b,w))
    return normal(raw,n)

def jac(a: S.Expr,b: S.Expr,a1: S.Symbol=q,a2: S.Symbol=v) -> S.Expr:
    return S.expand(S.diff(a,a1)*S.diff(b,a2)-S.diff(a,a2)*S.diff(b,a1))

def mixed(f: S.Expr,g: S.Expr,h: S.Expr,k: S.Expr,n: int) -> tuple[S.Expr,S.Expr]:
    J=lambda a,b: jac(a,b,q,r)
    t=q**n; u=n*q**(n-1); H=1+4*t*r
    C=H*(J(f,k)+J(g,h))+2*t*(S.diff(f,q)*k-g*S.diff(h,q))
    C-=2*u*r*(S.diff(f,r)*k-g*S.diff(h,r))
    B=J(f,h)+H*J(g,k)+2*t*(S.diff(g,q)*k-g*S.diff(k,q))
    B-=2*u*r*(S.diff(g,r)*k-g*S.diff(k,r))
    return S.expand(C),S.expand(B)

def row_mixed(f: S.Expr,g: S.Expr,h: S.Expr,k: S.Expr,n: int,m: int) -> tuple[S.Expr,S.Expr]:
    arrays=[[S.expand(a).coeff(r,i) for i in range(max(0,int(S.degree(a,r) or 0))+1)] if a!=0 else [S.Integer(0)] for a in (f,g,h,k)]
    def coeff(a,i): return arrays[a][i] if 0<=i<len(arrays[a]) else S.Integer(0)
    def D(a,b,i,j): return j*S.diff(coeff(a,i),q)*coeff(b,j)-i*coeff(a,i)*S.diff(coeff(b,j),q)
    C=B=S.Integer(0)
    for i in range(m+2):
        j=m+1-i
        C+=D(0,3,i,j)+D(1,2,i,j)
        B+=D(0,2,i,j)+D(1,3,i,j)
    for i in range(m+1):
        j=m-i
        C+=4*q**n*(D(0,3,i,j)+D(1,2,i,j))
        C+=2*q**n*(S.diff(coeff(0,i),q)*coeff(3,j)-coeff(1,i)*S.diff(coeff(2,j),q))
        C-=2*n*q**(n-1)*(i*coeff(0,i)*coeff(3,j)-j*coeff(1,i)*coeff(2,j))
        B+=4*q**n*D(1,3,i,j)
        B+=2*q**n*(S.diff(coeff(1,i),q)*coeff(3,j)-coeff(1,i)*S.diff(coeff(3,j),q))
        B-=2*n*q**(n-1)*(i-j)*coeff(1,i)*coeff(3,j)
    return S.expand(C),S.expand(B)

def chart(a: S.Expr,n: int,e: int) -> S.Expr:
    return S.expand(a.subs({w:e+q**n*v,r:(2*e-1)*v+q**n*v*v},simultaneous=True))

def run() -> dict:
    rng=random.Random(160926)
    for n in (2,4,6):
        for test in range(8):
            poly=lambda: S.expand(sum(S.Integer(rng.randrange(-3,4))*q**rng.randrange(3)*r**rng.randrange(3) for _ in range(4)))
            f,g,h,k=[poly() for _ in range(4)]
            F=f+(2*w-1)*g; G=h+(2*w-1)*k
            C,B=mixed(f,g,h,k,n); raw=bracket(F,G,n)
            require(f'mixed quotient n={n} test={test}',raw-C-(2*w-1)*B)
            for e in (0,1):
                require(f'chart oracle n={n} e={e} test={test}',chart(raw,n,e)-jac(chart(F,n,e),chart(G,n,e)))
            for m in range(5):
                Cr,Br=row_mixed(f,g,h,k,n,m)
                require(f'constant row n={n} m={m} test={test}',Cr-C.coeff(r,m))
                require(f'symmetric row n={n} m={m} test={test}',Br-B.coeff(r,m))
        # The symplectic contraction of eta=s dr-4r dw against X_q is 1.
        require(f'coframe determinant n={n}',normal((2*w-1)**2-4*r*q**n-1,n))
        require(f'coframe curvature n={n}',6*bracket(w,r,n)-6*n*r*q**(n-1))
        for e in (0,1):
            we=e+q**n*v; re=(2*e-1)*v+q**n*v*v
            eta_q=(2*we-1)*S.diff(re,q)-4*re*S.diff(we,q)
            eta_v=(2*we-1)*S.diff(re,v)-4*re*S.diff(we,v)
            require(f'eta chart q n={n} e={e}',eta_q+n*q**(n-1)*(3*(2*e-1)*v*v+2*q**n*v**3))
            require(f'eta chart v n={n} e={e}',eta_v-1)
        a0=n*q**(n-1)*(-3*v*v+2*q**n*v**3)
        a1=n*q**(n-1)*(3*v*v+2*q**n*v**3)
        require(f'closed-complement transition n={n}',S.expand(a1.subs(v,v-q**(-n))-a0)-n*q**(-n-1))
        # Third independent fixed-q calculation, via central binomial closed formula.
        for N in range(1,8):
            BN=sum((-1)**(j+1)*S.binomial(2*j,j)*q**(n*(j-1))*r**j for j in range(1,N+1))
            GN=(w-S.Rational(1,2))*BN
            expected=(-1)**(N+1)*(2*N+1)*S.binomial(2*N,N)*q**(n*N)*r**N
            require(f'finite jet n={n} N={N}',bracket(q,GN,n)-1-expected)
        for a,b in ((2,3),(3,5),(4,6)):
            # Nonzero resonant leading terms; these are NOT bracket-one pairs.
            require(f'negative resonance n={n} a={a} b={b}',bracket(r**a,r**b,n))
        # Explicit pullback checker, distinct from mixed recurrence.
        D=1+x**n*y
        qn=x*D; wn=D**n
        rn=sum(S.binomial(n,j)*x**(n*(j-1))*y**j for j in range(1,n+1))
        require(f'native q,w n={n}',jac(qn,wn,x,y)-n*qn**n)
        require(f'native q,r n={n}',jac(qn,rn,x,y)-n*(2*wn-1))
        require(f'native w,r n={n}',jac(wn,rn,x,y)-n*n*rn*qn**(n-1))
        for name,a in [('q',qn),('w',wn),('r',rn)]:
            require(f'collision n={n} coordinate={name}',a.subs({x:1,y:0})-a.subs({x:-1,y:-2}))
    # Full Rees equation on actual composed-shear automorphisms, all rows.
    for d in (2,3,5):
        P=x+y**d; Q=y+P**2
        Pt=S.Poly(P,x,y); Qt=S.Poly(Q,x,y)
        pdeg=Pt.total_degree(); qdeg=Qt.total_degree()
        Ph=sum(c*x**i*y**j*z**(pdeg-i-j) for (i,j),c in Pt.terms())
        Qh=sum(c*x**i*y**j*z**(qdeg-i-j) for (i,j),c in Qt.terms())
        require(f'Rees source d={d}',jac(Ph,Qh,x,y)-z**(pdeg+qdeg-2))
        A=x-(y-x*x)**d; B=y-x*x
        for name, lhs, rhs in [
            ('A(P,Q)',A.subs({x:P,y:Q},simultaneous=True),x),
            ('B(P,Q)',B.subs({x:P,y:Q},simultaneous=True),y),
            ('P(A,B)',P.subs({x:A,y:B},simultaneous=True),x),
            ('Q(A,B)',Q.subs({x:A,y:B},simultaneous=True),y)]:
            require(f'{name} d={d}',lhs-rhs)
    # Exact finite radial contact solution: it fails original polynomial decoding.
    t,tau=S.symbols('t tau')
    h=z*z+1; k=z**3+S.Rational(3,2)*z
    F=t*t*h; G=t**3*k
    require('radial full source',jac(F,G,z,t)+3*t**4)
    require('angular source',3*S.diff(h,z)*k-2*h*S.diff(k,z)+3)
    require('contact squarefree defect',k*k-h**3+S.Rational(3,4)*z*z+1)
    native_F=S.expand(F.subs(z,(x-t**9)/t**8))
    require('decoder wrong deck character',native_F.coeff(x,2)-t**(-14))
    for d in range(2,12):
        require(f'full native binomial cancellation d={d}',sum((-1)**j*S.binomial(d,j) for j in range(d+1)))
    # The same completion trap in the literal ORIGINAL polynomial plane.
    P=y+x*y*y; Z=1+2*x*y
    require('native second-kernel identity',jac(P,Z,x,y)+2*P)
    for N in range(1,9):
        BN=sum((-1)**(j+1)*S.binomial(2*j,j)*P**(j-1)*x**j for j in range(1,N+1))
        QN=-Z*BN/2
        error=(-1)**(N+1)*(2*N+1)*S.binomial(2*N,N)*P**N*x**N
        require(f'original polynomial finite slice N={N}',jac(P,QN,x,y)-1-error)
    return {'status':'PASS','assertions':len(checks),
            'scope':'finite exact calibration of symbolic identities, not a universal JC2 or no-pair proof',
            'python':platform.python_version(),'sympy':S.__version__,
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'checks':checks}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))

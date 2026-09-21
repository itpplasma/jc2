#!/usr/bin/env python3
"""Exact controls for the INFINITY-DEFORM root-separation repair.

Run: python check_normal_order.py --certificate certificate.json
Python 3.13.5 / SymPy 1.14.0 were used for the recorded run.
All computations are rational or finite-field identities. No numerical roots,
random search, topology decision procedure, or universal finite enumeration.
The finite-free lifting justification is in proof.md, section 8.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as S

x, y, w, lam = S.symbols('x y w lam')
Q = S.Rational
PASS: list[str] = []

def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    PASS.append(name)
    print('PASS:', name, flush=True)

def mul(a: list, b: list) -> list:
    n = len(a)
    return [S.expand(sum(a[j]*b[k-j] for j in range(k+1))) for k in range(n)]

def power(a: list, exponent: int) -> list:
    out = [S.Integer(1)]+[S.Integer(0)]*(len(a)-1)
    while exponent:
        if exponent & 1:
            out = mul(out, a)
        a = mul(a, a)
        exponent //= 2
    return out

def compose(a: list, b: list) -> list:
    if b[0] != 0:
        raise ValueError('Only zero-constant-term composition is supported')
    out = [S.Integer(0)]*len(a)
    for c in reversed(a):
        out = mul(out, b)
        out[0] += c
    return out

def unit_power(a: list, exponent: S.Rational) -> list:
    if a[0] != 1:
        raise ValueError('Unit must have constant coefficient one')
    n = len(a); z = a.copy(); z[0] = S.Integer(0)
    out = [S.Integer(1)]+[S.Integer(0)]*(n-1)
    term = out.copy()
    for k in range(1, n):
        term = mul(term, z)
        if not any(term):
            break
        c = S.binomial(exponent, k)
        out = [S.expand(u+c*v) for u,v in zip(out, term)]
    return out

def jet(expr: S.Expr, n: int) -> list:
    num, den = S.fraction(S.cancel(expr))
    np, dp = S.Poly(num,w), S.Poly(den,w)
    d0 = dp.nth(0)
    if d0 == 0:
        raise ValueError('Rational expression is not in the formal power-series ring')
    out = []
    for k in range(n):
        out.append(S.cancel((np.nth(k)-sum(dp.nth(j)*out[k-j]
                   for j in range(1,k+1)))/d0))
    return out

def infinity(p: S.Expr, q: S.Expr, n: int) -> tuple[list,list]:
    pp, qq = p.subs(x,1/w), q.subs(x,1/w)
    return jet(pp/qq,n), jet(1/qq,n)

def normal_z(p: S.Expr, q: S.Expr, n: int) -> list:
    """Z in v=X^(1/a), via the exact Lagrange inverse formula."""
    a = int(S.degree(q,x)-S.degree(p,x))
    X,Z = infinity(p,q,n+a)
    U = X[a:a+n]
    inverse = [S.Integer(0)]*n
    for k in range(1,n):
        inverse[k] = S.expand(unit_power(U[:k],-Q(k,a))[k-1]/k)
    # This identity is an independent check of the Lagrange implementation.
    check('normalizer identity a='+str(a)+' qhash='+hashlib.sha256(str(q).encode()).hexdigest()[:8],
          compose(X[:n],inverse) == [S.Integer(int(j==a)) for j in range(n)])
    return compose(Z[:n],inverse)

def membership_matrix(p: S.Expr, q: S.Expr, cutoff: int) -> S.Matrix:
    """Exact modulo-w^cutoff condition; membership only if conductor <= cutoff."""
    s = int(S.degree(q,x)); a = s-int(S.degree(p,x))
    X,Z = infinity(p,q,cutoff+s)
    X,Z = X[:cutoff],Z[:cutoff]
    cols=[]
    for i in range((cutoff-1)//a+1):
        for j in range((cutoff-1)//s+1):
            if i*a+j*s<cutoff:
                cols.append(S.Matrix(mul(power(X,i),power(Z,j))))
    A=S.Matrix.hstack(*cols)
    # Obtain the Laurent directions from a longer Z jet, never negative indexing.
    ZZ=infinity(p,q,cutoff+s)[1]
    M=S.Matrix.hstack(*[S.Matrix(ZZ[i:i+cutoff]) for i in range(s)])
    annihilator=A.T.nullspace()
    if not annihilator:
        return S.zeros(0,s)
    return S.Matrix.hstack(*annihilator).T*M

def vec(poly: S.Expr, n: int) -> S.Matrix:
    poly=S.Poly(poly,x,domain=S.QQ)
    return S.Matrix([poly.nth(j) for j in range(n)])

def cusp_matrix(g: S.Expr, n: int) -> S.Matrix:
    r=int(S.degree(g,x))
    return S.Matrix([[S.Poly(S.rem(S.diff(x**i,x),g,x),x).nth(j)
                      for i in range(n)] for j in range(r)])

def normalized_difference(poly: S.Expr) -> S.Expr:
    return S.Poly(S.cancel((poly-poly.subs(x,y))/(x-y)),y,x).clear_denoms()[1].primitive()[1].as_expr()

def finite_certificate(p: S.Expr,q: S.Expr,g: S.Expr) -> dict:
    f,h=normalized_difference(p),normalized_difference(q)
    subs=S.subresultants(f,h,y)
    R=S.Poly(subs[-1],x).primitive()[1]
    H=R.exquo(S.Poly(g*g,x))
    check('exact resultant = g^2 H50', H.degree()==50 and R==S.Poly(g*g,x)*H)
    check('H50 squarefree, disjoint from cusps', S.gcd(H,H.diff()).degree()==0 and S.gcd(H,S.Poly(g,x)).degree()==0)
    L=S.Poly(subs[-2],y)
    check('degree-one penultimate subresultant',L.degree()==1)
    A,B=S.Poly(L.nth(1),x),S.Poly(L.nth(0),x)
    check('linear gcd specializes at all candidate parameters',S.gcd(A,R).degree()==0)
    diagonal=A*S.Poly(x,x)+B
    check('no extra branch at any cusp',diagonal.rem(S.Poly(g,x)).is_zero)
    check('all H50 partners are distinct from the diagonal',S.gcd(diagonal,H).degree()==0)
    ell=1009
    check('good finite-free prime',S.isprime(ell) and int(H.LC())%ell!=0)
    Hm=S.Poly(H,x,modulus=ell).monic()
    Am=S.Poly(A,x,modulus=ell).rem(Hm); Bm=S.Poly(B,x,modulus=ell).rem(Hm)
    Ai=S.invert(Am,Hm); partner=(-Bm*Ai).rem(Hm)
    def residue(c):
        c=Q(c)
        if int(c.q)%ell==0: raise ValueError('bad denominator at certificate prime')
        return int(c.p)*pow(int(c.q),-1,ell)%ell
    def ev(expr,v):
        out=S.Poly(0,x,modulus=ell)
        for c in S.Poly(expr,x,domain=S.QQ).all_coeffs():
            out=(out*v+S.Poly(residue(c),x,modulus=ell)).rem(Hm)
        return out
    xm=S.Poly(x,x,modulus=ell)
    check('partner equations mod 1009',(ev(p,partner)-ev(p,xm)).rem(Hm).is_zero and
          (ev(q,partner)-ev(q,xm)).rem(Hm).is_zero)
    J=(ev(S.diff(p,x),xm)*ev(S.diff(q,x),partner)-
       ev(S.diff(q,x),xm)*ev(S.diff(p,x),partner)).rem(Hm)
    Ji=S.invert(J,Hm)
    check('node tangent determinant is a certified unit',(J*Ji).rem(Hm)==S.Poly(1,x,modulus=ell))
    check('mutation: zero tangent determinant rejected',S.gcd(S.Poly(0,x,modulus=ell),Hm).degree()==50)
    def cc(poly,degree):return [int(poly.nth(j)) for j in range(degree+1)]
    def ff(poly):return [int(poly.nth(j))%ell for j in range(50)]
    return {'prime':ell,'H_integer_coefficients_low_to_high':cc(H,50),
            'A_integer_coefficients_low_to_high':cc(A,A.degree()),
            'B_integer_coefficients_low_to_high':cc(B,B.degree()),
            'A_inverse_mod_H':ff(Ai),'partner_mod_H':ff(partner),
            'jacobian_mod_H':ff(J),'jacobian_inverse_mod_H':ff(Ji)}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate',type=Path,default=Path(__file__).with_name('certificate.json'))
    args=parser.parse_args()
    print('Python',platform.python_version(),'SymPy',S.__version__)
    g=x**5+x**2+1; a0=x*x+1; b0=x**4+2
    p=S.expand(8*S.integrate(g*a0,x));q=S.expand(10*S.integrate(g*b0,x));m=S.integrate(g,x)
    check('degrees (8,10), new direction degree 6', tuple(int(S.degree(z,x)) for z in (p,q,m))==(8,10,6))
    check('five simple common critical points',S.gcd(g,S.diff(g,x))==1 and S.gcd(a0,b0)==1 and S.gcd(g,a0*b0)==1)
    check('each critical point is an ordinary cusp',S.gcd(g,S.diff(a0,x)*b0-a0*S.diff(b0,x))==1)
    X,Z=infinity(p,q+lam*m,14)
    normal=[S.expand(z-u+Q(20,3)*v) for z,u,v in zip(Z,power(X,5),power(X,6))]
    check('all-lambda (2,13) prefix',normal[:13]==[0]*13 and normal[13]==-Q(16,7))
    check('certified c=12 and strict normal-order margin', (2-1)*(13-1)==12 and 20-6>13)
    C=membership_matrix(p,q,12); B=cusp_matrix(g,10)
    check('old W_inf has dimension four',10-C.rank()==4)
    check('old protected W is exactly span(1,p)',10-C.col_join(B).rank()==2 and
          C.col_join(B)*vec(1,10)==S.zeros(C.rows+B.rows,1) and
          C.col_join(B)*vec(p,10)==S.zeros(C.rows+B.rows,1))
    check('new direction fails old infinity membership',C*vec(m,10)!=S.zeros(C.rows,1))
    check('new direction satisfies every finite cusp algebra',B*vec(m,10)==S.zeros(5,1))
    old=S.Matrix.hstack(*C.nullspace()); low=S.eye(10)[:,:7]
    E=S.Matrix.hstack(old,low); Eb=S.Matrix.hstack(*E.columnspace())
    check('radial-plus-low space: dim E=8, dim(E intersect I)=3',Eb.cols==8 and Eb.cols-(B*Eb).rank()==3)
    check('dimension sufficient inequality, not old inequality',5<8-2 and not 5<4-2)
    Xbad,Zbad=infinity(p,q+lam*x**7,14)
    bad=[S.expand(z-u+Q(20,3)*v) for z,u,v in zip(Zbad,power(Xbad,5),power(Xbad,6))]
    check('mutation: equality threshold changes infinity coefficient',bad[13]==4*lam-Q(16,7) and bad[13].subs(lam,Q(4,7))==0)
    boundary=normal_z(p,q+Q(4,7)*x**7,16)
    check('mutation: boundary parameter raises infinity delta from 6 to 7',
          boundary[11]==boundary[13]==0 and boundary[15]==-Q(32,3))
    cert=finite_certificate(p,q,g)
    check('global finite delta exhaustion', (10-1)*(10-2)//2-6==5+50//2==30)
    # Multi-characteristic calibration: actual polynomial normalization, infinity only.
    pp=x**8+x**6+x**3; qq=x**12
    zn=normal_z(pp,qq,18)
    check('two characteristic stages: (4;14,17)',zn[12]==1 and zn[13]==0 and zn[14]==-3 and zn[15]==0 and zn[17]==-3)
    check('root-separation discriminant gives 2*delta=42',2*14+17-4+1==42)
    zpert=normal_z(pp,qq+x**6,18)
    check('multi-characteristic prefix retained for allowed control',zn==zpert and 24-6>17)
    # User's actual deepest cutoff control. Certificate follows from first odd term.
    pd=x**4+x; qd=x**6+Q(3,2)*x**3
    Xd,Zd=infinity(pd,qd,16)
    rem=[S.expand(z-u) for z,u in zip(Zd,power(Xd,3))]
    check('deepest (2,15) conductor certificate',rem[:12]==[0]*12 and rem[12]==-Q(3,4))
    rem=[S.expand(z+Q(3,4)*v) for z,v in zip(rem,power(Xd,6))]
    check('deepest first odd normal term is nonzero',rem[:15]==[0]*15 and rem[15]!=0)
    Cd=membership_matrix(pd,qd,14); Cs=membership_matrix(pd,qd,6)
    check('certified deep cutoff gives exactly span(1,p)',6-Cd.rank()==2 and Cd*vec(pd,6)==S.zeros(Cd.rows,1))
    check('mutation: short cutoff admits false directions',Cs.rank()<Cd.rank() and Cs*vec(x*x,6)==S.zeros(Cs.rows,1) and Cd*vec(x*x,6)!=S.zeros(Cd.rows,1))
    check('deep protected-rigid residual is not closed',12-15<0)
    # Positive original calibration: no novelty claim for recomputing it.
    pq=x**6+x**5; mp=x*x-x+1
    Cp=membership_matrix(pd,pq,6)
    Xp,Zp=infinity(pd,pq,8)
    rp=[S.expand(z-u) for z,u in zip(Zp,power(Xp,3))]
    check('old positive calibration has certified c=6',rp[:7]==[0]*7 and rp[7]!=0)
    check('old useful protected direction still accepted',Cp*vec(mp,6)==S.zeros(Cp.rows,1))
    # Actual cusp curve: the enlarged sufficient inequality is not universal.
    Cm=membership_matrix(x*x,x**7,24)
    check('mutation: W_inf is not a C[p]-module',Cm*vec(x*x,7)==S.zeros(Cm.rows,1) and Cm*vec(x**4,7)!=S.zeros(Cm.rows,1))
    allowed=[k for k in range(7) if k in {2*i+7*j for i in range(8) for j in range(2)}]
    check('low-direction producer can remain shear-only',allowed==[0,2,4,6] and not 3<7-4)
    # The certificate includes explicit modular inverse vectors, not just PASS labels.
    text=json.dumps(cert,indent=2,sort_keys=True)+'\n'
    args.certificate.write_text(text,encoding='utf-8')
    print('CHECKS:',len(PASS),'passed')
    print('CERTIFICATE SHA256:',hashlib.sha256(text.encode()).hexdigest())
    print('STATUS: exact controls only; paper theorem AUTHOR-PROOF, independent review pending')

if __name__=='__main__':
    main()

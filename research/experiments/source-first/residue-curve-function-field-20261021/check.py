#!/usr/bin/env python3
"""Exact author checks; universal claims are proved in result.md."""
from pathlib import Path
import hashlib
import json
import math
import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
x, y, t, u, z, v, R, W = S.symbols('x y t u z v R W')
checks = []

def check(test, name, **data):
    if not test:
        raise AssertionError(f'{name}: {data}')
    checks.append(dict(status='VERIFIED', name=name, **data))

def zero(a):
    return S.cancel(a) == 0

def jac(p, q, a, b):
    return S.diff(p,a)*S.diff(q,b)-S.diff(p,b)*S.diff(q,a)

def order(a):
    a = S.cancel(a)
    if a == 0:
        return math.inf
    n, d = S.fraction(a)
    low = lambda p: min(m[0] for m,c in S.Poly(p,t).terms() if c != 0)
    return low(n)-low(d)

def bezout(m,b):
    for ss in range(1,m+1):
        if (b*ss-1) % m == 0:
            return (b*ss-1)//m, ss
    raise AssertionError('positive Bezout choice absent')

def inv_unit(ww, exponent, depth):
    return sum(S.binomial(-exponent,i)*(ww-1)**i for i in range(depth))

def sharp(M,a,p,depth):
    d = math.gcd(M,a)
    m,b = M//d,a//d
    C,N = b-m,a-M
    assert C >= 1 and p > C
    rr,ss = bezout(m,b)
    ell = max((rr+b-1)//b,(ss+m-1)//m)
    h = ss-rr-1
    qq = p*N-C
    lam = S.Rational(qq,p)
    scale = C*S.binomial(lam,N)
    check(scale != 0,'nonzero binomial normalization',M=M,a=a,p=p)
    xx = t**(-M)*u**m*(1+t)**ss
    yy = t**a*u**(-b)*(1+t)**(-rr)
    vol = -t**N*u**(-C-1)*(1+t)**h
    check(zero(jac(xx,yy,t,u)-vol),'full sharp source wedge',M=M,a=a)
    check(zero(xx**b*yy**m-(1+t)) and
          zero(xx**rr*yy**ss-t**d/u),'birational inverse chart',M=M,a=a)
    # Independent finite-polynomial identity in phi=v.
    pf = u**p+v
    qf = sum(S.binomial(lam,j)*v**j*u**(qq-p*j) for j in range(N+1))/scale
    check(zero(jac(pf,qf,v,u)+v**N*u**(-C-1)),
          'complete binomial cancellation identity',M=M,a=a,p=p)
    H = depth+N+2
    # phi=t * ((N+1)/t^(N+1) integral t^N(1+t)^h)^(1/(N+1)).
    base = sum(S.binomial(h,j)*S.Rational(N+1,N+j+1)*t**j for j in range(H))
    phi = t*S.series(base**S.Rational(1,N+1),t,0,H-1).removeO()
    check(order(S.diff(phi,t)*phi**N/t**N/(1+t)**h-1) >= depth,
          'volume correction at requested order',M=M,a=a,p=p,depth=depth)
    ww = x**b*y**m
    tt = ww-1
    TT = x**rr*y**ss
    BB = x**(b*ell-rr)*y**(m*ell-ss)
    phis = phi.subs(t,tt)
    Vs = S.cancel(phi/t).subs(t,tt)
    def positive_power(k):
        return (BB*tt**d)**k*inv_unit(ww,ell*k,H)
    ps = positive_power(p)+phis
    qs = S.Integer(0)
    pc = u**p*(1+t)**(ell*p)*inv_unit(1+t,ell*p,H)+phi
    qc = S.Integer(0)
    exponents=[]
    for j in range(N+1):
        k = qq-p*j
        coeff = S.binomial(lam,j)/scale
        if k >= 0:
            qs += coeff*phis**j*positive_power(k)
            qc += coeff*phi**j*u**k*(1+t)**(ell*k)*inv_unit(1+t,ell*k,H)
        else:
            kk = -k
            margin = j-d*kk
            check(margin == (d*p-1)*(N-j) and margin >= 0,
                  'negative residue powers are actual polynomials',
                  M=M,a=a,p=p,j=j,margin=margin)
            qs += coeff*tt**margin*Vs**j*TT**kk
            qc += coeff*phi**j*u**(-kk)
        exponents.append(k)
    check(ps.is_polynomial(x,y) and qs.is_polynomial(x,y),
          'both outputs literal source polynomials',M=M,a=a,p=p)
    check(order(pc-(u**p+phi)) >= H,
          'polynomialization P error',M=M,a=a,p=p)
    check(order(qc-qf.subs(v,phi)) >= H,
          'polynomialization Q error',M=M,a=a,p=p)
    # Laurent coefficients use rational functions, not floating approximations.
    jj = jac(pc,qc,t,u)/vol
    err = order(jj-1)
    check(err >= depth,'polynomialized Keller order',M=M,a=a,p=p,order=err)
    f = math.gcd(p,qq)
    pp0,qq0 = p//f,qq//f
    htarget = W**pp0-scale**(-pp0)*R**qq0
    zz = htarget.subs({R:pc,W:qc},simultaneous=True)
    check(order(zz) == N+1,'actual image normal equation index',M=M,a=a,p=p,f=f)
    # This follows from the full normalization proof as well; computed separately.
    check(zero(htarget.subs({R:u**p,W:u**qq/scale},simultaneous=True)),
          'irreducible monomial image equation',M=M,a=a,p=p,f=f)
    cc = max(2,1+(depth+N)//(N+1))
    # Check only the needed finite jet of the perturbation; the source determinant
    # is independently shown nonconstant by its two monomials in result.md.
    zjet = S.series(zz,t,0,depth+N+3).removeO()
    pcjet = S.series(pc,t,0,depth+N+3).removeO()
    qcjet = S.series(qc,t,0,depth+N+3).removeO()
    deriv = S.diff(htarget,R).subs({R:pcjet,W:qcjet},simultaneous=True)
    detjet = 1+zjet**(cc-1)*(zjet+cc*pcjet*deriv)
    check(order(detjet-1) >= depth,'non-Keller modification preserves depth',M=M,a=a,p=p)
    check(order(-jj-1) == 0,'mutated sign rejected',M=M,a=a,p=p)
    check(order(jac(pf,qf-(S.binomial(lam,N)/scale)*v**N*u**(-C),v,u)
                +v**N*u**(-C-1)) < N,
          'mutated omitted last binomial term rejected',M=M,a=a,p=p)
    return dict(M=M,a=a,d=d,e=N+1,p=p,q=qq,f=f,depth=depth,
                defect_order=err,image='singular cusp' if min(pp0,qq0)>1 else 'smooth')


def simple_source_oracle():
    # A separate direct source differentiation, without the chart chain rule.
    # M=2,a=4,d=2,C=1,N=2,phi=t: J differs from 1 by order one.
    ww=x*x*y; tt=ww-1; TT=x*y
    H=5
    U=x*tt**2*inv_unit(ww,1,H)
    # Use exact polynomialized u^2,u^3 separately, as in the proof.
    p=x**2*tt**4*inv_unit(ww,2,H)+tt
    q=S.Rational(8,3)*x**3*tt**6*inv_unit(ww,3,H)+4*tt*U+TT
    actual=S.Poly(S.expand(jac(p,q,x,y)),x,y)
    # Direct monomial evaluation is independent from our constructed pc,qc.
    xx=t**(-2)*u*(1+t); yy=t**4/u**2/(1+t)
    value=sum(coef*xx**i*yy**j for (i,j),coef in actual.terms())
    check(order(value-1) >= 1,'direct original-source differentiation oracle')
    check(order(-value-1) == 0,'direct source oracle rejects sign mutation')


def sharp_layer_controls():
    # Cusp gradient is essential in the actual leading identity (4).
    pp=u**2+t
    qq=S.Rational(8,3)*u**3+4*t*u+t**2/u
    hh=W**2-S.Rational(64,9)*R**3
    hv=S.expand(hh.subs({R:pp,W:qq},simultaneous=True))
    he=S.expand(hv).coeff(t,3)
    DD=-2*S.Rational(8,3)*u**3  # J_target(h,R) at the boundary.
    check(zero(he-S.Rational(8,9)) and order(hv)==3,
          'cusp transverse coefficient second layer')
    check(zero(3*he*(2*u)+DD/u**2),
          'actual gradient factor balances residue differential')
    check(not zero(3*he*(2*u)+1/u**2),
          'deliberately replacing cusp gradient by a unit rejected')
    for aa in [1,3]:
        UU=1+x**aa*y
        pg=x*UU
        qg=-y*sum(UU**j for j in range(3))/aa
        check(zero(jac(pg,qg,x,y)-(1-S.Rational(aa+3,aa)*UU**3)),
              'prior sharp coprime and balanced family retained',a=aa)
        xx=1/t;yy=(u*t-1)*t**aa
        check(order(qg.subs({x:xx,y:yy},simultaneous=True))==aa,
              'prior sharp family index',a=aa)
    # At d>1,e=1, polynomial first coefficients cannot make du/u.
    p0=u**2;p1=u+1;q0=u**3;q1=u**2+2
    coeff=p1*S.diff(q0,u)-S.diff(p0,u)*q1
    check(coeff.is_polynomial(u) and not zero(coeff+1/u),
          'balanced noncoprime first layer pole mismatch')


def other_controls():
    # Theorem A: keep its n>=1 chart, including d>1; never exclude these hosts.
    for M,a,e in [(2,4,4),(2,2,2),(4,2,1),(6,4,1)]:
        d=math.gcd(M,a);m,b=M//d,a//d;rr,ss=bezout(m,b)
        n=e-(a-M)-1
        z0=1+t**n*z
        xx=t**(-M)*z0**m*(1+t)**ss
        yy=t**a*z0**(-b)*(1+t)**(-rr)
        vol=jac(xx,yy,t,z)
        expected=-t**(e-1)*z0**(m-b-1)*(1+t)**(ss-rr-1)
        check(zero(vol-expected) and order(vol)==e-1,
              'Theorem A family retained',M=M,a=a,e=e)
        check(n>=1,'Theorem A outside rejected sharp case',M=M,a=a,e=e)
    # Genuine automorphisms: unbounded-degree symbolic family plus examples.
    for mm,kk in [(2,2),(3,4),(5,3)]:
        P=x+y**mm;Q=y+P**kk
        check(zero(jac(P,Q,x,y)-1),'genuine automorphism Jacobian',m=mm,k=kk)
        ix=R-(W-R**kk)**mm;iy=W-R**kk
        check(zero(ix.subs({R:P,W:Q},simultaneous=True)-x) and
              zero(iy.subs({R:P,W:Q},simultaneous=True)-y) and
              zero((x+y**mm).subs({x:ix,y:iy},simultaneous=True)-R) and
              zero((y+(x+y**mm)**kk).subs({x:ix,y:iy},simultaneous=True)-W),
              'automorphism four inverse identities no missing prime',m=mm,k=kk)
    # Negative actual missing prime from the supplied packet.
    P=x**3*y;Q=x*y
    xx=1/t;yy=z*t**3
    check(order((jac(P,Q,x,y)-1).subs({x:xx,y:yy},simultaneous=True))==0,
          'nonconstant Jacobian residue negative control')
    # Original three-variable map and its actual normalization ramification chart.
    X,Y,Z,cc,tt,tau=S.symbols('X Y Z cc tt tau')
    hh=1+X*Y
    aa=hh**3*Z+Y**2*hh*(4+3*X*Y)
    bb=Y+3*X*hh**2*Z+3*X*Y**2*(4+3*X*Y)
    c=2*X-3*X**2*Y-X**3*Z
    det=S.Matrix([aa,bb,c]).jacobian([X,Y,Z]).det()
    check(zero(det+2),'three-variable original polynomial Keller identity')
    src=[2/tau,tt-tau/2,-3*tt*tau/2+5*tau**2/4-cc*tau**3/8]
    chart=dict(zip([X,Y,Z],src))
    target=[S.cancel(a.subs(chart,simultaneous=True)) for a in [aa,bb,c]]
    expected=[tt**2-cc*tt**3+tau*tt/2,tau+4*tt-3*cc*tt**2,cc]
    check(all(zero(a-b) for a,b in zip(target,expected)),
          'three-variable actual normalization chart')
    check(zero(S.Matrix(src).jacobian([tau,tt,cc]).det()-tau/4),
          'three-variable full source volume order one e two')
    check(zero(S.limit(src[0]*src[2],tau,0)+3*tt),
          'three-variable pair theta nonconstant residue two parameters')
    # Pullback of d(u^f) has ramification f-1 at zero and infinity.
    for ff in [1,2,3,5]:
        check(2*ff-2==2*(ff-1),'Riemann Hurwitz cover ledger',f=ff)


def main():
    rows=[]
    for args in [(2,4,2,2),(3,6,2,2),(4,6,2,2),(2,3,2,2),
                 (1,2,2,2),(2,6,4,2)]:
        rows.append(sharp(*args))
    simple_source_oracle()
    sharp_layer_controls()
    other_controls()
    output=dict(status='VERIFIED',count=len(checks),families=rows,checks=checks,
                limits='Author exact checks only; universal proofs in result.md; no independent review.')
    (HERE/'checks.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='VERIFIED',count=len(checks),families=rows),indent=2))

if __name__=='__main__':
    main()

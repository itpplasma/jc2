#!/usr/bin/env python3
"""Exact author checks for proof.md; not an independent mathematical review.

Run with Python 3 and SymPy: python check_exact.py --output checks.json
No network, floating point, random search, or external files are required.
The symbolic coefficient field is Q; parameter specializations are identities
in characteristic zero, and all tested exceptional branches are listed below.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as s


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    checks: list[dict[str, str]] = []

    def zero(name: str, expression: s.Expr) -> None:
        remainder = s.cancel(s.expand(expression))
        if remainder != 0:
            raise AssertionError(f'{name}: nonzero remainder {remainder}')
        checks.append({'name': name, 'result': 'PASS'})

    def nonzero(name: str, expression: s.Expr) -> None:
        remainder = s.cancel(s.expand(expression))
        if remainder == 0:
            raise AssertionError(f'{name}: mutation/negative control was not detected')
        checks.append({'name': name, 'result': 'PASS; nonzero detected'})

    t,p,q,r,dp,dq,dr,de = s.symbols('t p q r dp dq dr de')
    rat = s.Rational
    def D(f: s.Expr) -> s.Expr:
        return sum(s.diff(f,x)*dx for x,dx in ((p,dp),(q,dq),(r,dr)))
    F = t**4+p*t**2+q*t+r
    B0 = (t**6+rat(3,2)*p*t**4+rat(3,2)*q*t**3
          +(rat(3,2)*r+rat(3,8)*p**2)*t**2+rat(3,4)*p*q*t
          +rat(3,4)*p*r+rat(3,8)*q**2-p**3/16)
    v=p**2-4*r; k=q*v; L=v**2-8*p*q**2; W=t**2+p/2
    J=D(F)*s.diff(B0,t)-s.diff(F,t)*(D(B0)+de)
    expected=(-4*de*t**3-rat(3,4)*D(k)*t**2
              +(rat(3,32)*D(L)-2*p*de)*t
              +rat(3,16)*(k*dp-4*q**2*dq)-q*de)
    zero('universal Jacobian identity (4.1)', J-expected)
    zero('common-root identity (4.2)',4*W**3-12*F*W+8*B0-3*q**2)
    E2=16*q**2*(F-W**2)**2+8*k*q*(F-W**2)+2*k**2-16*q**4*W-L*q**2
    zero('common-root identity (4.3)',E2)
    nonzero('mutation: deleting 2k^2 in (4.3)',E2-2*k**2)
    nonzero('mutation: eta=u is not permitted',s.diff(F,t))

    w,z,X,Y,K,L0,ell,T = s.symbols('w z X Y K L ell T')
    E1w=4*w**3-12*X*w+8*Y-3*z**2
    E2w=16*z**2*(X-w**2)**2+8*K*z*(X-w**2)+2*K**2-16*z**4*w-L0*z**2
    res=s.Poly(s.resultant(E1w,E2w,w),z)
    if res.degree()!=14 or res.LC()!=-12288:
        raise AssertionError(f'resultant degree/LC: {res.degree()}, {res.LC()}')
    checks.append({'name':'universal resultant degree 14, LC -12288','result':'PASS'})
    zero('top-face resultant proof at z=1',s.resultant(4*w**3-3,16*w**4-16*w,w)+12288)
    nonzero('mutation: wrong resultant leading sign',res.LC()-12288)
    # Specializations are controls only; the symbolic result above covers all K,L.\n    if s.Poly(res.as_expr().subs({K:0,L0:0}),z).LC()!=-12288:
        raise AssertionError('exceptional resultant specialization changed LC')
    checks.append({'name':'exceptional K=L=0 specialization','result':'PASS'})

    R4=(-3*T**4-64*Y*T**3+96*(4*X**3-X*ell-4*Y**2)*T**2
        +256*(16*X**6-24*X**4*ell-32*X**3*Y**2+9*X**2*ell**2
              +24*X*Y**2*ell+16*Y**4-ell**3))
    zero('quartic resultant (6.3)',s.resultant(4*w**3-12*X*w+8*Y-3*T,
                                            (X-w**2)**2-T*w-ell,w)-R4)
    zero('monic corollary universal Jacobian',
         (D(F)*s.diff(B0,t)-s.diff(F,t)*D(B0)).subs({p:0,r:0,dp:0,dr:0})+rat(3,4)*q**2*dq)
    zero('normal form F', (F-(W**2+q*t)).subs(r,p**2/4))
    zero('normal form G', (B0-(W**3+rat(3,2)*q*t*W+rat(3,8)*q**2)).subs(r,p**2/4))

    alpha,gamma,eps=s.symbols('alpha gamma epsilon')
    B5=t**5+rat(5,4)*p*t**3+rat(5,4)*q*t**2+(rat(5,4)*r+rat(5,32)*p**2)*t+rat(5,16)*p*q
    B3=t**3+rat(3,4)*p*t+rat(3,4)*q
    Bfull=B0+alpha*B5+gamma*B3+eps*t
    Jfull=s.Poly(s.expand(D(F)*s.diff(Bfull,t)-s.diff(F,t)*D(Bfull)),t)
    I=24*q*v+10*alpha*p*v+24*gamma*v-5*alpha*p**3-20*alpha*q**2-12*gamma*p**2-32*eps*p
    Kfull=3*v**2-24*p*q**2-5*alpha*p**2*q-10*alpha*q*v-24*gamma*p*q+32*eps*q
    zero('full odd t^2 equation',Jfull.coeff_monomial(t**2)+D(I)/32)
    zero('full odd t equation',Jfull.coeff_monomial(t)-D(Kfull)/32)
    C=(-10*alpha*dp*q**2-10*alpha*dq*p*q+5*alpha*dr*p**2+40*alpha*dr*r
       +6*dp*p**2*q-24*dp*q*r-24*dq*gamma*q-24*dq*q**2
       +32*dr*eps+24*dr*gamma*p)
    zero('full odd constant equation (10.3)',32*Jfull.coeff_monomial(1)-C)
    zero('no higher odd Jacobian terms',Jfull.as_expr()-Jfull.coeff_monomial(t**2)*t**2
         -Jfull.coeff_monomial(t)*t-Jfull.coeff_monomial(1))
    kk,ll,vv=s.symbols('k_odd l_odd v_odd')
    pp=rat(3,4)/eps*(q*vv-kk)
    D6=9*q**6/eps**2-6*kk*q**2/eps-rat(32,3)*eps*q+ll
    zero('isolated odd square identity (9.2)',
         (vv-3*q**3/eps)**2-D6-(vv**2-8*pp*q**2+rat(32,3)*eps*q-ll))

    u,c=s.symbols('u c')
    cases=[('nonsquare rational-centering',u,u,s.Integer(1),s.Integer(1)),
           ('monic homogeneous',u**2,u,s.Integer(0),s.Integer(0)),
           ('square leading rational-centering',u**2,u**2,s.Integer(1),s.Integer(1)),
           ('nonsquare contracted',u**3,u**2,s.Integer(0),s.Integer(0))]
    for name,H,Z,DD,ell0 in cases:
        VV=Z*c+DD; WW=s.cancel((VV**2-ell0)/H)
        # This verifies polynomial divisibility, not merely rational equality.\n        s.Poly(WW,u,c,domain=s.QQ)
        FF=WW**2+VV; GG=WW**3+rat(3,2)*VV*WW+rat(3,8)*H
        JJ=s.diff(FF,u)*s.diff(GG,c)-s.diff(FF,c)*s.diff(GG,u)
        zero(f'{name}: monomial Jacobian',JJ+rat(3,8)*Z*s.diff(H,u))
        zero(f'{name}: monic certificate',R4.subs({X:FF,Y:GG,T:H,ell:ell0}))
        zero(f'{name}: leading F',s.Poly(FF,c).LC()-(Z**2/H)**2)
        zero(f'{name}: leading G',s.Poly(GG,c).LC()-(Z**2/H)**3)

    VV=u*c+1; WW=u*c**2+2*c; FF=WW**2+VV; GG=WW**3+rat(3,2)*VV*WW+rat(3,8)*u
    residual=s.diff(FF,u)-(c/(2*u)-1/(2*u**2))*s.diff(FF,c)
    zero('displayed AD residual',residual-(4*c**2*u+c*u**2+8*c+u)/(2*u**2))
    nonzero('old AD hypothesis fails for displayed F',s.diff(residual,c))
    GGbad=GG-u/8
    JJbad=s.diff(FF,u)*s.diff(GGbad,c)-s.diff(FF,c)*s.diff(GGbad,u)
    nonzero('mutation: wrong 3H/8 coefficient introduces c-dependence',s.diff(JJbad,c))

    script=Path(__file__).resolve()
    proof=script.with_name('proof.md')
    report={
        'status':'AUTHOR EXACT-COMPUTATION-SCOPED PASS',
        'python':platform.python_version(),'sympy':s.__version__,
        'arithmetic':'Q polynomial identities; explicitly shown rational field expressions only',
        'proof_scope':'symbolic universal identities plus named calibration/mutation controls',
        'not_certified':['independent mathematical review','source-to-chart coverage',
                         'novelty','repository gate','Lean','remote publication'],
        'check_count':len(checks),'checks':checks,
        'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),
        'proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
    }
    text=json.dumps(report,indent=2)+'\n'
    if args.output:
        args.output.write_text(text,encoding='utf-8')
    print(text,end='')

if __name__=='__main__':
    main()

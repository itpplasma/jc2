#!/usr/bin/env python3
"""Exact algebra for the protected six-puncture star; not a topology verifier."""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    t, u, z, eta, x = sp.symbols('t u z eta x')
    R = sp.Rational
    checks: list[str] = []

    def equal(label: str, lhs: sp.Expr, rhs: sp.Expr = sp.S.Zero) -> None:
        if sp.cancel(lhs-rhs) != 0:
            raise AssertionError(label)
        checks.append(label)

    def require(label: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    p = t**6+t**4
    q = t**9+R(3,2)*t**7+R(3,8)*t**5-R(19,64)*t**3-R(3,32)*t
    P = u**4-u**6
    H = z**4-R(3,2)*z**3+R(3,8)*z**2+R(19,64)*z-R(3,32)
    Q = u*H.subs(z,u**2)
    equal('lawful real-form first coordinate', p.subs(t,sp.I*u),P)
    equal('lawful real-form second coordinate', q.subs(t,sp.I*u)/sp.I,Q)
    require('actual projection degree is six, not reduced degree two', sp.degree(p,t)==6)
    equal('critical-point exhaustion',sp.diff(P,u),2*u**3*(2-3*u**2))
    equal('smooth central germ',sp.diff(Q,u).subs(u,0),-R(3,32))
    equal('outer critical-fibre value',Q.subs(u,1),R(5,64))
    equal('two cusp derivatives vanish',sp.rem(sp.diff(Q,u),3*u**2-2,u))
    det = sp.diff(P,u,2)*sp.diff(Q,u,3)-sp.diff(Q,u,2)*sp.diff(P,u,3)
    equal('cusp determinant',sp.rem(det,3*u**2-2,u),-135)
    equal('cusp projection value',sp.rem(P,3*u**2-2,u),R(4,27))
    equal('cusp ordinate multiplier',H.subs(z,R(2,3)),R(31,1296))
    equal('other cusp-fibre parameters',sp.factor(P-R(4,27)),
          -(3*u**2-2)**2*(3*u**2+1)/27)
    equal('other cusp-fibre ordinates nonzero',H.subs(z,-R(1,3)),-R(431,5184))

    # A single exact specialized divided-difference resultant proves
    # generic injectivity: its nonvanishing rules out a common generic factor.
    a0 = sp.cancel(p/t)
    b0 = sp.cancel(q/t)
    resultant0 = sp.resultant(a0,b0,t)
    equal('normalization resultant at parameter zero',resultant0,-R(675,134217728))
    require('finite-birational certificate is nonzero',resultant0!=0)
    g = sp.gcd(sp.Poly(a0,t),sp.Poly(b0,t))
    require('independent specialized gcd characterization',g.degree()==0)

    B = (1+eta**2)/(1+eta**2+eta**4)
    equal('two positive squared roots have the same projection',
          (eta**2*B)**2*(1-eta**2*B), B**2*(1-B))
    minus = ((1-eta)**3*(eta**2+eta+1)*
             (5*eta**4-4*eta**3+13*eta**2-4*eta+5)/
             (64*(eta**2-eta+1)**4))
    plus = ((1+eta)**3*(eta**2-eta+1)*
            (5*eta**4+4*eta**3+13*eta**2+4*eta+5)/
            (64*(eta**2+eta+1)**4))
    equal('strict outer-minus-inner separation identity',
          H.subs(z,B)-eta*H.subs(z,eta**2*B),minus)
    equal('strict outer-plus-inner separation identity',
          H.subs(z,B)+eta*H.subs(z,eta**2*B),plus)
    equal('positive quartic sum-of-squares certificate',
          5*eta**4-4*eta**3+13*eta**2-4*eta+5,
          (eta-1)**2*(5*eta**2+6*eta+5)+15*eta**2)
    f = sp.expand(64*H.subs(z,-z))
    equal('imaginary-block strict convexity',sp.diff(f,z,2),768*z**2+576*z+48)
    equal('imaginary-block left endpoint',f.subs(z,0),-6)
    equal('imaginary-block right endpoint',f.subs(z,R(1,3)),-R(431,81))
    require('Sturm negative-axis cross-check',sp.Poly(H.subs(z,-z),z).count_roots(0,R(1,3))==0)
    require('internal real collision is explicitly retained',sp.Poly(H,z).count_roots(0,R(2,3))==1)

    H0 = t**3+t/2
    polynomials: list[dict[str,str|int]]=[]
    for j in range(1,7):
        raw = sp.Add(*(sp.binomial(R(2*j+1,2),k)*t**(6*j+3-2*k)
                       for k in range(3*j+2)))
        c = sp.cancel(sp.rem(sp.diff(raw,t),3*t**2+2,t)/(-R(3,2)))
        require(f'j={j}: correction coefficient is rational',bool(c.is_Rational))
        hj = sp.expand(raw-c*H0)
        equal(f'j={j}: both cusp jets retained',sp.rem(sp.diff(hj,t),3*t**2+2,t))
        require(f'j={j}: exact odd leading degree',sp.degree(hj,t)==6*j+3)
        equal(f'j={j}: odd polynomial',hj.subs(t,-t),-hj)
        if j==1:
            equal('first corrected deepest polynomial is the literal C303 member',hj,q)
        polynomials.append({'j':j,'c_j':str(c),'h_j':str(hj)})

    # Negative and mutation controls. These test failures, never create sources.
    badp=t**4+t**2
    badq=t**6+R(3,2)*t**4+R(3,8)*t**2
    T=sp.Symbol('T')
    badg=sp.gcd(sp.Poly(badp.subs(t,T)-badp,T,domain=sp.QQ.frac_field(t)),
                 sp.Poly(badq.subs(t,T)-badq,T,domain=sp.QQ.frac_field(t))).monic()
    equal('C277 nonbirational negative control',badg.as_expr(),T**2-t**2)
    require('mutation q+t fails cusp-jet requirement',
            sp.rem(sp.diff(q+t,t),3*t**2+2,t)!=0)
    require('mutation central derivative cancellation fails smoothness',
            sp.diff(q+R(3,32)*t,t).subs(t,0)==0)
    require('mutation dropped separation term is rejected',
            sp.cancel(H.subs(z,B)-eta*H.subs(z,eta**2*B)-(minus+eta))!=0)
    require('mutation replacing N by r is rejected',sp.degree(p,t)!=2)

    report = {
        'status':'PASS', 'scope':'exact algebra only; topology and source composition require paper review',
        'python':platform.python_version(), 'sympy':sp.__version__,
        'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'assertion_count':len(checks), 'checks':checks,
        'specialized_resultant':str(resultant0),
        'separation_minus':str(minus), 'separation_plus':str(plus),
        'finite_regression_not_universal_proof':polynomials,
        'independent_review':'NOT PERFORMED',
        'repository_gate':'NOT RUN', 'lean':'NOT RUN',
    }
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(text)
    print(f'PASS: {len(checks)} exact assertions; Python {platform.python_version()}; SymPy {sp.__version__}')
    print('Scope: algebraic certificates and negative/mutation controls, not a topology verifier.')
    print('checker_sha256='+report['checker_sha256'])

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Exact samples supporting result.md; not a universal proof or independent review."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import sympy as sp

x, y, z, w, T, U, V = sp.symbols('x y z w T U V')
counts: Counter[str] = Counter()


def check(group: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def equal(group: str, a: sp.Expr, b: sp.Expr = sp.Integer(0)) -> None:
    check(group, sp.cancel(sp.expand(a-b)) == 0)


def jac(p: sp.Expr, q: sp.Expr, s=x, t=y) -> sp.Expr:
    return sp.diff(p,s)*sp.diff(q,t)-sp.diff(p,t)*sp.diff(q,s)


def verify() -> dict:
    for m,k in ((2,2),(2,3),(3,2),(4,2)):
        P=x+y**m
        Q=y+P**k
        gx=U-(V-U**k)**m
        gy=V-U**k
        equal('automorphism_jacobian', jac(P,Q), 1)
        equal('both_inverse_compositions', gx.subs({U:P,V:Q}, simultaneous=True), x)
        equal('both_inverse_compositions', gy.subs({U:P,V:Q}, simultaneous=True), y)
        Pback=sp.expand(gx+gy**m)
        Qback=sp.expand(gy+Pback**k)
        equal('both_inverse_compositions', Pback, U)
        equal('both_inverse_compositions', Qback, V)
        f=2*P-3*Q+5
        equal('affine_parameter_relation', 2*P-3*Q+5-f)
        equal('polynomial_frame', jac(f,Q), 2)
        equal('polynomial_frame', jac(P,f), -3)

    # Independently expand the chain rule with an arbitrary source f. The
    # tested expression need not vanish; this verifies differentiation itself.
    P=x+y**2
    Q=y+P**2
    f=x*y+x**2
    aa=T**2+1
    bb=T**3-T
    cc=T**4+2*T
    H=aa.subs(T,f)*P+bb.subs(T,f)*Q+cc.subs(T,f)
    W=sp.diff(aa,T).subs(T,f)*P+sp.diff(bb,T).subs(T,f)*Q+sp.diff(cc,T).subs(T,f)
    equal('chain_rule', jac(H,Q), aa.subs(T,f)+W*jac(f,Q))
    equal('chain_rule', jac(P,H), bb.subs(T,f)+W*jac(P,f))
    acoef=T**2+1
    bcoef=T**3-T
    equal('commutator_on_parameter',
          (-acoef)*sp.diff(-bcoef,T)-(-bcoef)*sp.diff(-acoef,T),
          acoef*sp.diff(bcoef,T)-bcoef*sp.diff(acoef,T))

    for n,k in ((2,1),(3,1),(3,2),(5,2),(7,3)):
        P=x
        Q=-(y**n+x*y**k)
        W=n*y**(n-1)+k*x*y**(k-1)
        equal('whole_plane_non_keller_relation', y**n+P*y**k+Q)
        equal('whole_plane_non_keller_jacobian', jac(P,Q), -W)
        check('retained_critical_factor', sp.Poly(W,x,y).total_degree()>0)

    for e in (2,3,5,7):
        P=z**e
        Q=w/(e*z**(e-1))
        equal('punctured_full_jacobian', jac(P,Q,z,w), 1)
        equal('punctured_monic_relation', z**e-P)
        W=e*z**(e-1)
        equal('punctured_nonconstant_unit', W/(e*z**(e-1)), 1)
        equal('punctured_frame_identity', W*jac(z,Q,z,w), 1)
        check('punctured_scope_loss', sp.denom(sp.cancel(Q)).has(z))

    for m,n in ((1,2),(2,3),(2,5),(3,5),(4,7)):
        for tail in (sp.Integer(0), T):
            p=T**m
            q=T**n+tail
            dp,dq=sp.diff(p,T),sp.diff(q,T)
            g=sp.gcd(dp,dq)
            A=sp.cancel(dq/g)
            B=sp.cancel(-dp/g)
            C=sp.cancel((dp*q-dq*p)/g)
            incidence=sp.expand(A*U+B*V+C)
            top=sp.Poly(incidence,T).LC()
            equal('tangent_primitive_coefficients', sp.gcd(A,B), 1)
            check('constant_leading_coefficient', not top.free_symbols and top != 0)
            check('strict_incidence_degree', sp.degree(C,T)>max(sp.degree(A,T),sp.degree(B,T)))
            sweepP=p+w*dp
            sweepQ=q+w*dq
            equal('tangent_incidence', incidence.subs({U:sweepP,V:sweepQ}, simultaneous=True))
            equal('tangent_jacobian', jac(sweepP,sweepQ,T,w),
                  w*(sp.diff(p,T,2)*dq-dp*sp.diff(q,T,2)))
            check('nonlinear_sweep_scope', sp.degree(A,T)>0 or sp.degree(B,T)>0)

    h=1+x*y
    a=h**3*z+y**2*h*(4+3*x*y)
    b=y+3*x*h**2*z+3*x*y**2*(4+3*x*y)
    c=2*x-3*x**2*y-x**3*z
    mat=sp.Matrix([a,b,c]).jacobian([x,y,z])
    equal('higher_dimensional_actual_jacobian', mat.det(), -2)
    r=y+1/x
    equal('higher_dimensional_rational_relation', c*r**3-2*r**2+b*r-2*a)
    equal('higher_dimensional_rational_derivative', 3*c*r**2-4*r+b, 2/x)
    W=sp.cancel(c*r)
    check('higher_dimensional_integral_generator', sp.denom(W)==1)
    equal('higher_dimensional_monic_relation', W**3-2*W**2+b*c*W-2*a*c**2)
    aa,bb,cc=sp.symbols('aa bb cc')
    check('higher_dimensional_target_degree_loss', sp.Poly(aa*cc**2,aa,bb,cc).total_degree()==3)

    # Mutation: treating a NONCONSTANT leading coefficient as a constant
    # would incorrectly declare this rational parameter polynomial.
    r=x/y
    equal('nonmonic_mutation', y*r-x)
    check('nonmonic_mutation_has_source_pole', sp.denom(sp.cancel(r))==y)
    return {
        'status':'PASS',
        'sympy_version':sp.__version__,
        'total_checks':sum(counts.values()),
        'checks':dict(sorted(counts.items())),
        'scope':'Exact identity samples, not verification of universal quantifiers.',
        'independent_mathematical_review':'NOT RUN',
        'formal_kernel':'NOT RUN',
        'repository_ci':'NOT RUN'
    }


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    text=json.dumps(verify(),indent=2)+'\n'
    if args.output:
        args.output.write_text(text,encoding='utf-8')
    print(text,end='')


if __name__=='__main__':
    main()

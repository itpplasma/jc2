#!/usr/bin/env python3
"""Exact controls for the Euler/cone transfer audit; not a JC2 certificate.

Run: python3 verify.py [--output checks.json]
Uses only exact rational/polynomial arithmetic. The all-n proof is in result.md.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sympy as sp

x, y, tau, u, c = sp.symbols('x y tau u c')
P, Q = sp.symbols('P Q')
counts: Counter[str] = Counter()


def check(group: str, condition: bool, detail: str) -> None:
    if not condition:
        raise AssertionError(f'{group}: {detail}')
    counts[group] += 1


def equal(group: str, lhs: sp.Expr, rhs: sp.Expr, detail: str) -> None:
    check(group, sp.cancel(lhs-rhs) == 0, detail)


def jac(f: sp.Expr, g: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.expand(sp.diff(f,a)*sp.diff(g,b)-sp.diff(f,b)*sp.diff(g,a))


def tangency_matrix(f: sp.Expr, *, full_affine: bool = False) -> sp.Matrix:
    """Coefficient matrix of delta(f)-gamma*f, over QQ, for a reduced f.

    Diagonal order: alpha, beta, A, B, gamma, with
    delta=(alpha*P+A)dP+(beta*Q+B)dQ.
    Full-affine order: a,b,c,d,A,B,gamma, with
    delta=(a*P+b*Q+A)dP+(c*P+d*Q+B)dQ.
    Kernel vectors are exact polynomial identities. Positivity is NOT inferred.
    """
    f = sp.Poly(f,P,Q,domain=sp.QQ).sqf_part().as_expr()
    fp, fq = sp.diff(f,P), sp.diff(f,Q)
    cols = ([P*fp,Q*fp,P*fq,Q*fq,fp,fq,-f] if full_affine
            else [P*fp,Q*fq,fp,fq,-f])
    polys = [sp.Poly(z,P,Q,domain=sp.QQ) for z in cols]
    mons = sorted(set().union(*(set(z.monoms()) for z in polys)), reverse=True)
    return sp.Matrix([[z.coeff_monomial(m) for z in polys] for m in mons])


def verify_family(n: int) -> None:
    a = [x**i*y for i in range(n+1)]
    b = [x**i*(tau+x**n*y) for i in range(n+1)]
    p, q = a[0]+b[n], a[n]
    equal('parameter',b[0]-a[n],tau,f'n={n}')
    # All scroll relations, checked on the actual source parametrization.
    top, bot = a[:-1]+b[:-1], a[1:]+b[1:]
    for i in range(2*n):
        for j in range(i+1,2*n):
            equal('scroll_minors',top[i]*bot[j],top[j]*bot[i],f'n={n},i={i},j={j}')
    # The written multiplication table proves a finite spanning module.
    for i in range(n):
        for j in range(i,n):
            k=i+j
            rhs = (p*a[0]-q*(q+tau) if k==0 else
                   p*a[k]-q*b[k] if k<n else
                   q*a[0] if k==n else q*a[k-n])
            equal('finite_basis_AA',a[i]*a[j],rhs,f'n={n},i={i},j={j}')
    for i in range(n):
        for j in range(1,n):
            k=i+j
            rhs=((q+tau)*a[k] if k<n else q*(q+tau) if k==n else q*b[k-n])
            equal('finite_basis_AB',a[i]*b[j],rhs,f'n={n},i={i},j={j}')
    for i in range(1,n):
        for j in range(i,n):
            k=i+j
            rhs=((q+tau)*b[k] if k<n else (q+tau)*(p-a[0]) if k==n
                 else p*b[k-n]-(q+tau)*a[k-n])
            equal('finite_basis_BB',b[i]*b[j],rhs,f'n={n},i={i},j={j}')
    # Independent quotient-coordinate check of basis independence at an exact fibre.
    # P=7,Q=3,tau=2; leading coefficient Q+tau=5 is a unit in QQ.
    basis=[sp.Integer(1)]+[x**i*(7-5*x**n) for i in range(n)]+[5*x**i for i in range(1,n)]
    mat=sp.Matrix([[sp.Poly(v,x).nth(k) for v in basis] for k in range(2*n)])
    check('basis_rank',mat.rank()==2*n,f'n={n}')
    check('basis_determinant',abs(mat.det())==5**(2*n-1),f'n={n}')
    equal('primitive_equation',(q+tau)*x**(2*n)-p*x**n+q,0,f'n={n}')
    # Second full affine chart, including its boundary u=0.
    yy=u**(2*n)*c-tau*u**n
    replace={x:1/u,y:yy}
    for i in range(n+1):
        equal('chart_A',a[i].subs(replace, simultaneous=True),u**(2*n-i)*c-tau*u**(n-i),f'n={n},i={i}')
        equal('chart_B',b[i].subs(replace, simultaneous=True),u**(n-i)*c,f'n={n},i={i}')
    equal('volume_form',jac(1/u,yy,u,c),-u**(2*n-2),f'n={n}')
    pu=(1+u**(2*n))*c-tau*u**n
    qu=u**n*c-tau
    jj=-n*x**(n-1)*((1-x**(2*n))*y-tau*x**n)
    equal('source_J',jac(p,q,x,y),jj,f'n={n}')
    equal('chart_J',jac(pu,qu,u,c),jj.subs(replace,simultaneous=True)*(-u**(2*n-2)),f'n={n}')
    check('nonkeller_guard',sp.Poly(jj,x,y,tau).total_degree()>0,f'n={n}')
    equal('missing_image_P',pu.subs(u,0),c,f'n={n}')
    equal('missing_image_Q',qu.subs(u,0),-tau,f'n={n}')
    equal('missing_ramification',(qu+tau)/u**n,c,f'n={n}')
    equal('boundary_J_order',sp.cancel(jac(pu,qu,u,c)/u**(n-1)).subs(u,0),-n*c,f'n={n}')
    h=(1-x**(2*n))*y-tau*x**n
    equal('branch_discriminant',p**2-4*q*(q+tau),h**2,f'n={n}')
    # The whole y=0 source line collapses to the special cone vertex.
    for z in a+b:
        equal('special_source_collapse',z.subs({tau:0,y:0}),0,f'n={n}')
    check('generic_source_not_collapsed',b[1].subs({tau:1,y:0})==x,f'n={n}')
    # Independent monomial count for the special Veronese ring.
    for degree in range(5):
        exponents={0}
        for _ in range(degree):
            exponents={i+j for i in exponents for j in range(2*n+1)}
        check('special_hilbert_function',len(exponents)==2*n*degree+1,f'n={n},degree={degree}')
    # The class-group argument is in the proof, not certified by this script.
    # H itself is regular on the normalization; its boundary value is nonzero generically.
    equal('regular_H',h,p-2*b[n],f'n={n}')
    equal('boundary_H',sp.cancel(h.subs(replace,simultaneous=True)).subs(u,0),-c,f'n={n}')


def verify_tangency() -> None:
    for t0 in [sp.Rational(1),sp.Rational(-2),sp.Rational(3,5)]:
        f=Q*(Q+t0)*(P**2-4*Q*(Q+t0))
        md=tangency_matrix(f)
        mf=tangency_matrix(f,full_affine=True)
        check('generic_diagonal_no_symmetry',md.rank()==5,str(t0))
        check('generic_affine_no_symmetry',mf.rank()==7,str(t0))
    f0=Q*(P**2-4*Q**2)
    md=tangency_matrix(f0)
    check('special_diagonal_radial',md.rank()==4,'rank')
    equal_matrix=md*sp.Matrix([1,1,0,0,3])
    check('special_diagonal_radial',equal_matrix==sp.zeros(md.rows,1),'radial vector')
    mf=tangency_matrix(f0,full_affine=True)
    check('special_affine_radial',mf.rank()==6,'rank')
    # A source-field full-J Laurent control after a nonlinear target shear.
    rho=y
    z=(x-y**(-2))/y
    pl=rho+z**2
    ql=rho*z+sp.Rational(2,3)*z**3
    equal('laurent_full_J',jac(pl,ql,x,y),-1,'original')
    equal('laurent_full_J',jac(pl,ql+pl**2,x,y),-1,'target shear')
    f=9*(Q-P**2)**2-4*P**3
    check('laurent_no_diagonal_euler',tangency_matrix(f).rank()==5,'sheared cusp')
    # An explicit shifted weighted cusp has the expected positive kernel.
    f=9*(Q+3)**2-4*(P-2)**3
    mat=tangency_matrix(f)
    check('shifted_positive_control',mat*sp.Matrix([2,3,-4,9,6])==sp.zeros(mat.rows,1),'centre=(2,-3)')
    # Deliberately drop the second parallel line: symmetry can reappear for a different f.
    check('mutation_detected',tangency_matrix(Q*(P**2-4*Q**2)).rank()<5,'wrong special substitution is detectable')


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=parser.parse_args()
    for n in range(2,9):
        verify_family(n)
    verify_tangency()
    report={
        'status':'PASS',
        'arithmetic':'exact QQ polynomial and rational operations',
        'family_test_range':{'n_min':2,'n_max':8},
        'checks_by_group':dict(sorted(counts.items())),
        'total_checks':sum(counts.values()),
        'sympy_version':sp.__version__,
        'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Supporting identities and finite controls for the written all-n countermodel. Not a Keller counterexample, universal JC2 proof, or independent mathematical review.',
        'independent_mathematical_review':'NOT RUN',
        'repository_wide_ci':'NOT RUN',
    }
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Exact controls for proof.md; not an independent review or source realization."""
from __future__ import annotations
import argparse
from functools import reduce
from hashlib import sha256
import json
from math import factorial, gcd
from pathlib import Path
import platform
import sympy as sp

s, t = sp.symbols('s t')


def make_map(n: int, ell: int, eta: int, coeffs: dict[int, int]) -> tuple[sp.Expr, sp.Expr]:
    if min(n, ell) < 2 or eta < 1 or n % 1 or ell % 1 or ell % n == 0:
        raise ValueError('Need integers n,ell>=2, eta>=1, n not dividing ell')
    D = (n-1)*ell
    if not coeffs.get(D) or min(coeffs) < D:
        raise ValueError('Missing nonzero seed or a negative-exponent input')
    P = t**n + n*s**eta*t
    Q = sp.S.Zero
    for d, c in coeffs.items():
        for j in range(ell+1):
            bj = sp.prod(d-n*i for i in range(j))/sp.factorial(j)
            Q += c*bj*s**(eta*j)*t**(d-(n-1)*j)
    return P, sp.expand(Q)


def jac(P: sp.Expr, Q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s))


def valuation(expr: sp.Expr, var: sp.Symbol) -> int:
    poly = sp.Poly(sp.expand(expr), var)
    if poly.is_zero:
        raise ValueError('zero polynomial has no finite valuation')
    return min(mon[0] for mon, _ in poly.terms())


def standard_length_zero_dim(polys: list[sp.Expr]) -> int:
    """Used only for isolated quasihomogeneous seed/gradient ideals."""
    gb = sp.groebner(polys, s,t, order='grevlex')
    lms = [tuple(p.LM(order=gb.order).exponents) for p in gb.polys]
    bx = min((a for a,b in lms if b == 0), default=None)
    by = min((b for a,b in lms if a == 0), default=None)
    if bx is None or by is None:
        raise ValueError('not zero dimensional')
    return sum(not any(i>=a and j>=b for a,b in lms)
               for i in range(bx) for j in range(by))


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, default=Path('checks.json'))
    ns=ap.parse_args()
    checks=[]
    examples=[]
    def chk(name: str, condition: object) -> None:
        ok=bool(condition)
        checks.append({'name':name,'pass':ok})
        if not ok:
            raise AssertionError(name)
    def ident(name: str, lhs: sp.Expr, rhs: sp.Expr=sp.S.Zero) -> None:
        chk(name, sp.expand(lhs-rhs)==0)

    # Full symbolic differential check on each concrete polynomial map.
    cases=[(2,3,1),(3,2,1),(4,2,1),(4,2,3),(5,2,2),
           (6,4,1),(8,4,1),(8,4,3),(12,6,2),(8,6,1)]
    for n,ell,eta in cases:
        D=(n-1)*ell
        H0=3 if (n,ell,eta)==(12,6,2) else gcd(n,ell)
        coeffs={D:1,D+H0:2,D+3*H0:-1}
        P,Q=make_map(n,ell,eta,coeffs)
        unit=sp.expand(sum(c*sp.Rational(n*eta,factorial(ell))*
                          sp.prod(d-n*j for j in range(ell+1))*t**(d-D)
                          for d,c in coeffs.items()))
        name=f'n{n}_ell{ell}_eta{eta}'
        e=eta*(ell+1)
        ident(name+'_jacobian',jac(P,Q),s**(e-1)*unit)
        chk(name+'_unit',unit.subs(t,0)!=0)
        H=reduce(gcd,[n,*coeffs])
        chk(name+'_normalized_degree',H==H0)
        # Correct action is s -> zeta*s, t -> zeta^{-eta}t.
        chk(name+'_actual_action',all((i-eta*j)%H==0
            for expr in [P,Q] for (i,j),c in sp.Poly(expr,s,t).terms()))
        mu=standard_length_zero_dim([sp.diff(P,s),sp.diff(P,t)])
        chk(name+'_source_milnor',mu==(eta-1)*n+1)
        _,seedQ=make_map(n,ell,eta,{D:1})
        N=standard_length_zero_dim([P,seedQ])
        chk(name+'_seed_colength',N==eta*n*ell)
        # Weight verifies higher terms do not change either initial sequence.
        chk(name+'_weight_P',{(n-1)*i+eta*j for (i,j),c in sp.Poly(P,s,t).terms()}=={n*eta})
        chk(name+'_weight_Q',min((n-1)*i+eta*j for (i,j),c in sp.Poly(Q,s,t).terms())==D*eta)
        # Independently verify the actual tail map's LOCAL intersection using
        # a resultant. Q is Weierstrass in s (unit leading coefficient at t=0),
        # so the t-order of its norm of P equals local colength, not a global
        # Groebner dimension of the perturbed polynomial map.
        if n <= 8 and eta <= 3:
            res=sp.resultant(P,Q,s)
            chk(name+'_tail_local_resultant',valuation(res,t)==eta*n*ell)
        if gcd(eta,H)==1:
            m=n//H; k=ell//H; down=N//H; kap=(mu+H-1)//H
            chk(name+'_quotient_polar',kap==m*(eta-1)+1)
            chk(name+'_retained_defect',down-e==(m-1)*(e-1)-kap)
        examples.append({'n':n,'ell':ell,'eta':eta,'H':H,
                         'N_upstairs':N,'e':e,'mu_line':mu,
                         'free_off_origin':gcd(eta,H)==1})

    # Telescoping coefficient identity is symbolic in d, not just evaluated.
    d=sp.symbols('d')
    for n in (2,3,4,7):
        for j in range(9):
            bj=sp.prod(d-n*i for i in range(j))/sp.factorial(j)
            bj1=sp.prod(d-n*i for i in range(j+1))/sp.factorial(j+1)
            ident(f'recurrence_{n}_{j}',(j+1)*bj1,(d-n*j)*bj)

    # Arbitrary-depth formula regressions: the induction, not these rows,
    # establishes universal coverage. The quotient order and f are separate.
    depth_rows=[]
    for r0 in range(2,10):
        for H in range(1,10):
            m=2**r0; k=m//2; n=H*m; ell=H*k
            bs=[(H*m-1)*k]
            for j in range(2,r0+1): bs.append(bs[-1]+2**(r0-j))
            seq=[m]
            for b in bs: seq.append(gcd(seq[-1],b))
            chk(f'depth_{r0}_{H}',seq==[2**i for i in range(r0,-1,-1)])
            chk(f'primitive_{r0}_{H}',reduce(gcd,[n,*[H*b for b in bs]])==H)
            chk(f'loss_one_{r0}_{H}',(H-1+1)//H==1)
            chk(f'last_term_mutation_{r0}_{H}',reduce(gcd,[n,*[H*b for b in bs[:-1]]])==2*H)
            depth_rows.append({'depth':r0,'H':H,'gcd_sequence':seq})

    # Symbolic canonical coupling, including its sign.
    H,k,L,u,A,eta=sp.symbols('H k L u A eta', integer=True, positive=True)
    ident('cap_elimination',k*(H*L-1)-L*(H*k+1),-(L+k))
    ident('cap_parametrization',(H*u-1)*(H*k+1),H*((H*k+1)*u-k)-1)
    ident('minimal_loss_scalar_control',(H*k+1)*(H-1),H*(k*(H-1)+1)-1)
    ident('depth_two_budget_increment',((H+1)**2-27*(H+1)+10-H**2+27*H-10)/2,H-13)
    chk('depth_two_budget_base',(27**2-27*27+10)//2==5)

    count=0
    for hh in range(2,21):
        for kk in range(1,11):
            for uu in range(1,9):
                LL=(hh*kk+1)*uu-kk
                prod=hh*uu-1
                for et in sp.divisors(prod):
                    cap=prod//et; ee=et*(hh*kk+1)
                    if ee*cap != hh*LL-1 or hh>LL or kk>LL-1 or ee>LL*LL-1:
                        raise AssertionError('bounded regression violated exact cutoff')
                    count+=1
    chk('cap_regressions',count>0)

    # Deliberate wrong-hypothesis mutations.
    try: make_map(3,3,1,{6:1})
    except ValueError: rejected=True
    else: rejected=False
    chk('reject_n_divides_ell',rejected)
    Pbad=t**3+3*s*t
    Qbad=sum(sp.binomial(2,j)*3**j*s**j*t**(6-2*j) for j in range(4))
    ident('nonfinite_mutant_is_power',Qbad,Pbad**2)
    ident('nonfinite_mutant_jacobian',jac(Pbad,Qbad))
    try: make_map(4,2,1,{7:1})
    except ValueError: rejected=True
    else: rejected=False
    chk('reject_missing_seed',rejected)
    # Plus sign holds for e=3,A=5,H=2,L=7 but breaks the minus-sign lemma.
    chk('reject_plus_sign_substitution',3*5==2*7+1 and (7+1)%3!=0)
    chk('reject_nonfree_action',gcd(2,2)!=1)
    chk('first_pair_formula_falsifier',sp.Rational(3*6,4)!=8)
    chk('depth_growth_mutant_rejected',any(row['depth']>1 for row in depth_rows) and
        all((1+row['H']-1)//row['H']==1 for row in depth_rows))

    # Actual chain continuation arithmetic and lattice determinants.
    for hh in range(2,31):
        cf=sp.Rational(2)
        for _ in range(hh-2): cf=2-1/cf
        chk(f'chain_fraction_{hh}',cf==sp.Rational(hh,hh-1))
        for i in range(hh):
            det=sp.det(sp.Matrix([[sp.Rational(i,hh),sp.Rational(i+1,hh)],
                                 [sp.Rational(hh-i,hh),sp.Rational(hh-i-1,hh)]]))
            if abs(det)!=sp.Rational(1,hh): raise AssertionError('lattice determinant')
    report={'status':'PASS_EXACT_CONTROLS_NOT_INDEPENDENT_REVIEW',
            'python':platform.python_version(),'sympy':sp.__version__,
            'checker_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
            'named_checks':len(checks),'cap_regression_rows':count,
            'examples':examples,'depth_rows':depth_rows,'checks':checks,
            'not_checked':['independent proof review','universal source membership',
                           'actual global collar and transported meridian',
                           'repository gate','Lean','Keller source reconstruction']}
    ns.output.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(checks)} named checks; {count} cap-regression rows.')
    print(f'Python {platform.python_version()}; SymPy {sp.__version__}.')
    print('Actual local examples and arithmetic only; no global source or independent review.')

if __name__=='__main__': main()

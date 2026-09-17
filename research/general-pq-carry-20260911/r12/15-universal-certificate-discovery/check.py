#!/usr/bin/env python3
"""Independent exact oracles for R12-15; no numeric sampling or floating CAS.

Run: python3 check.py --json results.json
The report proves the all-degree/all-depth statements; these finite checks
are regressions, never substitutes for those proofs.
"""
from __future__ import annotations
import argparse
import json
import platform
from pathlib import Path
import sympy as s
from certificates import response_certificate, canonical_rows, resonant_depths

BASE = '4e547206fa4cb54efb3dbe521851959da1bd8575'
z, X, theta = s.symbols('z X theta')
checks: dict[str, int] = {}


def equal(group: str, actual: object, expected: object = 0) -> None:
    """Reject floats and check exact identities entrywise."""
    if isinstance(actual, s.MatrixBase):
        b = expected if isinstance(expected, s.MatrixBase) else s.zeros(*actual.shape)
        if actual.shape != b.shape:
            raise AssertionError((group, 'shape mismatch'))
        vals = list(actual-b)
    else:
        vals = [s.sympify(actual)-s.sympify(expected)]
    for val in vals:
        if val.has(s.Float):
            raise AssertionError((group, 'floating point forbidden', val))
        if s.cancel(s.expand(val)) != 0:
            raise AssertionError((group, val))
    checks[group] = checks.get(group, 0) + 1


def truth(group: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(group)
    checks[group] = checks.get(group, 0) + 1


def direct_matrix(B: s.Expr, parameter: s.Expr) -> s.Matrix:
    """Oracle: actual polynomial differentiation and SymPy long division."""
    d = s.Poly(B,z).degree()
    columns = []
    for k in range(1,d):
        q, _ = s.div(s.diff(B,z)*z**k, B, z)
        r = s.Poly(s.expand(k*z**(k-1)-parameter*q/d),z)
        columns.append(s.Matrix([r.nth(i) for i in range(d-1)]))
    return s.Matrix.hstack(*columns)


def finite_binomial(C: s.Expr, exponent: s.Expr, cap: int) -> list[s.Expr]:
    """Oracle: finite binomial theorem, NOT the producer's recurrence."""
    v = C-1
    result, choose, power = s.S.One, s.S.One, s.S.One
    for k in range(1,cap+1):
        choose = s.expand(choose*(exponent-k+1)/k)
        power = s.expand(power*v)
        power = sum(power.coeff(X,i)*X**i for i in range(cap+1))
        result += choose*power
    result = s.expand(result)
    return [result.coeff(X,i) for i in range(cap+1)]


def dual_reduce(e: s.Expr, eps: s.Symbol) -> s.Expr:
    e = s.expand(e)
    return s.expand(e.coeff(eps,0)+eps*e.coeff(eps,1))


def generic_checks() -> None:
    for d in range(2,10):
        cs = s.symbols('c1:'+str(d+1))
        B = z**d+sum(cs[i-1]*z**(d-i) for i in range(1,d+1))
        a = response_certificate(B,z,theta)
        H,P,W = a['H'],a['P'],a['W']
        n = d-1
        equal('generic_direct_division',H,direct_matrix(B,theta))
        C = 1+sum(cs[i-1]*X**i for i in range(1,d+1))
        for sign, mat in [(1,P),(-1,W)]:
            coeff = finite_binomial(C,sign*theta/d,d-2)
            for i in range(n):
                for j in range(n):
                    equal('independent_binomial',mat[i,j],coeff[j-i] if i<=j else 0)
        equal('generic_inverse',P*W,s.eye(n))
        equal('generic_conjugation',H*P,P*a['diagonal'])
        equal('generic_determinant',H.det(),(-1)**n*a['p'])
        equal('quotient_syzygy',a['eta']*H,a['p']*a['zeta'])
        equal('quotient_surjectivity',a['eta']*a['section'],s.ones(1,1))
        equal('lagrange_sum',sum(a['E']),1)
        for k in range(1,d):
            Hr,Pr,Wr = H.subs(theta,k),P.subs(theta,k),W.subs(theta,k)
            equal('all_resonant_left',Wr[k-1,:]*Hr)
            equal('all_resonant_right',Hr*Pr[:,k-1])
            equal('resonant_normalization',Wr[k-1,k-1],1)
            residue = finite_binomial(C,-s.Rational(k,d),d-2)
            explicit = s.Matrix(1,n,[0 if i<k-1 else residue[i-k+1]
                                    for i in range(n)])
            equal('independent_resonant_residue',Wr[k-1,:],explicit)
        # Direct cofactors, independent of the diagonal factorization.
        if d <= 6:
            equal('unit_cofactor_combination',
                  s.trace(a['cofactor_weight']*H.adjugate()),(-1)**(n-1))
        print(f'generic d={d}: PASS',flush=True)


def hostile_checks() -> None:
    eps,beta = s.symbols('epsilon beta')
    for d in [2,3,5,7]:
        for B in [z**d,(z-beta)**d,z**d+eps*z**(d-2)+1]:
            a = response_certificate(s.expand(B),z,theta)
            equal('zero_collision_dual_coefficients',a['H'],direct_matrix(s.expand(B),theta))
            equal('zero_collision_conjugation',a['H']*a['P'],a['P']*a['diagonal'])
    for d in range(2,8):
        for k in range(1,d):
            a = response_certificate(z**d+z**(d-1)+1,z,theta)
            expected = (-1)**k*s.factorial(k-1)*s.factorial(d-1-k)*eps
            actual = dual_reduce(a['H'].det().subs(theta,k+eps),eps)
            equal('nilpotent_fitting_multiplicity',actual,expected)
            truth('nilpotent_not_reduced',actual != 0)
    a=response_certificate(z**3+3*z**2+z+1,z,1)
    truth('fixed_row_control_fails',s.Matrix([[1,0]])*a['H'] != s.zeros(1,2))
    equal('adapted_row_control_passes',a['W'][0,:]*a['H'])
    # The operator can survive collisions although the contact adapter cannot.
    truth('collision_not_contact',s.gcd(s.diff(z**3,z),z**3) != 1)
    # Explicit known image and known nonimage over dual numbers for d=2.
    a=response_certificate(z**2+1,z,1+eps)
    equal('nilpotent_known_image',a['H']*s.Matrix([-1]),s.Matrix([eps]))
    equal('nilpotent_known_nonimage_class',(a['eta']*s.Matrix([1]))[0],1)
    print('collision, zero, nilpotent and fixed-row controls: PASS',flush=True)


def depth_checks() -> None:
    M,S,C=s.symbols('M S C',nonzero=True)
    # This is the determinant of an exact triangular polynomial source map,
    # with arbitrary earlier-row nonlinear couplings retained symbolically.
    # It calibrates the written all-N chain-rule/block-triangular proof.
    for d in [2,3,4]:
        n=d-1
        for N in [1,2,3]:
            aa=s.symbols('a0:'+str(N*n))
            out=[]
            for j in range(1,N+1):
                h=response_certificate(z**d+z**(d-1)+1,z,d*(S-j)/M)['H']
                cur=h*s.Matrix(aa[(j-1)*n:j*n])
                previous=sum(aa[:(j-1)*n],s.S.Zero)
                out.extend(C*cur[i]+(i+1)*previous**2 for i in range(n))
            J=s.Matrix(out).jacobian(aa)
            expected=C**(N*n)*s.prod(k-s.Rational(d,1)*(S-j)/M
                         for j in range(1,N+1) for k in range(1,d))
            equal('symbolic_depth_determinant',J.det(),expected)
    # Calibrations of one all-integer gcd formula, not Keller degree searches.
    for Mv,Sv,dv in [(6,5,2),(12,7,7),(35,12,6),(30,11,13),(60,22,10)]:
        brute=[(j,k) for j in range(1,Sv) for k in range(1,dv)
               if Mv*k==dv*(Sv-j)]
        equal('arithmetic_resonance_list',s.Matrix(resonant_depths(Mv,Sv,dv)),s.Matrix(brute))
        truth('no_late_response_resonance',all(j<Sv for j,k in brute))
    print('symbolic depth recurrence and resonance controls: PASS',flush=True)


def source_scheme_checks() -> dict[str,str]:
    lam,mu,nu,t=s.symbols('lambda mu nu t')
    h=z**2+1; k=z**3+s.Rational(3,2)*z
    a=canonical_rows(h,k,2,3,1,{2:lam,4:mu,6:nu},6,z)
    rho4,rho6=a['rho'][4],a['rho'][6]
    g1=mu+lam**2/3;g2=nu-lam**3/27
    equal('source_rho4',rho4,-g1)
    equal('source_rho6',rho6,-4*lam*g1/3-2*g2)
    equal('source_ideal_generator_1',g1,-rho4)
    equal('source_ideal_generator_2',g2,2*lam*rho4/3-rho6/2)
    for j in [1,2,3,5]: equal('source_other_early_rows',a['rho'][j])
    a0=lam/3
    F=t**2-a0+z**2*t**6/(t**2-a0)**2
    G=s.Rational(3,2)*z*t**3+z**3*t**9/(t**2-a0)**3
    equal('rational_completion_source',s.diff(F,z)*s.diff(G,t)-s.diff(F,t)*s.diff(G,z),-3*t**4)
    Delta=(-s.Rational(3,4)*z**2-1)*t**6+lam*t**4-lam**2*t**2/3+lam**3/27
    equal('rational_completion_defect',G**2-F**3,Delta)
    # Non-Laurentness is a coefficientwise divisibility obstruction.
    rem=s.rem(t**6,t**2-a0,t)
    equal('non_laurent_pole_remainder',rem,lam**3/27)
    truth('non_laurent_pole_nonzero',rem != 0)
    # Known line slice: no radical or first-order replacement.
    slice_gb=s.groebner([g1.subs({mu:0,nu:0}),g2.subs({mu:0,nu:0})],lam)
    equal('literal_double_point',slice_gb.polys[0].as_expr(),lam**2)
    Fdual=t**2*h+lam*(2*z**2-1)/3
    Gdual=t**3*k+lam*t*z**3
    equal('dual_pair_complete_source',dual_reduce(s.diff(Fdual,z)*s.diff(Gdual,t)
          -s.diff(Fdual,t)*s.diff(Gdual,z)+3*t**4,lam))
    equal('dual_pair_complete_defect',dual_reduce(Gdual**2-Fdual**3
          -((-s.Rational(3,4)*z**2-1)*t**6+lam*t**4),lam))
    # A finite corrected prefix alone must not be called complete.
    prefix=canonical_rows(h,k,2,3,1,{2:lam,4:-lam**2/3},6,z)
    equal('prefix_correction_still_fails',prefix['rho'][6],2*lam**3/27)
    print('exact source scheme, rational completion, nonreduced slice: PASS',flush=True)
    return dict(rho4=str(rho4),rho6=str(rho6),g1=str(g1),g2=str(g2),
                completion_F=str(F),completion_G=str(G),completion_defect=str(Delta),
                source_ideal='(mu+lambda^2/3, nu-lambda^3/27)',line_slice='(lambda^2)')


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--json',type=Path)
    args=parser.parse_args()
    generic_checks();hostile_checks();depth_checks();scheme=source_scheme_checks()
    result=dict(status='PASS',base_main=BASE,assertions=sum(checks.values()),groups=checks,
                exact_only=True,python=platform.python_version(),sympy=s.__version__,
                symbolic_generic_degrees=list(range(2,10)),
                direct_adjugate_degrees=list(range(2,7)),
                source_scheme=scheme,
                scope='Author proofs universal; finite regressions only. H9/H10 remain OPEN.',
                full_repository_gate='NOT RUN: standalone connected-file workspace, no repository clone')
    if args.json: args.json.write_text(json.dumps(result,indent=2)+'\n')
    print(f"PASS: {result['assertions']} exact assertion groups; no float arithmetic",flush=True)

if __name__=='__main__': main()

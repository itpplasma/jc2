#!/usr/bin/env python3
"""Self-audit of universal cross-block identities; not independent review."""
import hashlib
import json
from collections import Counter
from pathlib import Path
import sympy as S

COUNTS = Counter()
def verify(group, value):
    if not value:
        raise AssertionError(group)
    COUNTS[group] += 1

def main():
    L, E = S.symbols('L E')
    a = {r: S.Symbol('a' + str(r).replace('-', 'm')) for r in range(-5, 10)}
    a[9] = S.Integer(1)
    u,v,w,b,c,d,e = (a[r] for r in (5,4,3,8,7,2,1))
    m1,m2,m3,m4,m5 = (a[-i] for i in range(1,6))
    F = {k: S.Integer(0) for k in range(1,8)}
    for r in a:
        for i in range(5):
            for j in range(5):
                k = 5*i+6*j-r
                if k in F:
                    F[k] += a[r]*S.binomial(S.Rational(r,6),i+j)*S.binomial(i+j,i)*L**i*E**j
    F = {k:S.expand(vv) for k,vv in F.items()}
    Q = S.Rational
    written = {
        1:Q(5,6)*u*E+Q(3,8)*L**2+Q(2,3)*v*L+m1,
        2:Q(3,4)*L*E+Q(2,3)*v*E+Q(2,9)*b*L**2+Q(1,2)*w*L+m2,
        3:Q(3,8)*E**2+Q(4,9)*b*L*E+Q(1,2)*w*E+Q(7,72)*c*L**2+Q(1,3)*d*L+m3,
        4:Q(2,9)*b*E**2+Q(7,36)*c*L*E+Q(1,3)*d*E+Q(1,6)*e*L+m4,
        5:Q(7,72)*c*E**2+Q(1,6)*e*E-Q(5,72)*u*L**2+m5,
        6:-L*F[1]/6,
        7:-Q(5,72)*u*E**2-Q(3,16)*L**2*E-Q(2,9)*v*L*E-m1*E/6-Q(4,81)*b*L**3-w*L**2/8-m2*L/3,
    }
    for k in written:
        verify('all_column_block_compilation', S.expand(F[k]-written[k]) == 0)
    A4=16*b/27; B4=(189*c-256*b**2)/729
    C4=-32*b*(189*c-128*b**2)/19683
    A5=7*c/27; B5=-112*b*c/729
    C5=-(3645*u+1323*c**2-1792*c*b**2)/19683
    R4=S.Poly(S.expand(F[4]-A4*F[3]-B4*F[2]-C4*F[1]),L,E)
    R5=S.Poly(S.expand(F[5]-A5*F[3]-B5*F[2]-C5*F[1]),L,E)
    verify('quadratic_cancellation', R4.total_degree()<=1)
    verify('quadratic_cancellation', R5.total_degree()<=1)
    eta=R4.coeff_monomial(E); theta=R4.coeff_monomial(L)
    kappa=R5.coeff_monomial(E); U=S.expand(A4*C4-C5)
    identities=[A4**2+B4-A5, A4*B4+C4-B5, A5*A4+B5,
                A5*B4+C5+5*u/27, kappa-theta-A4*eta-5*u*U/6]
    for identity in identities:
        verify('universal_parameter_compatibility', S.expand(identity)==0)
    for expression in [A4,B4,C4,A5,B5,C5,U]+list(R4.coeffs())+list(R5.coeffs()):
        verify('no_parameter_denominators', not S.denom(S.together(expression)).free_symbols)
    # Exact quotient splitting, independent of the t-degree argument.
    D,P,H,J,K,M,O=S.symbols('D P H J K M O')
    f={1:P*D-H,2:H*D-J,3:J*D-K,4:K*D-M,5:M*D+P*L/6-O}
    kform=A4*J+B4*H+C4*P; mform=A5*J+B5*H+C5*P
    r4=S.expand((f[4]-A4*f[3]-B4*f[2]-C4*f[1]).subs({K:kform,M:mform}, simultaneous=True))
    r5=S.expand((f[5]-A5*f[3]-B5*f[2]-C5*f[1]).subs({K:kform,M:mform}, simultaneous=True))
    verify('quotient_remainders', S.expand(r4-U*P)==0)
    verify('quotient_remainders', S.expand(r5-(-5*u*H/27+A5*C4*P+L*P/6-O))==0)
    # A bounded integer audit of the infinite-tail inequality in the paper.
    degree_cases=0; monomial_cases=0
    for beta in range(2,51):
        for s in range(1,beta):
            if not beta<2*s or not 3*s<2*beta:
                continue
            h=2*s-beta
            verify('degree_strata', 0<h<s and s+h<beta)
            verify('degree_strata', 5*beta<=6*beta-2)
            for i in range(9):
                for j in range(9):
                    for r in range(-5,10):
                        k=5*i+6*j-r
                        if k>=8:
                            if not i*s+j*(beta-1)<(k-5)*beta:
                                raise AssertionError((beta,s,i,j,r,k))
                            monomial_cases+=1
            degree_cases+=1
    verify('bounded_later_block_audit', monomial_cases>0)
    # Boundary violation is retained, not incorrectly promoted to a theorem.
    verify('upper_boundary_control', S.simplify(F[6].subs({L:S.Symbol('t')**2,E:0,**{x:0 for x in a.values() if x!=1}})/S.Symbol('t')**6)==-Q(1,16))
    report={'status':'PASS','checks':sum(COUNTS.values()),'groups':dict(COUNTS),
            'degree_strata':degree_cases,'bounded_monomial_cases':monomial_cases,
            'sympy_version':S.__version__,
            'scope':'universal identities plus finite degree controls; author proof, no independent review',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(report,sort_keys=True,indent=2))

if __name__=='__main__': main()

#!/usr/bin/env python3
"""Exact supporting checks for residual-cover comparison; not a JC2 certificate."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import sympy as s

COUNTS: Counter[str] = Counter()

def check(group: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(group)
    COUNTS[group] += 1

def zero(expr) -> bool:
    return s.cancel(s.expand(expr)) == 0

def parts(n: int, minimum: int = 1):
    if n == 0:
        yield ()
    for a in range(minimum, n + 1):
        for tail in parts(n - a, a):
            yield (a,) + tail

def permutation(lengths: tuple[int, ...]) -> list[int]:
    out: list[int] = []
    for n in lengths:
        start = len(out)
        out.extend(start + (j + 1) % n for j in range(n))
    return out

def orbit_count(mapping: dict) -> int:
    unseen = set(mapping)
    count = 0
    while unseen:
        count += 1
        current = next(iter(unseen))
        while current in unseen:
            unseen.remove(current)
            current = mapping[current]
    return count

def ramification_checks() -> None:
    for degree in range(2, 13):
        for lengths in parts(degree):
            sigma = permutation(lengths)
            action = {(a, b): (sigma[a], sigma[b])
                      for a in range(degree) for b in range(degree) if a != b}
            cycles = orbit_count(action)
            first_defect = degree - len(lengths)
            pair_defect = degree * (degree - 1) - cycles
            relative = len(lengths) * degree - sum(gcd(a, b) for a in lengths for b in lengths)
            check('ordered_pair_orbit_oracle',
                  pair_defect - (degree - 1) * first_defect == relative)
            check('gcd_local_formula', relative == sum(b - gcd(a, b) for a in lengths for b in lengths))
            for retained in range(1, lengths.count(1) + 1):
                check('retained_mark_bound', relative >= retained * first_defect)
            # Geometric one-cycles can be omitted. Never label all of them retained.
            if lengths.count(1) >= 2 and first_defect:
                check('missing_unramified_guard', relative >= first_defect)
    for n in range(2, 13):
        lengths = (1, n)
        relative = sum(b - gcd(a, b) for a in lengths for b in lengths)
        check('sharp_single_retained', relative == n - 1)
    for a in range(1, 13):
        for b in range(1, 13):
            g = gcd(a, b)
            check('tame_normalization_exponents', a * (b // g) == b * (a // g))
            check('tame_relative_length', g * (b // g - 1) == b - g)

def multiplication_matrix(poly, variable):
    p = s.Poly(poly, variable)
    degree = p.degree()
    return s.Matrix(degree, degree, lambda i, j: s.rem(variable ** (j + 1), poly, variable).expand().coeff(variable, i))

def trace_gram(matrix):
    n = matrix.rows
    powers = [s.eye(n)]
    for _ in range(2*n - 2):
        powers.append(powers[-1] * matrix)
    return s.Matrix(n, n, lambda i, j: s.trace(powers[i+j]))

def algebra_checks() -> None:
    t, z, u, y = s.symbols('t z u y')
    for n in range(2, 8):
        gram = trace_gram(multiplication_matrix(z**n-u, z))
        disc = s.factor(gram.det())
        check('trace_discriminant_oracle', zero(disc-s.discriminant(z**n-u, z)))
        retained_plus_ramified = s.diag(s.Integer(1), gram)
        check('orthogonal_sheet_removal', zero(retained_plus_ramified.det()-disc))
        check('ramification_not_deleted', s.degree(disc, u) == n-1)
        p = sum(z**j*t**(n-1-j) for j in range(n)) / (n*t**(n-1))
        check('laurent_diagonal_idempotent', zero(s.rem(p*p-p, z**n-t**n, z)))
        check('laurent_diagonal_value', zero(p.subs(z,t)-1))
        check('laurent_full_J', zero(s.diff(t**n,t)*s.diff(y/(n*t**(n-1)),y)-1))
        # On D(t), the discriminant power becomes a nonzero constant times a unit.
        check('laurent_discriminant_unit', zero(disc.subs(u,t**n) / t**(n*(n-1)) - disc.subs(u,1)))
    h = t**3-3*t
    q = z**2+t*z+t**2-3
    total = z**3-3*z-h
    derivative = 3*(t**2-1)
    check('cubic_factorization', zero(total-(z-t)*q))
    e = q/derivative
    check('cubic_idempotent', zero(s.rem(e*e-e,total,z)))
    check('cubic_diagonal_value', zero(e.subs(z,t)-1))
    check('cubic_full_J_localized', zero(s.diff(h,t)*s.diff(y/derivative,y)-1))
    disc_total = s.discriminant(total,z)
    disc_res = s.discriminant(q,z)
    check('cubic_discriminant_unit_factor', zero(disc_total-derivative**2*disc_res))
    check('cubic_residual_discriminant', zero(disc_res-3*(4-t**2)))
    check('cubic_retained_branch_plus', zero(q.subs(t,2)-(z+1)**2))
    check('cubic_retained_branch_minus', zero(q.subs(t,-2)-(z-1)**2))
    check('cubic_norm_unit_emergence', zero(s.resultant(q,z**2-1,z)-(t**2-4)*(t**2-1)))
    # A trace Gram calculation independent of the discriminant formula.
    gram = trace_gram(multiplication_matrix(total,z))
    vectors = [e,1-e,z*(1-e)]
    change = s.Matrix(3,3,lambda i,j:s.expand(s.rem(vectors[j],total,z)).coeff(z,i))
    transformed = change.T*gram*change
    expected = s.diag(1,trace_gram(multiplication_matrix(q,z)))
    check('cubic_orthogonal_trace_block', all(zero(x) for x in transformed-expected))
    # Non-Keller whole-plane mutation: the section does not split at retained ramification.
    p2 = (z+t)/(2*t)
    check('nonkeller_J_guard', s.diff(t**2,t) != 1)
    check('nonkeller_idempotent_pole', s.denom(s.cancel(p2)) == 2*t)
    check('normalization_changes_discriminant', s.discriminant(z**2-t**2,z) == 4*t**2)
    # Concrete cubic cusp control, including the infinity correction.
    degree, genus, infinity_points = 3,1,1
    r_finite = 4
    check('cubic_cusp_original_RH', r_finite == degree+2*genus-2+infinity_points)
    pair_degree, pair_finite, pair_infinite = 6,12,4
    pair_genus = (pair_finite+pair_infinite-2*pair_degree+2)//2
    check('cubic_cusp_pair_genus', pair_genus == 3)
    check('cubic_relative_RH', 2*pair_genus-2 == 2*(2*genus-2)+4)
    check('infinity_not_discarded', (pair_finite-2*pair_degree+2)//2 != pair_genus)

def pivot_checks() -> None:
    x,y = s.symbols('x y')
    for P,Q in [(x,y),(x+y**2,y),(x+y**2,y+(x+y**2)**2)]:
        Px,Py,Qx,Qy = s.diff(P,x),s.diff(P,y),s.diff(Q,x),s.diff(Q,y)
        kappa = s.expand(Px*Qy-Py*Qx)
        check('polynomial_source_J', kappa == 1)
        p,q = P-2,Q+1
        for r,ss in ((2,3),(3,4)):
            T = q**r-p**ss
            Tx,Ty = s.diff(T,x),s.diff(T,y)
            check('source_gradient_syzygy_P', zero(Tx*Qy-Ty*Qx+ss*kappa*p**(ss-1)))
            check('source_gradient_syzygy_Q', zero(Px*Ty-Py*Tx-r*kappa*q**(r-1)))
    # Saturation equality alone loses arbitrary infinity length.
    Z,X,Y,W = s.symbols('Z X Y W')
    for n in (1,2,5,11):
        basis = s.groebner([Z**n*X,W*Z-1],W,X,Z)
        check('saturation_loses_degree', basis.reduce(X)[1] == 0 and n > 0)
    Cohn = s.Matrix([[1+x*y,-x**2],[y**2,1-x*y]])
    check('determinant_without_integrability', Cohn.det() == 1)
    check('nonintegrable_columns', s.diff(Cohn[0,0],y) != s.diff(Cohn[1,0],x))
    def homog(poly, degree):
        terms = s.Poly(s.expand(poly),x,y).terms()
        return s.expand(sum(c*X**i*Y**j*Z**(degree-i-j) for (i,j),c in terms))
    for P,Q in [(x,y),(x,x**2+y),(x+y**2,y+(x+y**2)**2)]:
        p,q = s.Poly(P,x,y).total_degree(),s.Poly(Q,x,y).total_degree()
        Ph,Qh = homog(P,p),homog(Q,q)
        Px,Py,Qx,Qy = s.diff(Ph,X),s.diff(Ph,Y),s.diff(Qh,X),s.diff(Qh,Y)
        check('homogeneous_J_pure_infinity', zero(Px*Qy-Py*Qx-Z**(p+q-2)))
        for r,ss in ((2,3),(2,4)):
            P0,Q0=P-2,Q+1
            T=s.expand(Q0**r-P0**ss)
            degree=s.Poly(T,x,y).total_degree()
            D=max(r*q,ss*p); nu=D-degree
            Th,P0h,Q0h=homog(T,degree),homog(P0,p),homog(Q0,q)
            check('padded_cusp_cancellation', zero(Q0h**r*Z**(D-r*q)-P0h**ss*Z**(D-ss*p)-Z**nu*Th))
            Tx,Ty=s.diff(Th,X),s.diff(Th,Y)
            check('homogeneous_syzygy_P', zero(Z**nu*(Tx*Qy-Ty*Qx)+ss*Z**(p+q-2+D-ss*p)*P0h**(ss-1)))
            check('homogeneous_syzygy_Q', zero(Z**nu*(Px*Ty-Py*Tx)-r*Z**(p+q-2+D-r*q)*Q0h**(r-1)))

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args = parser.parse_args()
    ramification_checks(); algebra_checks(); pivot_checks()
    result = dict(status='PASS', checks_by_group=dict(sorted(COUNTS.items())),
                  total_checks=sum(COUNTS.values()), arithmetic='exact integers and QQ rational functions',
                  scope='Finite supporting identities and countercontrols; not universal proof certification.',
                  independent_mathematical_review='NOT RUN', jc2_completed=False,
                  verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  sympy_version=s.__version__)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__ == '__main__':
    main()

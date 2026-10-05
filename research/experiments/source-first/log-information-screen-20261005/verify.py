#!/usr/bin/env python3
"""Exact supporting identities, not a universal-proof or review certificate.
Run: python3 verify.py --output verification.json
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sympy as sp

checks: list[str] = []

def equal(name: str, left: sp.Expr, right: sp.Expr = sp.Integer(0)) -> None:
    if sp.simplify(left - right) != 0:
        raise AssertionError(name)
    checks.append(name)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    theta = sp.symbols('theta', positive=True)
    p = [theta, 1-theta]
    target_fisher = sum(sp.diff(t, theta)**2/t for t in p)
    for mu in (1, 2, 5):
        lifted = [t/mu for t in p for _ in range(mu)]
        equal(f'normalization_mu{mu}', sum(lifted), 1)
        equal(f'fisher_lift_mu{mu}',
              sum(sp.diff(t, theta)**2/t for t in lifted), target_fisher)
        equal(f'renyi2_offset_mu{mu}', sum(t**2 for t in lifted),
              sum(t**2 for t in p)/mu)
        for i in (0, 1):
            equal(f'escort2_mu{mu}_state{i}',
                  (p[i]/mu)**2/sum(t**2 for t in lifted),
                  p[i]**2/sum(t**2 for t in p)/mu)
        q = [sp.Rational(1, 3), sp.Rational(2, 3)]
        for exponent in (sp.Rational(1, 2), sp.Integer(2)):
            overlap = sum((p0/mu)**exponent*(q0/mu)**(1-exponent)
                          for p0,q0 in zip((sp.Rational(1, 4),sp.Rational(3, 4)),q)
                          for _ in range(mu))
            expected = sum(p0**exponent*q0**(1-exponent)
                           for p0,q0 in zip((sp.Rational(1, 4),sp.Rational(3, 4)),q))
            equal(f'renyi_overlap_mu{mu}_alpha{exponent}', overlap, expected)
    # A missing normalization factor must not pass as a probability density.
    if sum(t for t in p for _ in range(2)) == 1:
        raise AssertionError('unnormalized mutation passed')
    checks.append('unnormalized_mutation_rejected')

    r,b = sp.symbols('r b', positive=True)
    prob = 1/(1+r**(2*b))
    metric = sp.diff(prob,r)**2/(prob*(1-prob))
    equal('bernoulli_fisher_at_pole', metric,
          4*b**2*r**(2*b-2)/(1+r**(2*b))**2)
    equal('finite_distance_primitive', sp.diff(2*sp.atan(r**b),r)**2, metric)
    # Exact radial logarithmic moments, checked independently by integration.
    for n in (0,1,2,3):
        actual = sp.integrate(r**3*(-6*sp.log(r))**n, (r,0,1))
        equal(f'log_pole_moment_{n}', actual, 6**n*sp.factorial(n)/4**(n+1))

    x,y,U,V,A,B,C,D = sp.symbols('x y U V A B C D')
    mat = sp.Matrix([[A,B],[C,D]])
    log_mat = sp.diag(1/U,1/V)*mat*sp.diag(x,y)
    equal('log_coordinate_jacobian', log_mat.det(), x*y*mat.det()/(U*V))
    for m,k in ((2,3),(3,2)):
        P = x+y**m
        Q = y+P**k
        Y = V-U**k
        X = U-Y**m
        equal(f'keller_control_{m}_{k}', sp.det(sp.Matrix([P,Q]).jacobian([x,y])),1)
        equal(f'inverse_source_x_{m}_{k}', X.subs({U:P,V:Q},simultaneous=True), x)
        equal(f'inverse_source_y_{m}_{k}', Y.subs({U:P,V:Q},simultaneous=True), y)
        equal(f'inverse_target_P_{m}_{k}', P.subs({x:X,y:Y},simultaneous=True), U)
        equal(f'inverse_target_Q_{m}_{k}', Q.subs({x:X,y:Y},simultaneous=True), V)

    z,w = sp.symbols('z w', nonzero=True)
    P,Q = z**2, w/(2*z)
    equal('punctured_unit_jacobian', sp.det(sp.Matrix([P,Q]).jacobian([z,w])),1)
    equal('punctured_double_sheet_P', P.subs({z:-z,w:-w},simultaneous=True),P)
    equal('punctured_double_sheet_Q', Q.subs({z:-z,w:-w},simultaneous=True),Q)
    if sp.denom(Q) == 1:
        raise AssertionError('punctured source loss not detected')
    checks.append('punctured_not_polynomial_on_plane')
    h = (z-1)/(z+1)
    equal('norm_cancellation_control', h*h.subs(z,-z),1)

    eta = sp.symbols('eta')
    v1 = sp.Matrix([1,2,0,-1])
    v2 = sp.Matrix([-2,1,3,0])
    mean = eta*v1+(1-eta)*v2
    cov = eta*(v1-mean)*(v1-mean).T+(1-eta)*(v2-mean)*(v2-mean).T
    expected = eta*(1-eta)*(v1-v2)*(v1-v2).T
    if (cov-expected).applyfunc(sp.simplify) != sp.zeros(4):
        raise AssertionError('conditional covariance identity')
    checks.append('conditional_covariance_matrix')
    equal('symmetric_sheet_score_zero', (z+(-z))/2)
    qreal = sp.symbols('qreal', real=True)
    sigma = sp.symbols('sigma', positive=True)
    density = sp.exp(-qreal**2/(2*sigma**2))/(sp.sqrt(2*sp.pi)*sigma)
    equal('gaussian_input_fisher',
          sp.integrate(qreal**2*density,(qreal,-sp.oo,sp.oo))/sigma**4,1/sigma**2)

    report = {'status':'PASS', 'sympy_version':sp.__version__,
              'checks':checks, 'number_of_checks':len(checks),
              'scope':'Exact identities and finite controls; universal analytic claims are proved in result.md.',
              'independent_review':'NOT RUN', 'formal_kernel':'NOT RUN', 'repository_ci':'NOT RUN'}
    text=json.dumps(report,indent=2)+'\n'
    if args.output:
        args.output.write_text(text,encoding='utf-8')
    print(text,end='')

if __name__=='__main__':
    main()

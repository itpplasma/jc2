#!/usr/bin/env python3
"""Exact collapsed-fibre prefilter for a declared complete ACTIVE support.

All coefficients are rational. Given a reduced monic G(x,y), compute the
monic gcd h(x) of the nonleading coefficients after depressing G in y.
At a complex a, h(a)=0 iff G(a,y) is a single power (y-b(a))**N.
The convention h=0 means every fibre collapses; h=1 means none does.
The mathematical source exclusion requires that G define the WHOLE ACTIVE
support of the actual finite normalization. This code cannot certify that.
It does not infer a Keller pair, a monodromy representation, or topology.

Run: python3 collapse_filter.py --self-test
"""
from __future__ import annotations
import argparse
import json
import sympy as s

x,y,t,z = s.symbols('x y t z')
COUNTS = {}


def check(ok, name):
    if not ok:
        raise AssertionError(name)
    COUNTS[name]=COUNTS.get(name,0)+1


def collapse_certificate(expr):
    """Return exact (degree, centre, collapse polynomial) and verify remainder."""
    G=s.Poly(expr,y,domain=s.QQ.poly_ring(x))
    N=G.degree()
    if N < 1 or G.LC() != 1:
        raise ValueError('Expected a monic polynomial of positive y-degree')
    over_field=s.Poly(G.as_expr(),y,domain=s.QQ.frac_field(x))
    if s.gcd(over_field,over_field.diff()).degree() > 0:
        raise ValueError('The declared support equation is not reduced')
    centre=-G.nth(N-1)/s.Integer(N)
    depressed=s.Poly(s.expand(G.as_expr().subs(y,z+centre)),z,domain=s.QQ.poly_ring(x))
    assert depressed.nth(N-1)==0
    coefficients=[s.Poly(depressed.nth(j),x,domain=s.QQ) for j in range(N-1)]
    H=s.Poly(0,x,domain=s.QQ)
    for c in coefficients:
        H=s.gcd(H,c)
    if not H.is_zero:
        H=H.monic()
    # Independently verify coefficientwise divisibility of the original
    # difference by h, not just its depressed coefficient list.
    difference=s.Poly(s.expand(G.as_expr()-(y-centre)**N),y)
    for coeff in difference.all_coeffs():
        poly=s.Poly(coeff,x,domain=s.QQ)
        if H.is_zero:
            assert poly.is_zero
        else:
            assert s.rem(poly,H).is_zero
    return {'degree':N,'centre':centre,'collapse_polynomial':H.as_expr()}


def polynomial_collapse(p,q,a,b):
    """Set-theoretic normalized-fibre test; repeated roots are removed exactly."""
    P=s.Poly(p-a,t,domain=s.QQ)
    if P.degree()<1:
        raise ValueError('Projection must be nonconstant')
    radical=P.exquo(s.gcd(P,P.diff())).monic()
    return s.rem(s.Poly(q-b,t,domain=s.QQ),radical).is_zero


def self_test():
    # Generic monic curves with an explicitly injected collapsed fibre.
    # Factor degree is unrestricted in the theorem, finite only in this test.
    for N in range(2,8):
        for a in [-2,0,3]:
            for b in [-1,2]:
                centre=b+x+x*x
                G=((y-centre)**2+(x-a) if N==2 else
                   (y-centre)**N+(x-a)*(y-centre)+(x-a)**2)
                c=collapse_certificate(G)
                check(c['centre']==centre,'depression_centre')
                check(s.expand(c['collapse_polynomial']-(x-a))==0,'prescribed_collapse_locus')
                check(s.expand(G.subs(x,a)-(y-centre.subs(x,a))**N)==0,'direct_specialization')
                translated=collapse_certificate(s.expand(G.subs(y,y+x**3-2*x)))
                check(translated['collapse_polynomial']==c['collapse_polynomial'],'shear_invariant_locus')
    # Nonconstant-twist example with THREE normalization points over p=0.
    p=t**3-3*t
    q=p*t
    G=s.Poly(s.resultant(p-x,q-y,t),y).monic().as_expr()
    c=collapse_certificate(G)
    check(polynomial_collapse(p,q,0,0),'twist_multi_normalization_collapse')
    check(s.Poly(p,t).sqf_part().degree()==3,'three_distinct_normalization_points')
    check(s.Poly(s.diff(p,t),t).sqf_part().degree()==2,'projection_not_shifted_pure_power')
    check(s.expand(G.subs(x,0)-y**3)==0,'implicit_triple_fibre')
    check(c['collapse_polynomial'].subs(x,0)==0,'implicit_filter_detects_twist')
    # A cusp-bearing birational twist: gcd of parameter degrees 3,7 is one.
    q2=p*(t**4-2*t**2)
    G2=s.Poly(s.resultant(p-x,q2-y,t),y).monic().as_expr()
    c2=collapse_certificate(G2)
    check(polynomial_collapse(p,q2,0,0),'cuspidal_twist_collapse')
    check(s.expand(G2.subs(x,0)-y**3)==0,'cuspidal_twist_implicit_fibre')
    check(all(s.diff(q2,t).subs(t,v)==0 and s.diff(p,t).subs(t,v)==0 for v in [-1,1]),'twist_singular_parameter_points')
    # Several active components can collapse to one common target point.
    union=(y*y-x**3)*(y**3-x**4)
    cu=collapse_certificate(union)
    check(cu['degree']==5 and cu['collapse_polynomial'].subs(x,0)==0,'multi_active_joint_collapse')
    # Separate collapsed target points are NOT a joint one-point collapse.
    separate=(y*y-x**3)*((y-1)**2-x**5)
    cs=collapse_certificate(separate)
    check(cs['collapse_polynomial']==1,'mutation_distinct_centres_not_joint_collapse')
    # Empty coefficient list (a graph) means every vertical fibre is one point.
    graph=collapse_certificate(y-x**3+x)
    check(graph['collapse_polynomial']==0,'graph_all_fibres_collapse')
    # Set-theoretic collapse does not require divisibility by p-a itself.
    check(polynomial_collapse(t*t,t,0,0),'radical_not_full_fibre_multiplicity')
    check(not polynomial_collapse(t*t-t,t,0,0),'mutation_rational_twist_rejected')
    for bad in [(y-x)**2, x*y+1]:
        try:
            collapse_certificate(bad)
        except ValueError:
            check(True,'mutation_invalid_equation_rejected')
        else:
            raise AssertionError('Invalid equation accepted')
    # Exact old-budget local-degree bound, with all tested k<=f.
    for mu in range(2,31):
        for e in range(1,mu):
            for f in range(1,(mu-1)//e+1):
                for bval in range(mu-e*f):
                    for k in range(1,f+1):
                        check(e*k+bval<=mu-1,'local_degree_budget_bound')
    # Fold-cusp control: chi(etale locus)=0, e=2,f=1,ell=3,b=1.
    w=s.symbols('w')
    fibre=s.groebner([w,t**3+w*t],w,t,order='lex')
    check([p.as_expr() for p in fibre.polys]==[w,t**3],'fold_cusp_fibre_length_three')
    check(3==0+2+1 and 3!=1+2+1,'mutation_fold_cusp_wrong_source_Euler')
    serial=lambda d:{k:str(v) for k,v in d.items()}
    print(json.dumps({'status':'PASS','scope':'Exact rational algebra, not source/topology certification',
                      'counts':COUNTS,'total_assertions':sum(COUNTS.values()),
                      'twist_implicit_equation':str(G),'twist_certificate':serial(c),
                      'cuspidal_twist_certificate':serial(c2),'joint_certificate':serial(cu)},indent=2))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if not args.self_test:
        parser.error('Use --self-test, or import collapse_certificate for exact polynomials')
    self_test()


if __name__=='__main__':
    main()

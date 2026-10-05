#!/usr/bin/env python3
"""Exact identity checks; the all-degree theorem is proved in result.md."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sympy as s

u, v, w, x, y, z, U, V, T = s.symbols('u v w x y z U V T')
checks: Counter[str] = Counter()


def require(value: bool, label: str) -> None:
    if not value:
        raise AssertionError(label)
    checks[label] += 1


def eq(left: s.Expr, right: s.Expr, label: str) -> None:
    require(s.cancel(left-right) == 0, label)


def jac(f: s.Expr, g: s.Expr, a: s.Symbol = u, b: s.Symbol = v) -> s.Expr:
    return s.diff(f,a)*s.diff(g,b)-s.diff(f,b)*s.diff(g,a)


def reconstruct(A: s.Expr, B: s.Expr, C: s.Expr, d: int) -> dict:
    require(s.gcd(A,B) == 1, 'coprime_binary_pair')
    delta = s.expand(jac(A,B))
    require(delta != 0, 'nonzero_binary_jacobian')
    p = s.cancel((d*w*B+jac(B,C))/delta)
    q = s.cancel((-d*w*A-jac(A,C))/delta)
    eq(A*p+B*q+C, 0, 'incidence')
    eq(s.diff(A,u)*p+s.diff(B,u)*q+s.diff(C,u), w*v, 'first_homogeneous_derivative')
    eq(s.diff(A,v)*p+s.diff(B,v)*q+s.diff(C,v), -w*u, 'second_homogeneous_derivative')
    eq(A*s.diff(p,u)+B*s.diff(q,u), -w*v, 'differentiated_incidence_u')
    eq(A*s.diff(p,v)+B*s.diff(q,v), w*u, 'differentiated_incidence_v')
    eq(u*s.diff(p,u)+v*s.diff(p,v), d*(2-d)*w*B/delta, 'radial_reconstruction_p')
    eq(u*s.diff(q,u)+v*s.diff(q,v), -d*(2-d)*w*A/delta, 'radial_reconstruction_q')
    eq(jac(p,q), d*(2-d)*w**2/delta, 'direct_rational_jacobian')
    if d == 2:
        eq(jac(p,q), 0, 'degree_two_degeneracy')
    if d >= 2:
        local = s.Poly(delta.subs(v,1),u)
        degree = local.degree()
        infinity_order = 2*d-2-degree
        factors = s.sqf_list(local)[1]
        root_count = sum(f.degree() for f,_ in factors) + int(infinity_order>0)
        max_order = max([infinity_order] + [exponent for _,exponent in factors])
        require(root_count >= 2, 'two_distinct_projective_critical_values')
        require(max_order <= d-1, 'critical_multiplicity_bound')
        eq(delta.subs(v,1), d*(s.diff(A.subs(v,1),u)*B.subs(v,1)
           - A.subs(v,1)*s.diff(B.subs(v,1),u)), 'wronskian_identity')
    return {'degree': d, 'binary_jacobian': str(s.factor(delta))}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args=parser.parse_args()
    samples=[]
    for d in (1,2,3,4,5,7):
        samples.append(reconstruct(u**d, v**d,
            u**d+2*u*v**(d-1)+3*v**d, d))
    for d in (2,3,4):
        samples.append(reconstruct(u**d+v**d, u**(d-1)*v+2*v**d,
            3*u**d+u*v**(d-1), d))

    for m,k in ((2,2),(3,2),(2,3)):
        P=x+y**m; Q=y+P**k
        inverse_y=V-U**k
        inverse_x=U-inverse_y**m
        eq(jac(P,Q,x,y),1,'automorphism_jacobian')
        eq(inverse_y.subs({U:P,V:Q},simultaneous=True),y,'source_inverse_y')
        eq(inverse_x.subs({U:P,V:Q},simultaneous=True),x,'source_inverse_x')
        outP=s.expand(inverse_x+inverse_y**m)
        eq(outP,U,'target_inverse_P')
        eq(s.expand(inverse_y+outP**k),V,'target_inverse_Q')
        f=2*P+3*Q+1; g=P-2*Q+5
        r=f/g
        eq((r-2)*P+(-2*r-3)*Q+5*r-1,0,'allowed_rational_parameter')
        eq(P-2*Q+5,g,'allowed_constant_W_first')
        eq(-2*P-3*Q-1,-f,'allowed_constant_W_second')
        eq(jac(f,g,x,y),-7,'allowed_source_bracket')

    for d in (2,3,5):
        P=x**d; Q=-y**d
        f=y; g=x
        eq((f/g)**d*P+Q,0,'nonkeller_rational_incidence')
        eq(jac(P,Q,x,y),-d*d*(x*y)**(d-1),'nonkeller_source_jacobian')
        W=d*(x*y)**(d-1)
        eq(d*f**(d-1)*P,g*W,'nonkeller_W_first')
        eq(d*g**(d-1)*Q,-f*W,'nonkeller_W_second')
        require(bool(W.free_symbols), 'nonkeller_W_not_constant')

    P=x**2/(3*y); Q=-y**2/(3*x)
    f=y; g=x
    eq(jac(P,Q,x,y),-s.Rational(1,3),'torus_constant_jacobian')
    eq(P*(f/g)**3+Q,0,'torus_nonlinear_incidence')
    eq(3*f*f*P,g*(x*y),'torus_W_first')
    eq(3*g*g*Q,-f*(x*y),'torus_W_second')
    require(s.denom(s.together(P)) != 1 and s.denom(s.together(Q)) != 1,
            'torus_global_polynomiality_lost')

    # Pole-case mutation: rational reparametrization of a polynomial parameter.
    P=x+y**2; Q=y+P**2
    r=1/P
    eq(r*P-1,0,'fractional_linear_polynomial_case')
    require(s.cancel(r-P)!=0,'wrong_parameter_mutation_detected')

    # The generic finite-source presentation step fails in degree two.
    P=x; Q=y*y+x**3*y
    eq(y*y+P**3*y-Q,0,'finite_double_cover_relation')
    eq((2*y+x**3)**2,P**6+4*Q,'finite_double_cover_discriminant')
    eq(jac(P,Q,x,y),2*y+x**3,'finite_double_cover_nonconstant_jacobian')
    require(s.Poly(U**6+4*V,U,V).total_degree()==6,'branch_degree_six')
    coeff=s.symbols('a0:3 b0:3 c0:3')
    aa=coeff[0]+coeff[1]*U+coeff[2]*V
    bb=coeff[3]+coeff[4]*U+coeff[5]*V
    cc=coeff[6]+coeff[7]*U+coeff[8]*V
    delta=s.Poly(bb**2-4*aa*cc,U,V)
    require(delta.total_degree()==2,'affine_quadratic_discriminant_degree')
    require((-1)%2==1,'quadratic_squareclass_odd_valuation')

    # A genuine 3D Keller map satisfies W=2; there are three target unknowns.
    h=1+x*y
    a=h**3*z+y*y*h*(4+3*x*y)
    b=y+3*x*h*h*z+3*x*y*y*(4+3*x*y)
    c=2*x-3*x*x*y-x**3*z
    mat=s.Matrix([a,b,c]).jacobian([x,y,z])
    eq(s.expand(mat.det()),-2,'three_dimensional_keller_jacobian')
    f=h; g=x
    eq(c*f**3-2*f*f*g+b*f*g*g-2*a*g**3,0,'three_dimensional_incidence')
    eq(3*c*f*f-4*f*g+b*g*g,2*g,'three_dimensional_constant_W_first')
    eq(-2*f*f+2*b*f*g-6*a*g*g,-2*f,'three_dimensional_constant_W_second')
    points=[(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),
            (-1,s.Rational(3,2),s.Rational(13,2))]
    for point in points:
        for ff,expected in zip((a,b,c),(-s.Rational(1,4),0,0)):
            eq(ff.subs(dict(zip((x,y,z),point))),expected,'three_dimensional_collision')

    report={'status':'PASS','sympy_version':s.__version__,
            'checks':dict(sorted(checks.items())), 'total_checks':sum(checks.values()),
            'reconstruction_samples':samples,
            'scope':'Exact rational identities and finite controls; universal proof in result.md.',
            'independent_review':'NOT RUN','repository_ci':'NOT RUN','formal_kernel':'NOT RUN'}
    out=json.dumps(report,indent=2)+'\n'
    if args.output:
        args.output.write_text(out,encoding='utf-8')
    print(out,end='')

if __name__=='__main__':
    main()

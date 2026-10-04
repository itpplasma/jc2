#!/usr/bin/env python3
"""Exact supporting tests. This is not independent mathematical review or JC2 proof."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from math import gcd
from pathlib import Path
import random
import sympy as s

x,y,t=s.symbols('x y t')
counts=Counter()

def ck(label, value):
    if not bool(value): raise AssertionError(label)
    counts[label]+=1

def eq(a,b): return s.expand(a-b)==0

def deg(p):
    p=s.Poly(s.expand(p),x,y)
    return -1 if p.is_zero else int(p.total_degree())

def jac(u,v): return s.expand(s.diff(u,x)*s.diff(v,y)-s.diff(u,y)*s.diff(v,x))

def compose(f,a): return tuple(s.expand(p.subs({x:a[0],y:a[1]}, simultaneous=True)) for p in f)

def mono(d): return [x**i*y**(n-i) for n in range(d+1) for i in range(n+1)]

def coefficient_matrix(columns, degree):
    powers=[s.Poly(m,x,y).monoms()[0] for m in mono(degree)]
    cols=[s.Poly(s.expand(p),x,y) for p in columns]
    return s.Matrix([[p.coeff_monomial(m) for p in cols] for m in powers])

def correction_possible(base, tangent, budgets):
    """Solve all coefficients of the actual t^2 determinant, without degree-test oracle."""
    P,Q=base; U,V=tangent; p,q=budgets
    ac=s.symbols(f'a0:{len(mono(p))}'); bc=s.symbols(f'b0:{len(mono(q))}')
    A=sum(c*m for c,m in zip(ac,mono(p)))
    B=sum(c*m for c,m in zip(bc,mono(q)))
    determinant=jac(P+t*U+t**2*A,Q+t*V+t**2*B)
    residual=s.expand(determinant).coeff(t,2)
    equations=s.Poly(residual,x,y).coeffs()
    M,rhs=s.linear_eq_to_matrix(equations,(*ac,*bc))
    return M.rank()==M.row_join(rhs).rank()

def two_jet_tests():
    records=[]
    for m in range(2,5):
        U=x**m; V=-m*x**(m-1)*y
        ck('hamiltonian_divergence',eq(s.diff(U,x)+s.diff(V,y),0))
        ck('quadratic_error',eq(jac(U,V),-m*m*x**(2*m-2)))
        for d in sorted({m,2*m-2,2*m-1}):
            possible=correction_possible((x,y),(U,V),(d,d))
            ck('independent_coefficient_solve',possible==(d>=2*m-1))
            records.append(dict(m=m,budget=d,second_order_exists=possible))
        A=s.Rational(m*m,2*m-1)*x**(2*m-1)
        ck('explicit_second_order_correction',eq(jac(x+t*U+t*t*A,y+t*V).coeff(t,2),0))
    rng=random.Random(104)
    for d in [2,3,4]:
        # Each is a genuine Hamiltonian tangent; mixed degree couplings are retained.
        K=sum(rng.randint(-2,2)*m for m in mono(d+1))
        U,V=-s.diff(K,y),s.diff(K,x)
        expected=deg(jac(U,V))<=d-1
        ck('random_coefficient_crosscheck',correction_possible((x,y),(U,V),(d,d))==expected)
    # A nonidentity Keller base and a degree-admissible genuine deformation.
    P,Q=x+y*y,y
    U,V=y,0
    ck('nonidentity_base_admissible',correction_possible((P,Q),(U,V),(2,1)))
    # General-base obstruction can be nonzero too; tangent induced by X_K.
    K=-x*x*y
    U=jac(K,P); V=jac(K,Q)
    ck('general_base_tangent',eq(jac(U,Q)+jac(P,V),0))
    p,q=deg(U),deg(V)
    possible=correction_possible((P,Q),(U,V),(p,q))
    records.append(dict(nonidentity_base=True,budgets=[p,q],second_order_exists=possible))
    return records

def geometry_and_gap_tests():
    # Symbolic Hessian formula, arbitrary symbolic polynomial coefficients for several n.
    z=s.symbols('z')
    for n in [2,3,4,6]:
        cc=s.symbols(f'c0:{n+1}')
        f=sum(cc[i]*z**i for i in range(n+1))
        K=sum(cc[i]*x**(n-i)*y**i for i in range(n+1))
        expected=(n-1)*x**(2*n-4)*(n*f*s.diff(f,z,2)-(n-1)*s.diff(f,z)**2).subs(z,y/x)
        ck('binary_hessian_identity',s.cancel(s.hessian(K,(x,y)).det()-expected)==0)
    for a,b,m in [(1,0,2),(0,1,3),(1,2,4),(2,-1,3)]:
        ell=a*x+b*y
        H=(-b*ell**m,a*ell**m)
        F=(x+t*H[0],y+t*H[1]); G=(x-t*H[0],y-t*H[1])
        ck('shear_jacobian',eq(jac(*F),1))
        ck('shear_first_inverse',all(eq(k,v) for k,v in zip(compose(F,G),(x,y))))
        ck('shear_second_inverse',all(eq(k,v) for k,v in zip(compose(G,F),(x,y))))
        ck('shear_degree_budget',max(deg(F[0]),deg(F[1]))==m)
    # Gap endpoint with nonlinear terms in [m,d] and d<2m-1.
    for m,d in [(2,2),(3,4),(4,6)]:
        ell=x+2*y; phi=sum(ell**k for k in range(m,d+1))
        H=(-2*phi,phi); F=(x+H[0],y+H[1]); G=(x-H[0],y-H[1])
        ck('known_type_gap_jacobian',eq(jac(*F),1))
        ck('known_type_gap_inverse',all(eq(k,v) for k,v in zip(compose(F,G),(x,y))))
    # Exact non-shear tangent allowed when sufficient degree headroom exists.
    F=(x+t*y*y,y+t*(x+t*y*y)**2)
    G=(x-t*(y-t*x*x)**2,y-t*x*x)
    ck('nonshear_arc_jacobian',eq(jac(*F),1))
    ck('nonshear_arc_degree_cap',max(map(deg,F))==4)
    ck('nonshear_arc_inverse',all(eq(k,v) for k,v in zip(compose(F,G),(x,y))))
    U,V=s.expand(F[0]).coeff(t,1),s.expand(F[1]).coeff(t,1)
    ck('nonshear_tangent_survives',jac(U,V)!=0 and correction_possible((x,y),(U,V),(4,4)))
    # Wrong determinant-one substitution does not produce integrable gradients.
    M=s.Matrix([[1+x*y,-x*x],[y*y,1-x*y]])
    ck('matrix_determinant_one',eq(M.det(),1))
    ck('matrix_columns_not_gradients',any(s.diff(M[0,j],y)!=s.diff(M[1,j],x) for j in range(2)))

def orbit_tests():
    records=[]
    source_changes=[(x,y),(x+y,y),(y,x),(x,y+x*x),(x+y*y,y)]
    # All targets are actual automorphisms, with both affine endpoint patterns.
    target_changes=[(x,y),(x+y,y),(y,x),(x+y*y,y),(x,y+x*x),
                    (x+y,y+2*x),(y+(x+y*y)**2,x+y*y)]
    # Rectangular pairs are deliberately NOT asserted Keller.
    for u,v,r,ss in [(1,1,2,3),(2,1,2,3)]:
        P=x**(r*u)*y**(r*v)+x**(r*u)+y+1
        Q=2*x**(ss*u)*y**(ss*v)+y**(ss*v)+x
        for alpha in source_changes:
            pa,qa=compose((P,Q),alpha); L=u*deg(alpha[0])+v*deg(alpha[1])
            ck('unique_corner_degree',deg(pa)==r*L and deg(qa)==ss*L)
            for theta in target_changes:
                out=compose(theta,(pa,qa)); degrees=[deg(z) for z in out]
                ck('target_orbit_bounds',min(degrees)>=r*L and max(degrees)>=ss*L)
                ck('target_orbit_divisibility',all(k%L==0 for k in degrees))
            records.append(dict(rectangle=[u,v,r,ss],source_degrees=list(map(deg,alpha)),output_degrees=[r*L,ss*L]))
    # Mutation: dropping the northeast-corner/nondivisibility premises allows descent.
    F=(x+y*y,y); G=(x-y*y,y)
    ck('orbit_hypothesis_mutation',compose(G,F)==(x,y))
    # Pure integer arithmetic checks reachability necessity on a bounded test window.
    def allowed(n): return n==1 or n==8 or s.isprime(n) or (n%2==0 and s.isprime(n//2))
    for u in range(1,15):
        for v in range(1,15):
            g=gcd(u,v)
            claim=g in {1,2} or (u==v and (s.isprime(g) or g==4))
            observed=any(allowed(u*a+v*b) for a,b in [(1,k) for k in range(1,41)]+[(k,1) for k in range(1,41)])
            # Only finite checks; Dirichlet is proved/imported separately in the written argument.
            ck('reachability_small_integer_control',bool(claim)==observed)
    return records

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json'))
    args=ap.parse_args()
    two=two_jet_tests(); geometry_and_gap_tests(); orbit=orbit_tests()
    report={'status':'PASS','arithmetic':'exact symbolic QQ; symbolic polynomial coefficients',
            'sympy_version':s.__version__,'check_groups':dict(sorted(counts.items())),
            'checks':sum(counts.values()),'second_order_cases':two,'orbit_cases':orbit,
            'independent_mathematical_review':'NOT RUN','jc2_completed':False,
            'interpretation':'Finite identity/mutation checks support the written arguments; no source is a claimed counterexample and no universal theorem follows from loop bounds.',
            'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':report['status'],'checks':report['checks']}))

if __name__=='__main__': main()

#!/usr/bin/env python3
"""Exact samples for the written branch-presentation obstruction.

Run: python verify.py --output verification.json
Requires Python 3 and SymPy. Samples do not certify universal quantifiers.
"""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import sympy as s

U, V, T, x, y, z, w = s.symbols('U V T x y z w')
counts = Counter()

def equal(group, a, b=0):
    if s.cancel(s.expand(a-b)) != 0:
        raise AssertionError(group)
    counts[group] += 1

def require(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1

def jac(a, b, X, Y):
    return s.diff(a,X)*s.diff(b,Y)-s.diff(a,Y)*s.diff(b,X)

def quotient_dimension(polys):
    """Count standard monomials using the computed Groebner leading ideal."""
    gb=s.groebner(polys,U,V,order='lex',domain=s.QQ)
    require('zero_dimensional_tjurina_ideal',gb.is_zero_dimensional)
    powers=[p.LM(order=gb.order).exponents for p in gb.polys]
    bu=min(a for a,b in powers if b==0)
    bv=min(b for a,b in powers if a==0)
    return sum(not any(i>=a and j>=b for a,b in powers)
               for i in range(bu) for j in range(bv))

samples=[]
for p in (3,5,7):
    k=2*p-1
    H=T**p+U**k*T-V
    B=p**p*V**(p-1)+(p-1)**(p-1)*U**(k*p)
    eps=(-1)**(p*(p-1)//2)
    equal('full_discriminant',s.discriminant(H,T),eps*B)
    F1=x; F2=y**p+x**k*y
    equal('source_equation',H.subs({U:F1,V:F2,T:y},simultaneous=True))
    equal('source_jacobian',jac(F1,F2,x,y),p*y**(p-1)+x**k)
    # Critical-source elimination: all generic branch points really are critical values.
    rem=s.rem(B.subs({U:x,V:F2}),p*y**(p-1)+x**k,y,domain=s.QQ.frac_field(x))
    equal('critical_image',rem)
    require('coprime_branch_exponents',s.gcd(p-1,k*p)==1)
    tau=(p-2)*(k*p-1)
    equal('tjurina_weighted_euler',
          s.Rational(1,k*p)*U*s.diff(B,U)+s.Rational(1,p-1)*V*s.diff(B,V), B)
    observed=quotient_dimension([B,s.diff(B,U),s.diff(B,V)])
    require('tjurina_dimension',observed==tau)
    cap=(2*p-2)*(2*p-3)
    require('presentation_bound_violated',tau>cap)
    samples.append({'field_degree':p,'source_exponent':k,
                    'branch_exponents':[p-1,k*p],
                    'tjurina_number':tau,'incidence_bound':cap})

# An all-parameter arithmetic identity proves the strict inequality for p>=3.
n=s.symbols('n',integer=True,nonnegative=True)
p=n+3
expr=(p-2)*(p*(2*p-1)-1)-(2*p-2)*(2*p-3)
equal('all_degree_gap',expr,2*n**3+9*n**2+11*n+2)

# The universal cubic discriminant is quartic in coefficients.
a,b,c,d=s.symbols('a b c d')
D=s.discriminant(a*T**3+b*T**2+c*T+d,T)
equal('universal_cubic_discriminant',D,b*b*c*c-4*a*c**3-4*b**3*d-27*a*a*d*d+18*a*b*c*d)
require('cubic_coefficient_degree',s.Poly(D,a,b,c,d).total_degree()==4)

# Changes of target coordinates do not change the local Tjurina algebra.
B=4*U**15+27*V**2
for exponent in (2,3):
    pull={U:U,V:V-U**exponent}
    transformed=s.expand(B.subs(pull,simultaneous=True))
    equal('target_shear_jacobian',jac(U,V+U**exponent,U,V),1)
    equal('target_shear_inverse_1',(V-U**exponent).subs({V:V+U**exponent}),V)
    equal('target_shear_inverse_2',(V+U**exponent).subs({V:V-U**exponent}),V)
    equal('gradient_chain_v',s.diff(transformed,V),s.diff(B,V).subs(pull,simultaneous=True))
    equal('gradient_chain_u',s.diff(transformed,U)+exponent*U**(exponent-1)*s.diff(transformed,V),
          s.diff(B,U).subs(pull,simultaneous=True))
    require('changed_coordinate_tjurina',quotient_dimension([transformed,s.diff(transformed,U),s.diff(transformed,V)])==14)

# Positive control: a cubic that genuinely has an affine-incidence generator.
Hsmall=T**3+U*T-V
Bsmall=4*U**3+27*V**2
equal('positive_incidence',Hsmall.subs({U:x,V:y**3+x*y,T:y},simultaneous=True))
equal('positive_discriminant',s.discriminant(Hsmall,T),-Bsmall)
require('positive_tjurina',quotient_dimension([Bsmall,s.diff(Bsmall,U),s.diff(Bsmall,V)])==2)

# Mutation: a nonlinear noninvertible target change is NOT an allowed automorphism.
equal('forbidden_target_jacobian',jac(U**5,V,U,V),5*U**4)
require('forbidden_target_not_unimodular',s.Poly(5*U**4,U,V).total_degree()>0)

report={'status':'PASS','sympy_version':s.__version__,'checks':dict(sorted(counts.items())),
        'total_checks':sum(counts.values()),'samples':samples,
        'scope':'Finite exact samples support formulas. Quantified proofs are in result.md.',
        'independent_review':'NOT RUN','formal_kernel':'NOT RUN','repository_ci':'NOT RUN'}
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path)
args=parser.parse_args()
text=json.dumps(report,indent=2)+'\n'
if args.output:
    args.output.write_text(text,encoding='utf-8')
print(text,end='')

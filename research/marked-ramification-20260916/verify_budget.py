#!/usr/bin/env python3
"""Exact regressions for the marked ramification budget; no numerical roots."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sympy as s

w, q, X, Y, t, c, lam, cp, cm = s.symbols('w q X Y t c lam cp cm')
counts = Counter()
def check(condition, name):
    assert condition, name
    counts[name] += 1

def zero(expression, name):
    check(s.cancel(expression) == 0, name)

def J(f, g, x=X, y=Y):
    return s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x)

def rad(poly):
    return s.Poly(poly,w).sqf_part().monic().as_expr()

def audit_D(D, label):
    R = s.diff(D,w)
    rr = rad(R)
    L = s.cancel((D**2-1)/(R*rr))
    check(s.denom(L).is_number, label+': polynomial_leaf_quotient')
    N=s.degree(D,w); nr=s.degree(rr,w)
    check(s.degree(L,w)==N+1-nr,label+': exact_leaf_count')
    check(s.degree(s.gcd(L,s.diff(L,w)),w)==0,label+': squarefree_leaves')
    check(s.degree(s.gcd(L,R),w)==0,label+': disjoint_ramification')
    zero(s.rem(s.Poly(D**2-1,w),s.Poly(R,w)).as_expr(),label+': critical_values')
    return s.factor(L)

for T in [w*(w-1),w*(w*w+s.Rational(4,9)),w*(w-1)*(w-2)*(w+1)]:
    z=X*X*Y
    r=s.cancel(T.subs(w,z)/(X*X))
    check(s.denom(r).is_number,'native_chart_polynomial')
    zero(X*X*r-T.subs(w,z),'native_surface_relation')
    zero(J(X,z)-X*X,'native_qw')
    zero(J(X,r)-s.diff(T,w).subs(w,z),'native_qr')
    zero(J(z,r)-2*X*r,'native_wr')

# H^{-1}=t: coefficients in the exact marked specialization.
series=s.series(s.sqrt(1-c*t*t)*(1/t**3+(c/2+lam)/t),t,0,5).removeO().expand()
zero(series.coeff(t,1)+(3*c*c+4*lam*c)/8,'marked_g1')
zero(series.coeff(t,2),'marked_g2')
zero(series.coeff(t,3)+(c**3+lam*c*c)/8,'marked_g3')
difference=(-(cp**3+lam*cp**2)+(cm**3+lam*cm**2))/8
zero(difference.subs(lam,-3*(cp+cm)/4)+(cp-cm)**3/32,'two_values_distinct')

for N in range(1,13):
    D=s.chebyshevt(N,2*w-1).expand()
    R=s.diff(D,w)
    L=audit_D(D,'Chebyshev')
    zero(D*D-1-w*(w-1)*R*R/(N*N),'Chebyshev_Pell')
    check(s.degree(L,w)==2,'Chebyshev_exactly_two_leaves')
    zero(s.rem(s.Poly(L,w),s.Poly(w*(w-1),w)).as_expr(),'Chebyshev_marked_T')
    check(R.subs(w,0)!=0 and R.subs(w,1)!=0,'Chebyshev_regular_endpoints')
    if N>=2:
        F=q*q*R*R+D
        G=q**3*R**3+s.Rational(3,2)*D*q*R+s.Rational(3,8)*(D*D-1)/(q*R)
        B=q*q*J(F,G,q,w)
        zero(B-s.Rational(3,8)*(D*D-1),'truncated_pair_full_bracket')
        check(s.degree(s.cancel(B),w)>0,'truncated_pair_not_Keller')

for N in range(2,13):
    D=2*w**N-1
    L=audit_D(D,'Power')
    check(s.degree(L,w)==N,'power_all_leaves_on_one_fibre')
    zero(s.rem(s.Poly(L,w),s.Poly(w**N-1,w)).as_expr(),'power_circle_polynomial')

D=2*w**3*(4-3*w)-1
L=audit_D(D,'branched_quartic')
T=(3*w-4)*(3*w*w+2*w+1)
check(s.degree(L,w)==3,'cubic_budget_is_sharp')
zero(s.cancel(L/T)-s.LC(s.Poly(L,w))/s.LC(s.Poly(T,w)),'cubic_sharp_factorization')
check(s.degree(s.gcd(T,s.diff(D,w)),w)==0,'cubic_sharp_marks_unramified')
# Three leaves: 4/3 and (-1 +/- i sqrt(2))/3, not collinear.
a=s.Rational(4,3); b=(-1+s.I*s.sqrt(2))/3; cc=s.conjugate(b)
check(s.simplify(s.im((cc-a)/(b-a)))!=0,'cubic_sharp_leaves_not_collinear')

payload={'status':'PASS','assertions':sum(counts.values()),'categories':dict(counts),
         'sympy':s.__version__,'scope':'Exact identities and finite falsifiers; universal proof is in the note.',
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(payload,indent=2,sort_keys=True))

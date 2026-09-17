#!/usr/bin/env python3
"""Exact R17-G2 calibrations; not an unrestricted JC2 proof or external review.

Run without -O. Uses independent resultant and multiplication-matrix paths,
and direct differentiation versus the written binomial/conductor formulas.
Writes no repository state: JSON results go to stdout.
"""
from __future__ import annotations
import hashlib
import json
import platform
from collections import Counter
from pathlib import Path
import sympy as s

x,y,z,p,v,t,u = s.symbols('x y z p v t u')
counts: Counter[str] = Counter()
records: dict[str, object] = {}

def equal(a: s.Expr, b: s.Expr, category: str) -> None:
    if s.cancel(a-b) != 0:
        raise AssertionError((category, s.factor(a-b)))
    counts[category] += 1

def require(test: bool, category: str) -> None:
    if not test:
        raise AssertionError(category)
    counts[category] += 1

def jac(P: s.Expr, Q: s.Expr) -> s.Expr:
    return s.expand(s.diff(P,x)*s.diff(Q,y)-s.diff(P,y)*s.diff(Q,x))

def order(P: s.Expr, Q: s.Expr, label: str) -> tuple[s.Expr,s.Expr,s.Expr]:
    d=s.degree(P,y)
    f=P-p
    K=s.QQ.frac_field(x,p)
    def rem(a: s.Expr) -> s.Expr:
        return s.rem(a,f,y,domain=K)
    def vec(a: s.Expr) -> s.Matrix:
        a=s.Poly(rem(a),y,domain=K)
        return s.Matrix([a.nth(j) for j in range(d)])
    def mul(a: s.Expr) -> s.Matrix:
        return s.Matrix.hstack(*(vec(a*y**j) for j in range(d)))
    C=s.Matrix.hstack(*(vec(Q**j) for j in range(d)))
    I=s.factor(C.det())
    require(I!=0, 'primitive_index')
    R=s.factor(mul(Q).charpoly(v).as_expr())
    equal(R,s.resultant(f,v-Q,y),'resultant_vs_matrix')
    DP=s.cancel((P.subs(y,z)-P)/(z-y))
    DQ=s.cancel((Q.subs(y,z)-Q)/(z-y))
    H=s.factor(s.resultant(DP,DQ,z))
    subst={p:P,v:Q}
    rv=s.diff(R,v).subs(subst,simultaneous=True)
    equal(rv,s.diff(P,y)*H,'conductor_resultant')
    equal(s.diff(R,p).subs(subst,simultaneous=True),-s.diff(Q,y)*H,'gradient_identity')
    equal(s.diff(R,x).subs(subst,simultaneous=True),jac(P,Q)*H,'gradient_identity')
    equal(mul(H).det(),I**2,'norm_index')
    equal(s.discriminant(R,v),I**2*s.discriminant(f,y),'trace_discriminant')
    # Exact B-membership: H times every A basis vector has R0 coefficients
    # in the Q-power basis. This tests the full claimed ideal H*A, not H*B.
    for j in range(d):
        coeffs=C.inv()*vec(H*y**j)
        for c in coeffs:
            den=s.fraction(s.cancel(c))[1]
            require(not (den.free_symbols & {x,p}), 'conductor_membership')
    # Trace-dual Gram matrix from coefficient extraction is unimodular.
    gram=s.Matrix([[s.Poly(rem(y**(i+j)),y).nth(d-1)
                    for j in range(d)] for i in range(d)])
    equal(gram.det(),(-1)**(d*(d-1)//2),'dual_unimodularity')
    records[label]={'rank':int(d),'I':str(I),'H':str(H),'R':str(R),'J':str(jac(P,Q))}
    return I,H,R

# Whole-order checks: ramified projection is allowed, actual automorphisms
# have unit index, and explicit non-Keller orders really have conductor.
order(x+y**2,y,'quadratic_automorphism')
order(x+(y**2-1)**3,y,'rank_six_automorphism')
a=x+y**2
order(a**2+y,a,'composed_rank_four')
order(y**2-1,y*(y**2-1),'node_times_line')
I5,H5,R5=order(x+y**5+y,y**3,'polynomial_faber_control')
equal(H5,y**8+y**4+1,'faber_control')
equal(5*y**4+1-s.Rational(5,3)*y**2*(3*y**2),1,'faber_control')
equal(H5.subs(y,0),1,'faber_control')
# The beginning of S^3 is enough for its exact polynomial part Phi_3.
eps=s.symbols('eps')
expansion=s.series((1+eps**4+x*eps**5)**s.Rational(3,5),eps,0,6).removeO()/eps**3
equal(s.expand(expansion).coeff(eps,0),0,'faber_control')
equal(s.expand(expansion).coeff(eps,-3),1,'faber_control')
equal(s.expand(expansion).coeff(eps,1),s.Rational(3,5),'faber_control')
equal(s.diff(s.expand(expansion).coeff(eps,2),x),s.Rational(3,5),'faber_control')

# Full Keller control on a connected principal open, with proper conductor
# image in the open target. Compare native and order presentations.
h=y**4-x*y**2+1
hb=p**2-x*p+1
q=h/(2*y**3)
c=hb/(2*p**2)
R=v**2-p*c**2
equal(jac(y**2,q),1,'localized_keller')
equal(q-y*c.subs(p,y**2),0,'localized_keller')
equal(R.subs({p:y**2,v:q},simultaneous=True),0,'localized_keller')
equal(s.diff(R,x).subs({p:y**2,v:q},simultaneous=True),c.subs(p,y**2),'localized_keller')
equal(s.diff(R,v).subs({p:y**2,v:q},simultaneous=True),2*y*c.subs(p,y**2),'localized_keller')
equal(s.diff(R,p).subs({p:y**2,v:q},simultaneous=True),-s.diff(q,y)*c.subs(p,y**2),'localized_keller')
# The inverse expression for x is polynomial after p is inverted.
xs=(p**2+1-2*y**3*v)/p
equal(xs.subs({p:y**2,v:q},simultaneous=True),x,'localized_keller')
equal(s.rem(s.cancel(2*y**3*(q.subs(x,xs)-v)),y**2-p,y,domain=s.QQ.frac_field(p,v)),0,'localized_keller')
equal(s.limit(y**3*q,y,0),s.Rational(1,2),'excluded_affine_pole')
for yy in [s.Integer(1),s.Integer(2),s.Integer(3)]:
    xx=yy**2+yy**-2
    equal(q.subs({x:xx,y:yy}),0,'actual_collisions')
    equal(q.subs({x:xx,y:-yy}),0,'actual_collisions')
    equal((y**2).subs(y,yy),(y**2).subs(y,-yy),'actual_collisions')
    require(yy!=-yy,'actual_collisions')
# Monic finite projection of the conductor curve, and polynomial antiunit.
equal(y**2*(x-y**2),1-h,'conductor_curve')
equal(y*(x*y-y**3),1-h,'conductor_curve')
G=y**3/3-x*y-1/y
equal(s.diff(G,y),q*2*y,'chord_action')
act=G.subs(y,-y)-G
act_poly=4*x*y-s.Rational(8,3)*y**3
equal((act-act_poly).subs(x,y**2+y**-2),0,'chord_action')
param_x=y**2+y**-2
param_action=act_poly.subs(x,param_x)
equal(s.diff(param_action,y),2*y*s.diff(param_x,y),'chord_action')
records['localized_full_keller']={'P':'y^2','Q':str(q),'I':str(c),'R':str(R),'J':'1','source':'C[x,y,y^-1]','target':'C[p,p^-1,q]','degree':2,'terminal_counterexample':False}

# All-N formula proved in note 06. These N=1,...,6 checks do not replace
# the all-N binomial proof. Use compact univariate formulas independently
# of direct expanded native differentiation.
for N in range(1,7):
    SN=sum(s.binomial(k+2,2)*t**k for k in range(N))
    equal(s.rem((1-t)**3*SN-1,t**N,t),0,'all_N_binomial')
    qN=s.expand(h*y**3*(x-y**2)**3*SN.subs(t,h)/2+y*h**(N+1))
    IN=hb*(p*(x-p)**3*SN.subs(t,hb)/2+hb**N)
    equal(qN,y*IN.subs(p,y**2),'polynomial_jet_order')
    equal(s.diff(qN,y).subs(y,0),1,'global_unramified_control')
    # Bezout follows from Q_y-1 being divisible by y.
    T=s.cancel((s.diff(qN,y)-1)/y)
    require(not s.fraction(T)[1].free_symbols,'global_unramified_control')
    equal(s.diff(qN,y)-(T/2)*(2*y),1,'global_unramified_control')
    J=jac(y**2,qN)
    equal(J.subs(y,0),0,'not_keller')
    equal(s.rem(J-1,h**N,y,domain=s.QQ.frac_field(x)),0,'keller_to_conductor_order_N')
    # Prove divisibility in the actual polynomial ring, not only Q(x)[y].
    quotient,remainder=s.div(J-1,s.expand(h**N),y,domain=s.QQ[x])
    equal(remainder,0,'keller_to_conductor_order_N')
    require(s.Poly(quotient,x,y).domain in (s.QQ,s.ZZ),'polynomial_quotient')
    # Approximation of the rational full-Keller control and exact multiplicity.
    diff_num=s.cancel(2*y**3*(qN-q))
    equal(s.rem(diff_num,h**(N+1),y,domain=s.QQ.frac_field(x)),0,'rational_approximation')
    on_h=s.cancel((IN/hb).subs(x,p+1/p))
    equal(on_h,1/(2*p**2),'simple_conductor_component')
    equal(s.rem(s.diff(v**2-p*IN**2,v).subs(v,y*IN)-2*y*IN,y**2-p,y),0,'polynomial_jet_order')
    records[f'jet_N{N}']={'degree_Q':int(s.total_degree(qN)),'degree_J':int(s.total_degree(J)),'J_minus_one_mod_hN':'0','Q_y_at_y0':'1','J_at_y0':'0'}

# Formal symplectic inverse sheets: a local model, not a global plane map.
for n in range(1,6):
    f1,g1=u,v
    f2,g2=u+v**n,v+1
    def det(f: s.Expr,g: s.Expr) -> s.Expr:
        return s.diff(f,u)*s.diff(g,v)-s.diff(f,v)*s.diff(g,u)
    equal(det(f1,g1),1,'formal_inverse_sheets')
    equal(det(f2,g2),1,'formal_inverse_sheets')
    rel=(t-f1)*(t-f2)
    equal(s.diff(rel,t).subs(t,f1),-v**n,'formal_conductor')
    equal(s.diff(rel,t).subs(t,f2),v**n,'formal_conductor')
    equal((f2-f1).subs(v,0),0,'formal_conductor')
    equal((g2-g1).subs(v,0),1,'formal_conductor')

# Universal chord differential calculation represented without a Keller
# shortcut: its mixed coefficient is exactly -J for arbitrary polynomials.
P=x+y**5+y
Q=y**3
GG=s.integrate(Q*s.diff(P,y),y)
equal(s.diff(s.diff(GG,x)-Q*s.diff(P,x),y),-jac(P,Q),'chord_derivation')

# Conditional consumer calibrated on an actual automorphism. Four distinct
# identities, not just one-sided inversion or ring equality.
P0=(x+y**2)**2+y
Q0=x+y**2
AA=v-(u-v**2)**2
BB=u-v**2
equal(AA.subs({u:P0,v:Q0},simultaneous=True),x,'four_inverse_identities')
equal(BB.subs({u:P0,v:Q0},simultaneous=True),y,'four_inverse_identities')
equal(P0.subs({x:AA,y:BB},simultaneous=True),u,'four_inverse_identities')
equal(Q0.subs({x:AA,y:BB},simultaneous=True),v,'four_inverse_identities')

raw=Path(__file__).read_bytes()
print(json.dumps({'verdict':'PASS','terminal':'OPEN','evidence':'EXACT-COMPUTATION; written universal arguments AUTHOR-PROOF, independent review pending','python':platform.python_version(),'sympy':s.__version__,'assertions':sum(counts.values()),'categories':dict(sorted(counts.items())),'script_sha256':hashlib.sha256(raw).hexdigest(),'script_git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),'repository_gate':'NOT RUN: full checkout unavailable','independent_review':'NOT RUN','records':records},indent=2,sort_keys=True))

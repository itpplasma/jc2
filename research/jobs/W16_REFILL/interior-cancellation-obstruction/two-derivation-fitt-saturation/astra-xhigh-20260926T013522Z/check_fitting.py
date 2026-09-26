"""Exact behavioral oracle: direct presentation minors, never theorem ratios."""
import sympy as s
from itertools import combinations
u,c=s.symbols('u c')
checks=[]

def gb_equal(gens, expected):
    return s.groebner(gens,u,c).polys == s.groebner(expected,u,c).polys

def fit(z, relations, Z, P, Q):
    sub=dict(zip(z,Z))
    rows=s.Matrix(relations+[P,Q]).jacobian(z).subs(sub)
    return [s.expand(rows[list(ii),:].det())
            for ii in combinations(range(rows.rows),len(z))]

def jac(P,Q,z,Z):
    return s.factor(s.Matrix([P,Q]).subs(dict(zip(z,Z))).jacobian((u,c)).det())

def check(label,test):
    assert test,label
    checks.append(label)

# A_1: independent finite exact-J control from the existing continuation.
z=s.symbols('z0:3'); Z=[u**2,u*c,c**2]
F=[z[0]*z[2]-z[1]**2]
P=z[2]**2+4*z[1]
Q=z[2]**3+6*z[1]*z[2]+6*z[0]
check('finite A1 control exact J',jac(P,Q,z,Z)==-48*u**2)
check('finite A1 full relative Fitt0',gb_equal(fit(z,F,Z,P,Q),[u**2]))
check('A1 different nonfinite pair, same full J and Fitt0',
      jac(z[0],-24*z[1],z,Z)==-48*u**2 and
      gb_equal(fit(z,F,Z,z[0],-24*z[1]),[u**2]))
# The named finite control has only the origin in the fibre, algebraically.
check('finite A1 isolated fibre',s.groebner([
    P.subs(dict(zip(z,Z))),Q.subs(dict(zip(z,Z)))],u,c).is_zero_dimensional)

# 1/3(1,1): full relation matrix of the rational normal cubic cone.
z=s.symbols('z0:4'); Z=[u**3,u**2*c,u*c**2,c**3]
F=[z[0]*z[2]-z[1]**2,z[0]*z[3]-z[1]*z[2],
   z[1]*z[3]-z[2]**2]
P,Q=z[0],z[1]
full=fit(z,F,Z,P,Q)
check('scalar-three exact pure J',jac(P,Q,z,Z)==3*u**4)
check('scalar-three full unsaturated point ideal',
      gb_equal(full,[u**6,u**5*c,u**4*c**2]))
check('negative control: divisorial hull loses point factor',
      not gb_equal(full,[u**4]))
P,Q=z[0],z[3]
check('scalar-three finite two-axis control',
      jac(P,Q,z,Z)==9*u**2*c**2 and
      gb_equal(fit(z,F,Z,P,Q),[u**4*c**2,u**3*c**3,u**2*c**4]))
# Mutation preserves the generic u-order 4 but adds an omitted divisor c=0.
P,Q=z[0],z[1]*z[3]
mut=fit(z,F,Z,P,Q)
check('mutation: same boundary valuation does not fix ideal',
      jac(P,Q,z,Z)==12*u**4*c**3 and
      gb_equal(mut,[u**6*c**3,u**5*c**4,u**4*c**5]) and
      not gb_equal(mut,full))
# Independent localization/saturation oracle by elimination: bT=(u^3,u^2c,uc^2).
# It has radical (u); saturating by bT therefore equals saturating by u.
t=s.symbols('t')
G=s.groebner(full+[1-t*u],t,u,c,order='lex')
elim=[p.as_expr() for p in G.polys if not p.as_expr().has(t)]
check('complete source-open saturation discards quotient point',elim==[1])
print('PASS:',len(checks),'exact behavioral checks')
for label in checks: print(' -',label)
print('Scope: local algebra controls only; no actual Keller map or universal exclusion.')

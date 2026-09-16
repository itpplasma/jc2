#!/usr/bin/env python3
"""Exact algebra checks for R12-13, not a finite-degree emptiness proof.

Run: python3 check_resultant_hermite.py
Requires SymPy. The uniform argument is in 01-resultant-hermite-reduction.md.
Algebra controls not on the fixed leading/source fibre are labelled explicitly.
"""
import json
import sympy as S

z, y, w = S.symbols('z y w')
b, xi, u, up, t, v = S.symbols('b xi u up t v')
P = z**4-z**2
checks = []

def zero(name, expr):
    value = S.cancel(S.expand(expr))
    if value != 0:
        raise AssertionError(f'{name}: {value}')
    checks.append(name)

def nonzero(name, expr):
    if S.simplify(expr) == 0:
        raise AssertionError(f'{name}: unexpectedly zero')
    checks.append(name)

def rem(expr, modulus, var=z):
    return S.rem(S.Poly(S.expand(expr), var, extension=True),
                 S.Poly(modulus, var, extension=True)).as_expr()

def norm(H):
    return S.Poly(S.resultant(H, y-P, z), y).as_expr()

def companion_norm(H):
    p = S.Poly(H, z)
    if p.LC() != 1:
        raise ValueError('monic input required')
    m = p.degree()
    M = S.zeros(m)
    for j in range(m-1):
        M[j+1,j] = 1
    for i in range(m):
        M[i,m-1] = -p.nth(i)
    return S.expand((M**4-M**2).charpoly(y).as_expr())

# Original residual, independent of the proposed norm/differential notation.
A, Ay, q2 = b*y*u, b*(u+y*up), 4*b*y*y*t
E = 6*(A-q2/4-b*y/6)**2-4*y*A*Ay-b*b*y*y/6+b*y*q2-6*b*b*y**3
D = y*t*t+t-1
R = 3*y*v-2*y*up+u-1-6*y*t
zero('off_shell_original_residual', E-2*b*b*y*y*(u*R+3*y*(D-u*v)))

# Paired leading roots: symbolic, not a list of degrees.
th = S.symbols('theta')
n = 6*th**2-1
lam = 1/(4*(2*th+1))
a = lam/b
vv = 1/(16*b*lam)
c = 1/(4*b)
zero('all_degree_leading_cancellation', 3*vv-(2*n-1)*a-6*c)
zero('leading_norm_normalization', a*vv-c*c)

# Quartic norm oracle in independent scalar s(y).
sigma = S.symbols('sigma')
quartic_res = S.resultant(P-y, 2*xi*(z*sigma-1), z)
zero('universal_quartic_resultant', quartic_res+16*xi**4*(y*sigma**4+sigma**2-1))

sp, sp1, pp = S.symbols('sp sp1 pp')
zero('universal_branch_bezout', z*(2*xi*(sp+z*pp*sp1))-2*xi*(z*sp-1)-2*xi*z*z*pp*sp1-2*xi)

# Full finite polynomial controls: arbitrary xi=1, not actual source solutions.
for degree, h in [(3,y+1),(4,y*y+2*y+1),(5,y**3+y+1)]:
    sy = y*h/2
    J = S.expand(2*(z*sy.subs(y,P)-1))
    Dy = S.expand(y*sy**4+sy**2-1)
    zero(f'd{degree}_full_companion_norm', norm(J)-16*Dy)
    zero(f'd{degree}_opposite_sheet_bezout', J+J.subs(z,-z)+4)
    for endpoint in [0,1,-1]:
        zero(f'd{degree}_endpoint_{endpoint}', J.subs(z,endpoint)+2)

# Independent determinant oracle, including repeated roots and base nilpotents.
eps = S.symbols('eps')
for name, H in [('repeated',(z-2)**2*(z+3)),
                ('coefficient_nilpotent',(z-2)**2-eps),
                ('generic',z**3+2*z+1)]:
    zero(f'{name}_resultant_vs_companion', norm(H)-companion_norm(H))
zero('repeated_norm_multiplicity', norm((z-2)**2*(z+3))-(y-12)**2*(y-72))

# Exact unramified collision in a degree-five companion polynomial.
# This tests the algebra only: xi=1 is NOT a retained actual leading root.
A1,B1 = S.symbols('A1 B1')
s_trial = y**4/2+A1*y+B1*y*y
sol = S.solve([s_trial.subs(y,12)-S.Rational(1,2),
               S.diff(s_trial,y).subs(y,12)+S.Rational(1,112)], [A1,B1])
sy = S.expand(s_trial.subs(sol))
J = S.expand(2*(z*sy.subs(y,P)-1))
zero('collision_J', J.subs(z,2))
zero('collision_Jprime', S.diff(J,z).subs(z,2))
nonzero('collision_exactly_double', S.diff(J,z,2).subs(z,2))
zero('collision_origin_mark', sy.subs(y,0))
for e in [1,2]:
    H = (z-2)**e
    K, residue = S.div(J,H,z)
    zero(f'collision_e{e}_factor', residue)
    CH, CK = norm(H), norm(K)
    zero(f'collision_e{e}_product_norm', CH*CK-16*(y*sy**4+sy**2-1))
    # Any unit a is allowed for this algebraic transport control.
    aa = S.Rational(1,3)
    U, V = aa*CH, CK/(16*aa)
    Ry = 3*y*V-2*y*S.diff(U,y)+U-1-6*y*sy**2
    transported = 3*P*V.subs(y,P)-2*P*S.diff(U,y).subs(y,P)-6*z*z+5
    zero(f'collision_e{e}_transport', rem(Ry.subs(y,P)-transported,H))
    zero(f'collision_e{e}_primitive_inverse', rem(z*sy.subs(y,P)-1,H))
    if e == 1:
        zero('common_H_K_is_retained', K.subs(z,2))
H2 = (z-2)**2
jet = rem(S.diff(norm(H2),y).subs(y,P),H2)
zero('double_root_hermite_jet_value', jet-56*(z-2))
zero('double_root_closed_point_erases_jet', jet.subs(z,2))
nonzero('double_root_literal_jet_nonzero', jet)

# Ramification control: clearing P' is not reversible in the H-quotient.
a0 = S.sqrt(2)/2
H0 = z-a0
CH0 = norm(H0)
zero('ramified_norm', CH0-y-S.Rational(1,4))
zero('ramified_Pprime_erases_condition', rem(S.diff(P,z),H0))
zero('ramified_intrinsic_derivative_survives', S.diff(CH0,y)-1)
F = S.div(P+S.Rational(1,4),H0,z,extension=True)[0]
zero('ramified_first_half', S.limit(F/S.diff(P,z),z,a0)-S.Rational(1,2))
zero('ramified_second_half', S.limit(H0*S.diff(F,z)/S.diff(P,z),z,a0)-S.Rational(1,2))

# A marked companion actually containing a ramified root; again algebra control.
sr = y**4/2+(-4*S.sqrt(2)+S.Rational(1,128))*y
Jr = S.expand(2*(z*sr.subs(y,P)-1))
zero('ramified_companion_root', S.simplify(Jr.subs(z,a0)))
zero('ramified_companion_simple_derivative', S.simplify(S.diff(Jr,z).subs(z,a0)-2/a0))

# Full differential row at y=-1/4, U=0, s^2=2.
slope = S.symbols('slope')
V0 = (2*slope+8)/3
zero('ramified_slope_quadratic', 3*(slope*V0-4)/2-(slope*slope+4*slope-6))
zero('ramified_cofactor_value', -S.Rational(3,4)*V0+S.Rational(1,2)*slope+2)

# Nilpotent coefficient control: y=P(z) still generates the double-root algebra.
# t0=z-2, t0^2=eps and eps^2=0; no radical or pointwise evaluation.
t0 = S.symbols('t0')
G = S.groebner([t0*t0-eps,eps*eps],t0,eps,order='lex',domain=S.QQ)
def local_reduce(expr):
    return G.reduce(S.Poly(S.expand(expr),t0,eps).as_expr())[1]
P_local = S.expand(P.subs(z,2+t0))
zero('nilpotent_quartic_expansion', local_reduce(P_local-12-23*eps-(28+8*eps)*t0))
inverse_28 = S.Rational(1,28)-eps/S.Integer(98)
zero('nilpotent_unit_inverse', local_reduce((28+8*eps)*inverse_28-1))
zero('nilpotent_generator_recovery', local_reduce(inverse_28*(P_local-12-23*eps)-t0))

print(json.dumps({'status':'PASS','checks':len(checks),'names':checks,
                  'scope':'Exact identities and hostile controls; NOT universal source emptiness.'},indent=2))

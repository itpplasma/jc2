#!/usr/bin/env python3
"""Exact hostile controls for R13; not a universal H9/H10 certificate.

Dependencies: Python 3 and SymPy. No floating point, sampling, or network.
The accompanying note supplies universal proofs; these are regression checks.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp

z, eps, a, kap, xi = sp.symbols('z eps a kappa xi')
checks: list[dict[str, object]] = []

def check(name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append({'name': name, 'status': 'PASS'})

def trunc_eps(expr: sp.Expr, order: int) -> sp.Expr:
    """Reduction modulo eps**order, retaining exact Laurent z coefficients."""
    p = sp.Poly(sp.expand(expr), eps)
    return sp.expand(sum(c * eps**mon[0] for mon, c in p.terms() if mon[0] < order))

def power_truncated(expr: sp.Expr, exponent: int, order: int) -> sp.Expr:
    out = sp.Integer(1)
    for _ in range(exponent):
        out = trunc_eps(out * expr, order)
    return out

# Prediction NC1: arbitrary nilpotence orders occur with BOTH power caps.
for N in range(2, 8):
    m, n, E, pole = N, N + 1, N - 1, 1
    R = z**E + eps*z**(-pole)
    H = sum(sp.binomial(m, j)*eps**j*z**(m*E-j*(E+pole)) for j in range(N))
    K = sum(sp.binomial(n, j)*eps**j*z**(n*E-j*(E+pole)) for j in range(N))
    check(f'NC1 N={N}: polynomial H cap', sp.Poly(H, z).degree() == m*E)
    check(f'NC1 N={N}: polynomial K cap', sp.Poly(K, z).degree() == n*E)
    check(f'NC1 N={N}: independent power H', sp.expand(power_truncated(R,m,N)-H) == 0)
    check(f'NC1 N={N}: independent power K', sp.expand(power_truncated(R,n,N)-K) == 0)
    check(f'NC1 N={N}: Wronskian', trunc_eps(n*sp.diff(H,z)*K-m*H*sp.diff(K,z),N) == 0)
    check(f'NC1 N={N}: common power relation', trunc_eps(power_truncated(H,n,N)-power_truncated(K,m,N),N) == 0)
    # Independent binomial/Vandermonde oracle, not a second derivative routine.
    expected = sum(sp.binomial(m*n,j)*eps**j*z**(m*n*E-j*(E+pole)) for j in range(N))
    check(f'NC1 N={N}: Vandermonde oracle', sp.expand(power_truncated(H,n,N)-expected) == 0)
    check(f'NC1 N={N}: first-order primitive has pole', sp.expand(H).coeff(eps,1)/(m*z**((m-1)*E)) == z**(-pole))
    check(f'NC1 N={N}: exact nilpotence order', trunc_eps(eps**(N-1),N) != 0 and trunc_eps(eps**N,N) == 0)

# Prediction NC2: the terminal affine scalar SMOOTHS the doubled point.
h = z**2+a
k = z**3+sp.Rational(3,2)*a*z
C = sp.expand(3*sp.diff(h,z)*k-2*h*sp.diff(k,z))
check('NC2: exact contact source', C == -3*a**2)
Hbar, Kbar = 1+a*xi**2, 1+sp.Rational(3,2)*a*xi**2
Hfrac = sp.series(Hbar**sp.Rational(3,2),xi,0,5).removeO().expand()
Kfrac = sp.series(Kbar**sp.Rational(2,3),xi,0,5).removeO().expand()
check('NC2: terminal source scalar', Hfrac.coeff(xi,4) == 3*a**2/8)
check('NC2: reverse source scalar', Kfrac.coeff(xi,4) == -a**2/4)
check('NC2: corrected pre-source jet H^(n/m)=K', sp.Poly(Hfrac-Kbar,xi).coeff_monomial(xi**2) == 0)
check('NC2: corrected pre-source jet K^(m/n)=H', sp.Poly(Kfrac-Hbar,xi).coeff_monomial(xi**2) == 0)
check('NC2: printed equality of fractional jets is false', Hfrac.coeff(xi,2) != Kfrac.coeff(xi,2))
G = sp.groebner([kap-3*a**2],kap,a,domain=sp.QQ)
for j in range(1,7):
    check(f'NC2: kappa^{j} not in relaxed contact ideal', G.reduce(kap**j)[1] == 3**j*a**(2*j))
check('NC2: nonzero kappa-unit point', (kap-3*a**2).subs({kap:3,a:1}) == 0)


# NC3 predictions: SAME source, finite caps and zero flux; positive different.
x, y, u, t, p0, q0, zz = sp.symbols('x y u t p q zz')
U = x*y**5-y**(-3)
Pr = sp.expand(U**2+a*y**(-2))
Qr = sp.expand(U**3+sp.Rational(3,2)*a*U*y**(-2))
check('NC3: native Laurent Jacobian', sp.expand(sp.diff(Pr,x)*sp.diff(Qr,y)-sp.diff(Pr,y)*sp.diff(Qr,x)) == 3*a**2)
F = sp.expand(Pr.subs({x:t**8+z*t**6,y:t**(-1)}, simultaneous=True))
G = sp.expand(Qr.subs({x:t**8+z*t**6,y:t**(-1)}, simultaneous=True))
check('NC3: exact first pullback', sp.expand(F-t**2*(z**2+a)) == 0)
check('NC3: exact second pullback', sp.expand(G-t**3*(z**3+sp.Rational(3,2)*a*z)) == 0)
check('NC3: complete zero flux', sp.expand(F*sp.diff(G,t)).coeff(t,-1) == 0)
check('NC3: native polynomial descent fails by UNIT', Pr.coeff(y,-6) == 1)
M = sp.Matrix([[2*u,sp.Rational(3,2)*a*t**2],[2*a*t,0]])
check('NC3: exact Fitting generator', sp.expand(M.det()+3*a**2*t**3) == 0)
check('NC3: adjugate annihilator', M*M.adjugate() == M.det()*sp.eye(2))
# Test isomorphism without a coefficient fraction field: a,p inverted by named variables.
ai, pi = sp.symbols('a_inverse p_inverse')
quot = sp.groebner([a*ai-1,p0*pi-1,u**2+a*t**2-p0,t**3],u,t,a,p0,ai,pi,domain=sp.QQ)
v = u*pi*(1+a*t**2*pi)
red = lambda e: quot.reduce(sp.expand(e))[1]
check('NC3: displayed inverse of u modulo t^3', red(u*v-1) == 0)
check('NC3: conic differential map', red(2*u*(-a*t*v)+2*a*t) == 0)
check('NC3: q differential map', red(sp.Rational(3,2)*a*t**2*(-a*t*v)) == 0)
check('NC3: nonzero target despite source unit', red(1) == 1)
# Monic presentation oracle: explicitly check both directions, before any field fibre.
conic = u**2+a*t**2-p0
qrel = q0-(3*p0*u-u**3)/2
check('NC3: monic cubic identity', sp.expand(2*qrel-(u**3-3*p0*u+2*q0)) == 0)
check('NC3: monic quadratic identity', sp.expand(a*(t**2+(u**2-p0)/a)-conic) == 0)
# Nilpotent coefficient specializations preserve the whole relation, not its radical.
for N in range(2,6):
    aa, pp = 1+eps, 2+eps
    pp_inv = sum((-eps)**j/sp.Integer(2)**(j+1) for j in range(N))
    vN = trunc_eps(u*pp_inv*(1+aa*t**2*pp_inv),N)
    ideal = sp.groebner([eps**N,u**2+aa*t**2-pp,t**3],u,t,eps,domain=sp.QQ)
    rr = lambda e: ideal.reduce(sp.expand(e))[1]
    check(f'NC3 nilpotent N={N}: u inverse', rr(u*vN-1) == 0)
    check(f'NC3 nilpotent N={N}: conic relation map', rr(2*u*(-aa*t*vN)+2*aa*t) == 0)
    check(f'NC3 nilpotent N={N}: q relation map', rr(sp.Rational(3,2)*aa*t**2*(-aa*t*vN)) == 0)
    check(f'NC3 nilpotent N={N}: nilpotents retained', rr(eps**(N-1)) != 0)
# Independent local ramification oracle, not the Fitting determinant computation.
s0 = sp.symbols('s0', nonzero=True)
u_series = sp.series(s0*(1-a*t**2/s0**2)**sp.Rational(1,2),t,0,8).removeO()
q_series = sp.series((3*s0**2*u_series-u_series**3)/2,t,0,8).removeO().expand()
check('NC3: independent local e=4', q_series.coeff(t,2) == 0 and q_series.coeff(t,4) == -3*a**2/(8*s0))
# Universal symbolic ramification identity; not a table of contact existence.
mm,nn,DD,EE,gg = sp.symbols('m n D E gcd_D_E')
cc=(mm+nn)*EE-1
slope=mm*(DD*cc-gg)
genus_twice_minus_two=mm**2*DD*EE-mm*EE-mm*DD-mm*gg
check('NC3 universal: all-place Riemann-Hurwitz identity', sp.expand(genus_twice_minus_two+DD*mm*nn*EE+mm*EE-slope) == 0)
check('NC3 universal: finite ramification sum', sp.expand(mm*gg*(cc*DD/gg-1)-slope) == 0)

# Required hostile calibrations: these do NOT assert full actual-stratum coverage.
lam, w, Acenter = sp.symbols('lambda w Acenter')
vv = sp.series((1-lam*xi**2)**sp.Rational(1,3),xi,0,9).removeO().expand()
rho4 = -sp.Rational(3,2)*(2-4)*vv.coeff(xi,4)
check('R10 calibration: retained doubled-point generator', rho4 == -lam**2/3)
for j in range(3,9):
    rhoj = -sp.Rational(3,2)*(2-j)*vv.coeff(xi,j)
    check(f'R10 calibration row {j}: no radical replacement', sp.rem(rhoj,lam**2,lam) == 0)
Flam = t**2*(z**2+1)+lam*(sp.Rational(2,3)*z**2-sp.Rational(1,3))
Glam = t**3*(z**3+sp.Rational(3,2)*z)+lam*z**3*t
Jlam=sp.expand(sp.diff(Flam,z)*sp.diff(Glam,t)-sp.diff(Flam,t)*sp.diff(Glam,z))
check('R10 nilpotent capped pair: exact source mod lambda^2', sp.rem(Jlam+3*t**4,lam**2,lam) == 0)
check('R10 nilpotent capped pair: polynomial mark survives', sp.expand(Flam.subs(z,-t**2)).coeff(t,6) == 1)
Hc,Kc=(w+Acenter)**3,(w+Acenter)**4
check('equality escape: nonlinear common-power bracket', sp.expand(4*sp.diff(Hc,w)*Kc-3*Hc*sp.diff(Kc,w)) == 0)
check('equality escape: both endpoint coefficients cancel', Hc.subs(w,-Acenter) == Kc.subs(w,-Acenter) == 0)
B=z**2+1
check('capped resonance: response really zero', sp.diff(z,z)-sp.Rational(1,2)*sp.div(sp.diff(B,z)*z,B,z)[0] == 0)
check('capped resonance: unrestricted unit-source lift violates cap', sp.degree(sp.diff(B,z)*z,z) >= sp.degree(B,z))
check('rank-drop control: nonreduced Fitting determinant', sp.diag(lam,lam).det() == lam**2)
# Fitting aggregate certificate with no individually inverted minor.
v1,v2,pp = sp.symbols('v1 v2 pp')
w1=-pp*v1-(1-pp)*v2
w2=kap-eps*v2
Aval=pp*eps*(v2-v1)
check('aggregate Fitting consumer: literal identity', sp.expand(kap**2-(kap+Aval)*(w2-eps*w1)-pp**2*eps**2*(v2-v1)**2) == 0)
# Genuine polynomial automorphism control, four inverse identities independently.
PA=x+y**2
QA=y+PA**2
svar,tvar=sp.symbols('U V')
Xinv=svar-(tvar-svar**2)**2
Yinv=tvar-svar**2
check('automorphism control: Jacobian', sp.expand(sp.diff(PA,x)*sp.diff(QA,y)-sp.diff(PA,y)*sp.diff(QA,x)) == 1)
for label,expr in [
 ('X(P,Q)=x',Xinv.subs({svar:PA,tvar:QA},simultaneous=True)-x),
 ('Y(P,Q)=y',Yinv.subs({svar:PA,tvar:QA},simultaneous=True)-y),
 ('P(X,Y)=U',PA.subs({x:Xinv,y:Yinv},simultaneous=True)-svar),
 ('Q(X,Y)=V',QA.subs({x:Xinv,y:Yinv},simultaneous=True)-tvar)]:
    check('automorphism control: '+label, sp.expand(expr) == 0)

out={'scope':'exact negative controls; no complete marked saturation certificate',
     'sympy_version':sp.__version__, 'passed':len(checks), 'failed':0, 'checks':checks}
Path(__file__).with_name('check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(f"{len(checks)} PASS; 0 FAIL. Universal H9/H10 NOT asserted.")

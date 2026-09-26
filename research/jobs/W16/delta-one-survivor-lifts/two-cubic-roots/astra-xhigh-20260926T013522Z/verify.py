#!/usr/bin/env python3
"""Exact identity/oracle checks; no finite test asserts full-array existence."""
import sympy as sp
import subprocess
from pathlib import Path

s, t, u, chart_c = sp.symbols('s t u c')
n = sp.symbols('n', integer=True, positive=True)
alpha, beta, gamma, R, a1, Y = sp.symbols(
    'alpha beta gamma R a1 Y', nonzero=True)
p, q, w, D = 4*n, 10*n, 6*n+2, 14*n-2

def zero(expr):
    assert sp.cancel(expr) == 0, sp.factor(expr)

# Independent leading-product oracle for P W_t - 5 P_t W and division by Q.
# Powers of R are represented by the nonzero symbol rpow=R^(2n), avoiding
# any branch simplification of symbolic powers.
rpow = sp.symbols('rpow', nonzero=True)
bpow = sp.symbols('bpow', nonzero=True)
A0 = alpha*rpow
B0 = beta*bpow
G0 = gamma*bpow*R/rpow
B1 = sp.Rational(5, 2)*B0*a1/A0
G1 = G0*(Y/R+(w/p)*a1/A0)
raw_top = (w-5*p)*A0*G0
raw_next = (w-1-5*p)*A0*G1+(w-5*(p-1))*a1*G0
Uraw = sp.cancel(raw_top/B0)
Vraw = sp.cancel((raw_next-Uraw*B1)/B0)
zero(Uraw + D*alpha*gamma*R/beta)
zero(Vraw + alpha*gamma*(D+1)*Y/beta
     + D*gamma*R*a1/(p*beta*rpow))
zero(sp.Rational(3, 2)*D+5-(D+1)*w/p+D/p)
print('PASS: raw leading products give the simultaneous divisibility identity')

# Independent polynomial oracle for the complete Euler identities.
P = s**2*t**3+s*t+t**2+1
Q = s*t**4+s**3+t+2
J = sp.diff(P,s)*sp.diff(Q,t)-sp.diff(P,t)*sp.diff(Q,s)
M = 2*P*sp.diff(Q,t)-5*Q*sp.diff(P,t)
N = 5*Q*sp.diff(P,s)-2*P*sp.diff(Q,s)
zero(sp.diff(M,s)+sp.diff(N,t)-7*J)
zero(M*sp.diff(P,s)+N*sp.diff(P,t)-2*J*P)
zero(M*sp.diff(Q,s)+N*sp.diff(Q,t)-5*J*Q)
W = Q**2-P**5
zero(Q*M-P*sp.diff(W,t)+5*sp.diff(P,t)*W)
zero(M.subs(t,0)-(2*P.subs(t,0)*sp.diff(Q,t).subs(t,0)
                      -5*sp.diff(P,t).subs(t,0)*Q.subs(t,0)))
print('PASS: full polynomial Wronskian, Euler, divergence, and bottom endpoint')

# Chart pole oracle: generic sextic/quartic, not a numerical profile sample.
uc = sp.symbols('u0:7')
vc = sp.symbols('v0:4')
kappa = sp.symbols('kappa')
Up = sum(uc[i]*s**i for i in range(7))
Vp = sum(vc[i]*s**i for i in range(4))+uc[6]*s**4
Cp = -uc[6]*s+uc[5]/2-vc[3]
Mp = Up*t+Vp
Np = -sp.diff(Up,s)*t**2/2+(7*kappa-sp.diff(Vp,s))*t+Cp
transport_c = sp.expand(((3*s**2*t+1)*Mp+s**3*Np)
                        .subs(t,(chart_c-s)/s**3))
transport_u = sp.expand((-Mp/s**2).subs(t,(chart_c-s)/s**3))

def largest_s_power(expr):
    terms = sp.Add.make_args(sp.expand(expr))
    return max(term.as_powers_dict().get(s,sp.Integer(0)) for term in terms)

assert largest_s_power(transport_c) <= 1
assert largest_s_power(transport_u) <= 1
assert largest_s_power(transport_c+s**3) == 3  # C -> C+1
assert largest_s_power(transport_c+s**4) == 4  # C -> C+s
constant_c = sp.expand(transport_c).coeff(chart_c,0)
zero(constant_c-(2*Up/s**2-sp.diff(Up,s)/(2*s)-2*Vp
                 +s*sp.diff(Vp,s)-7*kappa*s+s**3*Cp))
print('PASS: generic chart pole bound; both mutated endpoint choices fail')

# Full power/membership zero-J hostile control (n=1, outside theorem scope).
# X is constructed directly from the original chart's membership equations.
Rpoly = sp.expand((s-2)**3*(s-5)**3)
r5 = Rpoly.coeff(s,5)
f = 2*s**4+3*s**3+2*s+1
g = s**2+(3-r5)*s+7
X = Rpoly*t**2+f*t+g
Xchart = sp.expand(X.subs({s:1/u,t:u**3*chart_c-u**2}, simultaneous=True))
assert sp.denom(sp.cancel(Xchart)) == 1
x = sp.symbols('x')
Fx = x**2+1
Gx = x**5+sp.Rational(5,2)*x**3+sp.Rational(15,8)*x
Wx = sp.expand(Gx**2-Fx**5)
assert sp.degree(Wx,x) == 4
assert Wx.coeff(x,4) == -sp.Rational(5,8)
mult = sp.expand(2*Fx*sp.diff(Gx,x)-5*Gx*sp.diff(Fx,x))
assert mult == sp.Rational(15,4)
Mcontrol = mult*sp.diff(X,t)
Ncontrol = -mult*sp.diff(X,s)
Ucontrol = sp.expand(Mcontrol).coeff(t,1)
Vcontrol = sp.expand(Mcontrol).coeff(t,0)
Ccontrol = sp.expand(Ncontrol).coeff(t,0)
zero(Ccontrol+Ucontrol.coeff(s,6)*s-Ucontrol.coeff(s,5)/2
     +Vcontrol.coeff(s,3))
# X is the same argument of both outputs, so their full Jacobian is zero.
zero(sp.diff(X,s)*sp.diff(X,t)-sp.diff(X,t)*sp.diff(X,s))
print('PASS: exact n=1 zero-J control has full power and membership compatibility')

# Full-parameter equilibrium oracle, independently expanded from the field.
x, y = sp.symbols('x y')
rho, b, c2, d, e = sp.symbols('rho b c2 d e')
v = x*x-1
Vh = rho*x**4+b*x**3+c2*x*x+d*x+e
Mh = rho*v**3*y+Vh
Nh = -3*rho*x*v**2*y*y+(7-sp.diff(Vh,x))*y-rho*x-b
# Lawful affine source conjugacy, including the endpoint coefficient.
mid,ell,kap = sp.symbols('mid ell kap', nonzero=True)
Uold = sp.expand(rho*kap/ell**3*((s-mid)**2-ell**2)**3)
Vold = sp.expand(kap*ell*Vh.subs(x,(s-mid)/ell))
Cold = -Uold.coeff(s,6)*s+Uold.coeff(s,5)/2-Vold.coeff(s,3)
Mold = Uold*t+Vold
Nold = -sp.diff(Uold,s)*t*t/2+(7*kap-sp.diff(Vold,s))*t+Cold
source_map = {s:mid+ell*x,t:y/ell**2}
zero(Mold.subs(source_map, simultaneous=True)/(kap*ell)-Mh)
zero(ell**2*Nold.subs(source_map, simultaneous=True)/kap-Nh)
f = sp.Poly(sp.expand(rho*(-rho*x-b)*v**4+v*Vh*sp.diff(Vh,x)
                      -7*v*Vh-3*x*Vh**2),x)
assert f.degree() == 6
zero(f.as_expr().subs(x,1)+3*Vh.subs(x,1)**2)
zero(f.as_expr().subs(x,-1)-3*Vh.subs(x,-1)**2)
section = -Vh/(rho*v**3)
zero(Nh.subs(y,section)-f.as_expr()/(rho*v**4))
det = sp.diff(Mh,x)*sp.diff(Nh,y)-sp.diff(Mh,y)*sp.diff(Nh,x)
zero(det.subs(y,section)+sp.diff(f.as_expr(),x)/v
     -4*sp.diff(v,x)*f.as_expr()/v**2)

# These are the coefficient polynomials used by the separate Singular oracle.
specified = [
    -b*rho-d*e+7*e,
    -2*c2*e-d*d+7*d-3*e*e-rho*rho,
    -3*b*e+4*b*rho-3*c2*d+7*c2-5*d*e-7*e,
    -4*b*d+7*b-2*c2*c2-4*c2*e-2*d*d-7*d-4*e*rho+4*rho*rho,
    -5*b*c2-3*b*e-6*b*rho-3*c2*d-7*c2-5*d*rho+7*rho,
    -3*b*b-2*b*d-7*b-c2*c2-6*c2*rho-2*e*rho-6*rho*rho,
    -b*c2-3*b*rho-d*rho-7*rho,
]
for j in range(7):
    zero(f.nth(j)-specified[j])

f0,f1,f2 = sp.symbols('f0 f1 f2', nonzero=True)
quad = f2*x*x+f1*x+f0
rem = sp.rem(sp.diff(quad,x)+10*v,quad,x)
zero(rem.coeff(x,1)-(2*f2*f2-10*f1)/f2)
zero(rem.coeff(x,0)-(f2*(f1-10)-10*f0)/f2)
zero((f1+10*((-f0/f1)**2-1))*f1*f1
     -(f1**3-10*f1*f1+10*f0*f0))
print('PASS: affine conjugacy, equilibrium determinant, and all coefficient/degree adapters')

certificate_path = Path(__file__).with_name('equilibrium-certificate.sing')
completed = subprocess.run(['Singular','-q',str(certificate_path)],
                           capture_output=True,text=True,timeout=120,check=True)
assert 'FAIL' not in completed.stdout and 'error' not in completed.stdout.lower()
assert completed.stdout.count('PASS: original generators') == 4, completed.stdout
print('PASS: four exact ideal certificates multiply to 1')

# Hostile R6 boundary stratum versus the new bound; these are not universality tests.
for nn in (2,3,7):
    assert 6*nn-3 > 3*nn
    assert 2*(6*nn-3)+4 == 12*nn-2
print('PASS: representative arithmetic only; uniform inequalities are proved in result.md')
print('NO CLAIM: no chart admission, q>1 transfer, or source-wide JC2 verdict')

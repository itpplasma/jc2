#!/usr/bin/env python3
"""Exact scoped replay for R29 note 09. Not a JC2 proof."""
from pathlib import Path
import runpy
import sympy as s

# Reuse note 08 only for the exact reconstruction of the ORIGINAL Hensel
# numerators N4,N5,N6.  Nothing below specializes its A2-dependent generic
# pseudo-remainders.
ns = runpy.run_path(str(Path(__file__).with_name(
    "check_triple_root_generic_contact_compression.py")))

r,c,Y = ns["r"], ns["c"], ns["Y"]
A2,A1,S0 = ns["A2"], ns["A1"], ns["S0"]
N = ns["N"]

RRY = s.QQ.poly_ring(Y)
A2r = s.Poly(A2, r, domain=RRY)
alpha,beta,gamma = A2r.nth(2), A2r.nth(1), A2r.nth(0)

# Directly clear A1 after c=-S^2/A1 in the ORIGINAL Hensel numerators.
A1p = s.Poly(A1, r, Y, domain=s.QQ)
S2p = s.Poly(S0, r, Y, domain=s.QQ)**2

def direct_curve_numerator(Nj):
    Pc = s.Poly(Nj, c, domain=s.QQ[r,Y])
    m = Pc.degree()
    out = s.Poly(0, r, Y, domain=s.QQ)
    for i in range(m+1):
        ni = s.Poly(Pc.nth(i), r, Y, domain=s.QQ)
        out += ni*((-S2p)**i)*(A1p**(m-i))
    return s.Poly(out.as_expr(), r, domain=RRY)

M5 = direct_curve_numerator(N[5])
M6 = direct_curve_numerator(N[6])
R5 = M5.prem(A2r)
R6 = M6.prem(A2r)
assert R5.degree() == R6.degree() == 1
p5,q5 = R5.nth(1),R5.nth(0)
p6,q6 = R6.nth(1),R6.nth(0)

# If A2 and R5 have a common root, this quadratic norm vanishes.  If R5 and
# R6 vanish at the same root, their 2x2 determinant also vanishes.
Phi5 = RRY.convert(alpha*q5*q5 - beta*p5*q5 + gamma*p5*p5)
Delta56 = RRY.convert(p5*q6-p6*q5)
Pphi = s.Poly(Phi5.as_expr(), Y, domain=s.QQ).primitive()[1]
Pdel = s.Poly(Delta56.as_expr(), Y, domain=s.QQ).primitive()[1]
G = s.gcd(Pphi,Pdel).monic()

Q4 = s.Poly(Y**4-6*Y**3+5*Y**2+4, Y, domain=s.QQ)
P16 = s.Poly(
    Y**16-14*Y**15+42*Y**14+210*Y**13-1613*Y**12+5092*Y**11
    -4156*Y**10-45516*Y**9+294487*Y**8-158390*Y**7
    +934026*Y**6-237350*Y**5+980389*Y**4-205408*Y**3
    +348040*Y**2-79520*Y+4688,
    Y, domain=s.QQ)
expected = s.Poly(Y**34*(Y-1)**56*(Y**2+1)*Q4.as_expr()**20*P16.as_expr()**2,
                  Y, domain=s.QQ).monic()
assert G == expected

# The factor Y^2+1 is legal (it is not a factor of alpha), so it needs its
# own exact stratum check rather than being silently discarded.  Reduce the
# original linear remainders and A2 in Q[Y]/(Y^2+1).  The two remainders have
# zero constant term and nonzero r-coefficient in that quotient, hence any
# common zero forces r=0, outside the legal branch.
Q2 = s.Poly(Y**2+1, Y, domain=s.QQ)
def rem_q2(expr):
    expr = expr.as_expr() if isinstance(expr, s.Poly) else expr
    return s.factor(s.Poly(s.expand(expr), Y, domain=s.QQ[r]).rem(
        s.Poly(Y**2+1, Y, domain=s.QQ[r])).as_expr())

A2_q2 = rem_q2(A2)
assert s.expand(A2_q2-12*r**2) == 0
for R in (R5, R6):
    R_q2 = rem_q2(R)
    Rp = s.Poly(R_q2, r, domain=s.QQ[Y])
    assert Rp.degree() == 1
    assert Rp.coeff_monomial(1) == 0
    lead = s.Poly(Rp.coeff_monomial(r), Y, domain=s.QQ)
    assert not lead.rem(Q2).is_zero

assert s.factor_list(P16.as_expr())[1] == [(P16.as_expr(),1)]
assert s.gcd(P16, s.Poly(alpha.as_expr(),Y,domain=s.QQ)).degree() == 0

# Helpers for exact evaluation in Q[Y]/(modulus).
def modp(expr,mod):
    return s.Poly(expr,Y,domain=s.QQ).rem(mod)

def eval_r(expr,rval,mod):
    P=s.Poly(expr,r,Y,domain=s.QQ)
    out=s.Poly(0,Y,domain=s.QQ)
    powers={0:s.Poly(1,Y,domain=s.QQ)}
    for i in range(1,P.degree(r)+1):
        powers[i]=(powers[i-1]*rval).rem(mod)
    for (ir,iy),co in P.terms():
        out=(out+(powers[ir]*s.Poly(co*Y**iy,Y,domain=s.QQ)).rem(mod)).rem(mod)
    return out

def eval_cr(expr,cval,rval,mod):
    P=s.Poly(expr,c,r,Y,domain=s.QQ)
    out=s.Poly(0,Y,domain=s.QQ)
    cp={0:s.Poly(1,Y,domain=s.QQ)}
    rp={0:s.Poly(1,Y,domain=s.QQ)}
    for i in range(1,P.degree(c)+1):
        cp[i]=(cp[i-1]*cval).rem(mod)
    for i in range(1,P.degree(r)+1):
        rp[i]=(rp[i-1]*rval).rem(mod)
    for (ic,ir,iy),co in P.terms():
        term=(cp[ic]*rp[ir]).rem(mod)
        term=(term*s.Poly(co*Y**iy,Y,domain=s.QQ)).rem(mod)
        out=(out+term).rem(mod)
    return out

# Away from alpha=0 and Y=0, (5) leaves only P16.  The linear R5 equation
# fixes r there; exact substitution gives S=0 while A1 stays invertible, hence
# the curve relation c=-S^2/A1 forces the illegal value c=0.
p5m = modp(p5.as_expr(),P16)
q5m = modp(q5.as_expr(),P16)
assert s.gcd(p5m,P16).degree() == 0
r16 = (-q5m*s.invert(p5m,P16)).rem(P16)
assert eval_r(A2,r16,P16).is_zero
assert eval_r(S0,r16,P16).is_zero
A1_16 = eval_r(A1,r16,P16)
assert s.gcd(A1_16,P16).degree() == 0

# Leading-coefficient special values alpha=0.
assert s.factor(alpha.as_expr() - (Y-1)**2*Q4.as_expr()) == 0
assert s.expand(A2.subs(Y,1)-32) == 0
assert s.factor_list(Q4.as_expr())[1] == [(Q4.as_expr(),1)]

# On Q4=0, A2 is linear in r.  Solve it in the quartic field and substitute
# directly into the original N5.
betam = modp(beta.as_expr(),Q4)
gammam = modp(gamma.as_expr(),Q4)
assert s.gcd(betam,Q4).degree() == 0
rq = (-gammam*s.invert(betam,Q4)).rem(Q4)
assert rq == s.Poly(Y**3/s.Integer(4)-5*Y**2/s.Integer(4)-1,
                    Y,domain=s.QQ)
A1q = eval_r(A1,rq,Q4)
Sq = eval_r(S0,rq,Q4)
assert s.gcd(A1q,Q4).degree() == 0
cq = (-(Sq*Sq).rem(Q4)*s.invert(A1q,Q4)).rem(Q4)
N5q = eval_cr(N[5],cq,rq,Q4)
assert not N5q.is_zero
assert s.gcd(N5q,Q4).degree() == 0

print("PASS triple-root A2=0 curve exclusion")
print("No legal A2=P4=k5=k6=0 point; hence nu<=6 and I(F,G)<=12 on A2=0")

#!/usr/bin/env python3
"""Exact behavioral checks; universal arguments are in result.md."""
import json
from pathlib import Path
import sympy as sp

x, y, t = sp.symbols('x y t')
z = x*x+1
checks = []

def same(label, lhs, rhs=0):
    assert sp.cancel(lhs-rhs) == 0, label
    checks.append(label)

def frame(P, Q):
    jac = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    def dp(f):
        return sp.cancel((sp.diff(Q,y)*sp.diff(f,x)-sp.diff(Q,x)*sp.diff(f,y))/jac)
    def dq(f):
        return sp.cancel((-sp.diff(P,y)*sp.diff(f,x)+sp.diff(P,x)*sp.diff(f,y))/jac)
    return sp.cancel(jac), dp, dq

def multiplicity(poly, factor, variable):
    p, f = sp.Poly(poly,variable), sp.Poly(factor,variable)
    n = 0
    while not p.is_zero:
        q, rem = p.div(f)
        if not rem.is_zero:
            return n
        n += 1
        p = q
    raise AssertionError('Zero function has no finite valuation')

def finite_order(f, factor, variable=x):
    num, den = sp.fraction(sp.cancel(f))
    return multiplicity(num,factor,variable)-multiplicity(den,factor,variable)

def infinity_order(f, variable=x):
    num, den = sp.fraction(sp.cancel(f))
    return sp.degree(den,variable)-sp.degree(num,variable)

# Positive polynomial automorphism, independently differentiate its actual pair.
Pa, Qa = x, y+x*x
Ja, dpa, dqa = frame(Pa,Qa)
Ta = sp.expand(Qa**2-Pa**3)
same('automorphism full J',Ja,1)
same('automorphism DpP',dpa(Pa),1)
same('automorphism DpQ',dpa(Qa))
same('automorphism DqP',dqa(Pa))
same('automorphism DqQ',dqa(Qa),1)
same('automorphism normalization',Ta.subs({x:t*t,y:t**3-t**4},simultaneous=True))
positive_orders = []
f = 1/Ta
for n in range(5):
    # Treat T as a monic quadratic in y over Q(x), not as a guessed denominator.
    num, den = sp.fraction(sp.cancel(f))
    factor = sp.Poly(Ta,y,domain=sp.QQ.frac_field(x))
    def tmul(p):
        p = sp.Poly(p,y,domain=sp.QQ.frac_field(x))
        out = 0
        while True:
            q, rem = p.div(factor)
            if not rem.is_zero:
                return out
            p, out = q, out+1
    order = tmul(num)-tmul(den)
    assert order == -n-1
    positive_orders.append(order)
    f = dpa(f)

# Exact-J localized negative control, with both prime factors retained.
h = x*y-1
P = z*z
Q = z**3+h/(4*x*x*z)
g = h+8*x*x*z**4
T = sp.cancel(Q*Q-P**3)
J, dp, dq = frame(P,Q)
same('localized full J',J,1)
same('complete factorization',T,h*g/(16*x**4*z*z))
same('localized DpP',dp(P),1)
same('localized DpQ',dp(Q))
same('localized DqP',dq(P))
same('localized DqQ',dq(Q),1)
for coord in (x,y):
    same('commutator on '+str(coord),dp(dq(coord))-dq(dp(coord)))

factor_data = []
for name, fac, ybranch, zi in [
    ('h',h,1/t,t*t+1),
    ('g',g,(1-8*t*t*(t*t+1)**4)/t,-(t*t+1))]:
    sub = {x:t,y:ybranch}
    same(name+' source equation',fac.subs(sub,simultaneous=True))
    same(name+' P normalization',P.subs(sub,simultaneous=True),zi**2)
    same(name+' Q normalization',Q.subs(sub,simultaneous=True),zi**3)
    eta = sp.cancel(1/sp.diff(fac,y).subs(sub,simultaneous=True))
    quotient = sp.cancel(T/fac)
    Hi = sp.cancel(quotient.subs(sub,simultaneous=True))
    same(name+' complete adjunction',Hi*sp.diff(zi,t),zi**2*eta)
    rows = []
    for label, factor in [('0',t),('+i',t-sp.I),('-i',t+sp.I)]:
        oe, oh = finite_order(eta,factor,t), finite_order(Hi,factor,t)
        rows.append([label,oe,oh,oe-oh])
    # Rational differential contributes dt of order -2 at infinity.
    oe, oh = infinity_order(eta,t)-2,infinity_order(Hi,t)
    rows.append(['infinity',oe,oh,oe-oh])
    assert rows == [['0',-1,-2,1],['+i',0,2,-2],['-i',0,2,-2],['infinity',-1,-2,1]]
    factor_data.append({'factor':name,'punctures':rows})

pole_orders = []
f = 1/x
for n in range(7):
    actual = [finite_order(f,x),finite_order(f,x-sp.I),finite_order(f,x+sp.I),infinity_order(f)]
    expected = [-2*n-1,0 if n==0 else 1-2*n,0 if n==0 else 1-2*n,4*n+1]
    assert actual == expected, (n,actual,expected)
    pole_orders.append({'n':n,'orders':actual})
    f = dp(f)

# The logarithmic repair and a deliberately wrong lifted derivation.
for label, PP, QQ, TT, DP, DQ in [('polynomial',Pa,Qa,Ta,dpa,dqa),('localized',P,Q,T,dp,dq)]:
    E = lambda f: sp.cancel(2*PP*DP(f)+3*QQ*DQ(f))
    H = lambda f: sp.cancel(2*QQ*DP(f)+3*PP**2*DQ(f))
    same(label+' Euler logarithmic action',E(TT),6*TT)
    same(label+' tangent action',H(TT))
    same(label+' fixed pole under Euler',E(TT**-2),-12*TT**-2)
    same(label+' fixed pole under tangent',H(TT**-2))
bad_dp_P = sp.cancel(sp.diff(P,x)/(4*x))
assert sp.cancel(bad_dp_P-1) != 0
assert pole_orders[2]['orders'][0] < pole_orders[1]['orders'][0]
result = {'status':'PASS','coefficient_field':'Q(i)','sympy':sp.__version__,
          'identities':checks,'positive_T_orders_n0_to4':positive_orders,
          'complete_factor_data':factor_data,'localized_Dp_orders_n0_to6':pole_orders,
          'mutations_rejected':['omitted z in Dp coefficient fails Dp(P)=1',
                                'clamped n=1 pole bound fails at n=2'],
          'scope':'Finite exact checks support formulas; all-n proofs are in result.md.'}
Path(__file__).with_name('certificate.json').write_text(json.dumps(result,indent=2,default=int)+'\n')
print(json.dumps({'status':'PASS','identities':len(checks),'factor_count':2,'iterates':7,
                  'mutations_rejected':2}))

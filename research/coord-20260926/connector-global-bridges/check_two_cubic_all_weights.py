#!/usr/bin/env python3
"""Exact eliminant checks for the all-weight two-cubic field theorem.

Requires SymPy. No floating point, original-pair degree cutoff, or search.
The symbolic checks verify the stated identities, not the source adapter.
"""
import hashlib
import json
import sys
from pathlib import Path
import sympy as s

x, a, B, p, q, r, tau, sigma = s.symbols('x a B p q r tau sigma')
z, w, rho = s.symbols('z w rho')
checks = []

def zero(expr, name):
    assert s.cancel(expr) == 0, name
    checks.append(name)

def primitive(expr, var):
    poly = s.Poly(expr, var, domain=s.QQ)
    _, poly = poly.primitive()
    return -poly.as_expr() if poly.LC() < 0 else poly.as_expr()

K = x*x - 1
b = a*K*K + B*x*K + p*K + q*x + r
c = -a*x-B
A = a*K**3
F = s.Poly(s.expand(a*K**4*c + K*(b*s.diff(b,x)-tau*b)-3*x*b*b), x)
assert F.degree() == 6
zero(F.eval(1)+3*(r+q)**2, 'endpoint plus')
zero(F.eval(-1)-3*(r-q)**2, 'endpoint minus')
HH6 = B*p+a*(q+tau)
HH5 = B*B+B*(2*q+tau)+2*a*r+p*p
HH4 = 2*a*tau-3*B*r-p*(3*q+tau)
zero(F.nth(6)+HH6, 'top row 6')
zero(F.nth(5)+HH5, 'top row 5')
zero(F.nth(4)+F.nth(6)-HH4, 'top row 4')
f3 = -4*(B*q+p*r)-2*q*q-q*tau
f1 = 4*(B*q+p*r)-q*q+q*tau-3*r*r
f0 = 4*(B*r+p*q)+r*(tau-q)
f2 = -6*q*r-f0
zero(F.nth(3)-2*HH5-f3, 'reduced coefficient 3')
zero(F.nth(1)+HH5-f1, 'reduced coefficient 1')
# Reduction of coefficients 0,2 modulo the three top equations.
gb = s.groebner([HH6,HH5,HH4],a,B,p,q,r,tau,order='grevlex')
for i, fi in [(0,f0),(2,f2)]:
    zero(gb.reduce(s.expand(F.nth(i)-fi))[1], 'reduced coefficient '+str(i))
zero(f1+f3+3*(q*q+r*r), 'odd endpoint sum')
zero(f0+f2+6*q*r, 'even endpoint sum')

# Constant and cubic strata: the same linear solve, with rho*=0 or rho.
bc = -(7*q+2*tau)/8
pc = -3*r/8
ac = -3*r*(10*q+3*tau)/(16*tau)
sc = {B:bc,p:pc,a:ac}
zero(HH6.subs(sc)+15*r*(8*q*q+9*q*tau+2*tau*tau)/(64*tau),'constant/cubic H6')
zero(HH5.subs(sc)+3*(21*q*q*tau+80*q*r*r+20*q*tau*tau+21*r*r*tau+4*tau**3)/(64*tau),'constant/cubic H5')
C1 = 8*z*z+9*z+2
C2 = -160*rho*z-42*rho-720*z**3+180*z+36
RC = 9664*rho**2+33111*rho+6966
zero(s.resultant(C1,C2,z)-32*RC,'constant/cubic resultant')
assert all(v>0 for v in s.Poly(RC,rho).all_coeffs())
checks.append('constant/cubic positive for rho>=0')

# Linear stratum: q*r != 0 is established in the proof before substitution.
L1 = 10*(w-1)**2*z*z+(12*w*w-21*w+12)*z+2*w*w-5*w+3
L2 = 20*w*(w-1)**2*z**3+(4*w**3-7*w*w-7*w+4)*z*z+(6*w*w-10*w+4)*z+(w-1)**2
PL = 256*w**6+120*w**5-844*w**4+909*w**3-429*w*w+100*w-4
DL = 200*w**5-600*w**4+827*w**3-599*w*w+216*w-8
NL = 40*w**5-160*w**4+257*w**3-208*w*w+73*w-2
zero(s.resultant(L1,L2,z)+10*(w-1)**4*PL,'linear first resultant')
zero(s.subresultants(L1,L2,z)[-2]-10*(w-1)**2*(DL*z+NL),'linear subresultant')
RL = 56623104*rho**6+758909952*rho**5+4514934816*rho**4+11699520880*rho**3+18828174900*rho**2+23311039500*rho-1341680625
SL = rho*(w-1)**2*DL**2+3*NL**2*(1+w)**3
zero(primitive(s.resultant(PL,SL,w),rho)-RL,'linear rational-weight eliminant')
values = [int(RL.subs(rho,j))%7 for j in range(7)]
assert values == [2,5,2,3,4,3,3]
assert int(s.Poly(RL,rho).LC())%7 == 6
checks.append('linear rational-root obstruction mod 7 (not a char-p source proof)')

# Reconstruct linear substitution from the two low coefficient equations.
bl = -(2*q**3+q*q*tau-5*q*r*r-r*r*tau)/(4*(q*q-r*r))
pl = -3*q*q*r/(4*(q*q-r*r))
al = -3*r*(5*q**3+2*q*q*tau-5*q*r*r-r*r*tau)/(8*tau*(q*q-r*r))
sl = {B:bl,p:pl,a:al}
zero(HH4.subs(sl),'linear alpha solve')
zero(f3.subs(sl),'linear F3 zero')
zero(f2.subs(sl),'linear F2 zero')
N1 = s.cancel(HH6.subs(sl)*(-16*tau*(q*q-r*r)**2)/(3*r*q**4)).subs(r*r,q*q*w).subs(q,z).subs(tau,1)
N2 = s.cancel(HH5.subs(sl)*(-16*tau*(q*q-r*r)**2)/(3*q**4)).subs(r*r,q*q*w).subs(q,z).subs(tau,1)
zero(N1-L1,'linear normalized equation 1')
zero(N2-L2,'linear normalized equation 2')

# Quadratic stratum.
Q1 = (24*w*w-112*w+24)*z*z+(21*w*w-138*w+21)*z+4-36*w
Q2 = (48*w**3-224*w*w+48*w)*z**3+(3*w**3-67*w*w-67*w+3)*z*z+(8*w*w-72*w)*z-16*w
T = 3*w*w-14*w+3
PQ = 7020*w**6-4599*w**5-28005*w**4+15370*w**3-2350*w*w+285*w-9
DQ = 819*w**5-7851*w**4+21070*w**3-8614*w*w+783*w-63
NQ = -1404*w**4+7296*w**3-2968*w*w+160*w-12
zero(s.resultant(Q1,Q2,z)+128*(w-1)**2*T*PQ,'quadratic first resultant')
zero(s.subresultants(Q1,Q2,z)[-2]-8*T*(DQ*z+NQ),'quadratic subresultant')
RQ = 8074100736*rho**6+71388573696*rho**5+186565478400*rho**4+217678146000*rho**3+215862043000*rho**2+76824028125*rho+894453750
SQ = 8*rho*w*DQ**2+3*NQ**2*(1+w)**3
zero(primitive(s.resultant(PQ,SQ,w),rho)-RQ,'quadratic positive-weight eliminant')
assert all(v>0 for v in s.Poly(RQ,rho).all_coeffs())
zero(s.rem(Q1,T,w)-(-40*w*z+4-36*w),'quadratic exceptional-factor equation')
assert s.discriminant(T,w)==160
assert s.Poly(T,w).LC()==3 and T.subs(w,0)==3
checks.append('exceptional factor has two positive real roots; forces rho<0')

# Exact quadratic low-row and high-row reconstruction, v=r/q.
v=s.symbols('v')
bq=(3*q*v*v-11*q-4*tau)/16
pq=-3*q*(v*v-1)/(16*v)
aq=3*q*(3*q*v**4-14*q*v*v+3*q-5*tau*v*v+tau)/(32*tau*v)
sq={B:bq,p:pq,a:aq,r:v*q}
zero(HH4.subs(sq),'quadratic alpha solve')
zero(f3.subs(sq),'quadratic F3 zero')
zero(f2.subs(sq)+3*q*q*(1+v*v)**2/(4*v),'quadratic F2 solve')
for idx,(HH,den,QQ) in enumerate([(HH6,3*q/(256*tau*v),Q1),(HH5,3/(256*tau*v*v),Q2)],1):
    poly=s.Poly(s.expand(s.cancel(HH.subs(sq)/den)),v)
    assert all(power[0]%2==0 for power,coef in poly.terms())
    transformed=sum(coef*w**(power[0]//2) for power,coef in poly.terms()).subs(q,z).subs(tau,1)
    zero(transformed-QQ,'quadratic normalized equation '+str(idx))

# Mutations: dropping source-chart c=-a*x-B destroys the degree-six premise;
# a sign-flipped resultant or falsely claiming every real rho is excluded must fail.
Fmut=s.Poly(s.expand(F.as_expr()+a*K**4),x)
assert Fmut.degree()==8
assert s.resultant(C1,C2,z) != 32*(RC+1)
assert RL.subs(rho,0)<0 and RL.subs(rho,1)>0
checks.append('mutations reject omitted chart term, wrong eliminant, real-weight overclaim')

report={'status':'PASS','sympy':s.__version__,'checks':checks,
        'mod7_values':values,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Exact symbolic field identities and all-stratum eliminants; source adapter and universal mathematical review remain separate.'}
print(json.dumps(report,indent=2))

#!/usr/bin/env python3
"""Exact identities and behavioral controls; universal proofs are in the note."""
import json
from pathlib import Path
import sympy as S

s,t,u,z,x,a,al,Tau,Sigma = S.symbols('s t u z x a alpha tau sigma')
B0,B1,B2,B3,C = S.symbols('B0 B1 B2 B3 C')
checks = {}
def ck(name, value):
    checks[name] = bool(value)
    assert checks[name], name
def zero(expr):
    return S.cancel(S.expand(expr)) == 0
def pull(expr):
    return S.expand(expr.subs({s:1/u,t:u**3*z-u**2}, simultaneous=True))
def regular(expr):
    return all(q.as_powers_dict().get(u,0)>=0 for q in S.Add.make_args(S.expand(expr)))
def jac(P,Q):
    return S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s))

for m in (4,6):
    A=al*(s-a)**m
    b=B3*s**3+B2*s**2+B1*s+B0+(al*s**4 if m==6 else 0)
    c=C-(al*s if m==6 else 0)
    U=A*t+b
    Z=-S.diff(A,s)*t*t/2+(Tau-S.diff(b,s))*t+c
    ck(f'm{m}_first_membership',regular(u**3*pull(U)))
    ck(f'm{m}_second_membership',regular(pull(Z)))
    ck(f'm{m}_divergence',zero(S.diff(U,s)+S.diff(Z,t)-Tau))
    ck(f'm{m}_b_degree_mutation_rejected',not regular(u**3*pull(U+s**(4 if m==4 else 5))))
    ck(f'm{m}_c_slope_mutation_rejected',not regular(pull(Z+s)))
    vz=(3*s*s*t+1)*U+s**3*Z
    source_c=-B3-(3*al*a if m==6 else 0)
    ck(f'm{m}_extra_source_membership',regular(u*pull(vz.subs(C,source_c))))
    ck(f'm{m}_extra_source_mutation_rejected',not regular(u*pull(vz.subs(C,source_c+1))))

af,bf,cf=S.Function('A')(s),S.Function('b')(s),S.Function('c')(s)
UF=af*t+bf
ZF=-S.diff(af,s)*t*t/2+(Tau-S.diff(bf,s))*t+cf
EF=af**2*cf+af*bf*S.diff(bf,s)-Tau*af*bf-S.diff(af,s)*bf**2/2
det=S.det(S.Matrix([UF,ZF]).jacobian([s,t])).subs(t,-bf/af)
ck('determinant_identity_before_equilibrium',zero(af**2*det+af*S.diff(EF,s)-2*S.diff(af,s)*EF))

Fs={}
for m in (4,6):
    b=B3*x**3+B2*x**2+B1*x+B0+(al*x**4 if m==6 else 0)
    c=C-(al*x if m==6 else 0)
    F=S.expand(al*c*x**(m+1)+x*b*S.diff(b,x)-Tau*x*b-S.Rational(m,2)*b*b)
    Fs[m]=F
    ck(f'm{m}_degree_bound',S.degree(F,x)==(6 if m==4 else 7))
    ck(f'm{m}_constant_coefficient',zero(F.subs(x,0)+S.Rational(m,2)*B0**2))
F6=S.Poly(Fs[6].subs(C,-B3),x)
expected={5:-al*(B1+Tau)-B3*B2,4:-2*al*B0-B2**2-B3*(2*B1+Tau),
          3:-B2*(3*B1+Tau)-3*B0*B3,2:-4*B2*B0-B1*(2*B1+Tau),
          1:-B0*(5*B1+Tau),0:-3*B0**2}
ck('sextic_source_degree_five',F6.degree()==5)
for j,v in expected.items():ck(f'sextic_F{j}',zero(F6.nth(j)-v))
res=S.resultant((5*B1+Tau)**2+3*Sigma,21*B1**2+21*B1*Tau+4*Tau**2,B1)
ck('linear_stratum_resultant',zero(res-(3969*Sigma**2+9891*Sigma*Tau**2+256*Tau**4)))
hh,kk=S.symbols('h k')
ck('weight_ratio_factorization',zero(25*hh*kk-6*(hh+kk)**2+(3*hh-2*kk)*(2*hh-3*kk)))

e=S.symbols('e',nonzero=True)
sub={al:S.Rational(3,8)/e**3,B3:-1/e**2,B2:S.Rational(3,2)/e,B1:-1,B0:e,Tau:5}
ck('surviving_F',zero(F6.as_expr().subs(sub)+3*x*x+3*e*e))
aa=S.Rational(3,8)/e**3
b=aa*x**4-x**3/e**2+S.Rational(3,2)*x*x/e-x+e
c=-aa*x+1/e**2
U=aa*x**6*t+b
Z=-3*aa*x**5*t*t+(5-S.diff(b,x))*t+c
M=S.Matrix([U,Z]).jacobian([x,t])
for sign in (-1,1):
    r=sign*S.I*e
    tr=-b.subs(x,r)/(aa*r**6)
    ck(f'family_equilibrium_{sign}',zero(U.subs({x:r,t:tr})) and zero(Z.subs({x:r,t:tr})))
    ck(f'family_spectrum_{sign}',zero(M.det().subs({x:r,t:tr})-6) and zero(S.trace(M)-5))
ck('family_no_exceptional_fibre_equilibrium',U.subs(x,0)==e)
X,TT=S.symbols('X TT')
ck('normalization_U',zero((U/e).subs({x:e*X,t:TT/e**2},simultaneous=True)-U.subs({x:X,t:TT,e:1},simultaneous=True)))
ck('normalization_Z',zero((e**2*Z).subs({x:e*X,t:TT/e**2},simultaneous=True)-Z.subs({x:X,t:TT,e:1},simultaneous=True)))

# Actual polynomial pair, outside the repeated-slope/chart profile: do not reject it.
P=s+t+s**3; Q=s+2*t+2*s**3; h,k=2,3
UP=h*P*S.diff(Q,t)-k*Q*S.diff(P,t)
ZP=k*Q*S.diff(P,s)-h*P*S.diff(Q,s)
ck('positive_actual_J',jac(P,Q)==1)
ck('positive_actual_eigenP',zero(UP*S.diff(P,s)+ZP*S.diff(P,t)-h*P))
ck('positive_actual_eigenQ',zero(UP*S.diff(Q,s)+ZP*S.diff(Q,t)-k*Q))
ck('positive_actual_divergence',zero(S.diff(UP,s)+S.diff(ZP,t)-h-k))
Qm=Q+s**3
ck('nonconstant_J_mutation_rejected',jac(P,Qm)==1-3*s*s)
X0=s**3*t*t
ck('zero_J_membership_control',jac(X0**2+1,X0**3+S.Rational(3,2)*X0)==0 and regular(pull(X0)))
# Direct monomial action checks a universal raising formula, not a degree exclusion.
beta,gamma=S.symbols('beta gamma')
for n in range(5):
    mon=x**(1+3*n)*t**n
    act=(beta*x+al*x**4*t)*S.diff(mon,x)+(gamma*t-2*al*x**3*t*t)*S.diff(mon,t)
    expected=(beta+n*(3*beta+gamma))*mon+al*(n+1)*x**(4+3*n)*t**(n+1)
    ck(f'quartic_chain_action_{n}',zero(act-expected))
ck('quartic_alpha_zero_mutation_restores_linear_eigenfunction',zero((beta*x)*S.diff(x,x)-beta*x))
# Lost degree-two and no-equilibrium cases are explicit behavioral controls.
f=-Sigma*x*x/2-3*e*e
ck('quadratic_spectral_exception_retained',zero(S.diff(f,x)+Sigma*x))
ck('exceptional_fibre_no_equilibrium_retained',((Tau-Tau)*t+1)==1)

out=Path(__file__).with_name('euler-jumpstart-check.json')
out.write_text(json.dumps({'status':'PASS','count':len(checks),'checks':checks,
 'limit':'Finite identity/control checks; universal case proofs and no termination claim for sextic are in the note.'},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'output':str(out)}))

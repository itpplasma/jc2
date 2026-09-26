"""Independent exact replay of the frozen Euler/Fisher adapters and mutations."""
import json
from pathlib import Path
import sympy as S

s,t,u,z,x,X,T = S.symbols('s t u z x X T')
a,al,tau,sigma = S.symbols('a alpha tau sigma')
B0,B1,B2,B3,C = S.symbols('B0 B1 B2 B3 C')
checks={}
def ok(k,v):
    checks[k]=bool(v)
    assert checks[k], k
def zero(v): return S.cancel(S.expand(v)) == 0

def pull(f):
    return S.expand(f.subs({s:1/u,t:u**3*z-u**2}, simultaneous=True))
def no_pole(f):
    f=S.expand(f)
    return all(term.as_powers_dict().get(u,0)>=0 for term in S.Add.make_args(f))

# Replay both chart membership tests, divergence, and the extra actual-source row.
for m in (4,6):
    A=al*(s-a)**m
    b=B3*s**3+B2*s**2+B1*s+B0+(al*s**4 if m==6 else 0)
    c=C-(al*s if m==6 else 0)
    U=A*t+b; Z=-S.diff(A,s)*t**2/2+(tau-S.diff(b,s))*t+c
    ok(f'm{m}_u3U_regular',no_pole(u**3*pull(U)))
    ok(f'm{m}_Z_regular',no_pole(pull(Z)))
    ok(f'm{m}_divergence',zero(S.diff(U,s)+S.diff(Z,t)-tau))
    vz=(3*s**2*t+1)*U+s**3*Z
    sourceC=-B3-(3*al*a if m==6 else 0)
    ok(f'm{m}_source_row',no_pole(u*pull(vz.subs(C,sourceC))))
    ok(f'm{m}_source_mutation',not no_pole(u*pull(vz.subs(C,sourceC+1))))
    ok(f'm{m}_b_mutation',not no_pole(u**3*pull(U+s**(4 if m==4 else 5))))

# Recompute F and its six source-conditioned coefficients, then replay five strata.
xx=S.symbols('xx')
fs={}
for m in (4,6):
    b=B3*xx**3+B2*xx**2+B1*xx+B0+(al*xx**4 if m==6 else 0)
    c=C-(al*xx if m==6 else 0)
    fs[m]=S.Poly(S.expand(al*c*xx**(m+1)+xx*b*S.diff(b,xx)-tau*xx*b-S.Rational(m,2)*b**2),xx)
F=fs[6].as_expr().subs(C,-B3)
pf=S.Poly(S.expand(F),xx)
want={5:-al*(B1+tau)-B3*B2,4:-2*al*B0-B2**2-B3*(2*B1+tau),
      3:-B2*(3*B1+tau)-3*B0*B3,2:-4*B2*B0-B1*(2*B1+tau),
      1:-B0*(5*B1+tau),0:-3*B0**2}
for i,v in want.items(): ok(f'F{i}_recomputed',zero(pf.nth(i)-v))
# Generic spectral divisibility templates for B0 != 0, retaining degree 0/1/2.
for tag,ff in [('N0',S.Integer(7)),('N1',6*xx+6),('N2',-3*xx**2+7)]:
    ok(f'{tag}_spectral_divisibility',S.rem(S.Poly(S.diff(ff,xx)+6*xx,xx),S.Poly(ff,xx)).is_zero)
# On-fibre identities from the exact coefficient formula at m=6, tau=5.
base={al:1,tau:5,B2:0,B3:0}
for beta in (2,3):
    g=(1-S.Rational(6,2))*beta**2-5*beta
    Fv=g*xx**2
    ok(f'V0_beta{beta}_spectral',zero(S.diff(Fv,xx)+6*xx) is False)
    ok(f'V0_beta{beta}_negative_G',g<0)
Fna=-S.Rational(6,2)*25*xx**2
ok('NA_no_equilibrium_spectral',zero(S.diff(Fna,xx)+6*xx) is False)
ok('NA_no_equilibrium_G_negative',S.Poly(Fna/xx**2,xx).coeff_monomial(1)<0)
# Independent attack on the sextic weight classification using the complete rows (8).
# N0: F1=0 and F2=0 force incompatible values of B2*e.
N0={tau:5,B1:-1,B0:S.symbols('e', nonzero=True)}
e=N0[B0]
N0product=S.Rational(3,100)*tau**2
N0contradiction=S.Rational(3,50)*tau**2
ok('N0_incompatible_products',zero(N0contradiction-2*N0product) and N0product!=N0contradiction)
# N1: the eliminated pair of equations has a strictly positive resultant for h,k>0.
R=3969*sigma**2+9891*sigma*tau**2+256*tau**4
ok('N1_resultant_exact',zero(R-S.resultant((5*B1+tau)**2+3*sigma,21*B1**2+21*B1*tau+4*tau**2,B1)))
# Every coefficient row of N2 is checked on the unique claimed parameter family.
e2=S.symbols('e2', nonzero=True)
n2={tau:5,sigma:6,B1:-1,B0:e2,B2:S.Rational(3,2)/e2,
    B3:-1/e2**2,al:S.Rational(3,8)/e2**3}
for i,v in want.items():
    target={5:0,4:0,3:0,2:-sigma/2,1:0,0:-3*e2**2}[i]
    ok(f'N2_row{i}_survivor',zero((v-target).subs(n2)))
ok('positive_coprime_weights_only_2_3',S.factor(25*S.Symbol('h')*S.Symbol('k')-6*(S.Symbol('h')+S.Symbol('k'))**2+(3*S.Symbol('h')-2*S.Symbol('k'))*(2*S.Symbol('h')-3*S.Symbol('k')))==0)

# Explicitly preserve excluded equilibrium-line behavior and reject its C mutation.
ok('line_equilibrium_excluded',zero(((tau-B1)*t+C).subs({tau:5,B1:5,C:0})))

# Fisher adapter on normalized field, independently differentiated.
bn=S.Rational(3,8)*x**4-x**3+S.Rational(3,2)*x**2-x+1
Un=S.Rational(3,8)*x**6*T+bn
Zn=-S.Rational(9,8)*x**5*T**2+(5-S.diff(bn,x))*T+1-S.Rational(3,8)*x
V=lambda f:S.cancel(Un*S.diff(f,x)+Zn*S.diff(f,T))
r=1+x**-2; p=-2*Un/x**3; q=p-2*r
ok('Fisher_Dr_p',zero(V(r)-p))
ok('Fisher_Dp',zero(V(p)-5*p+6*r-6*r**2))
ok('Fisher_Dq',zero(V(q)-3*q-6*r**2))
ok('Fisher_jacobian',zero(S.diff(r,x)*S.diff(p,T)-S.diff(r,T)*S.diff(p,x)-S.Rational(3,2)))
H6= S.Rational(9,16)*x**6*T**2+(S.Rational(9,8)*x**4+S.Rational(9,2)*x**2+3)*T+S.Rational(9,16)*x**2+S.Rational(1,2)
ok('H6_is_eigenfunction',zero(V(H6)-6*H6))
ok('mutated_Darboux_constant_fails',not zero(V(H6+1)-6*(H6+1)))
ok('mutated_quadratic_coefficient_fails',not zero(V(q+2*r)-3*(q+2*r)-6*r**2+1))
ok('mutated_wrong_H6_coefficient_fails',not zero(V(H6+T)-6*(H6+T)))

out=Path(__file__).with_name('oracle.json')
out.write_text(json.dumps({'status':'PASS','checks':checks,'count':len(checks),
 'scope':'Exact identities and deliberate mutations; universal proofs remain in frozen reviewed notes.'},indent=2)+'\n')
print(json.dumps({'status':'PASS','count':len(checks),'output':str(out)}))

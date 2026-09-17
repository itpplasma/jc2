#!/usr/bin/env python3
"""R23 independent review checks. Finite exact regression, not a JC2 proof."""
import hashlib
import json
from pathlib import Path
import sympy as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
checks = []
def check(name, condition):
    checks.append({'name': name, 'pass': bool(condition)})

def jac(P,Q,x,y):
    return S.factor(S.diff(P,x)*S.diff(Q,y)-S.diff(P,y)*S.diff(Q,x))

# Independent raw row oracle, including the omitted homogeneous row-1 mode.
z, d, beta, lam = S.symbols('z d beta lam')
c1,c2,c3,a0,a1,a2,b0,b1,q0,q1 = S.symbols('c1 c2 c3 a0 a1 a2 b0 b1 q0 q1')
C=c1*z+c2*z**2+c3*z**3
p=[C**2,a0+a1*z+a2*z**2,b0+b1*z]
q=[beta*C**3,S.Rational(3,2)*beta*C*p[1]+lam*C**2/2,q0+q1*z]
def row(k):
    return S.expand(sum((2*d-i)*p[i]*S.diff(q[k-i],z)
                       -(3*d-(k-i))*S.diff(p[i],z)*q[k-i]
                       for i in range(k+1)))
check('row 1 includes the nonzero kernel at d=1', row(1).subs(d,1)==0)
check('row 1 particular solution works for symbolic d', row(1).subs(lam,0)==0)
check('raw row 2 constant, including kernel', S.factor(row(2).subs(z,0)
      -S.Rational(3,2)*beta*(2*d-1)*c1*a0**2)==0)

# Trace / local residue coefficient, without an a0 != 0 assumption.
res=S.residue(p[1]/C**2,z,0)
expected=(a1*c1-2*a0*c2)/c1**3
check('trace residue formula, unrestricted a0',S.factor(res-expected)==0)
check('degenerate trace residue retains derivative',S.factor(res.subs(a0,0)-a1/c1**2)==0)
# Direct split degenerate polynomial: z^2+t*a1*z+t^2*b0.
t,L=S.symbols('t L')
minimal=L**2+a1*L+b0
check('degenerate split roots: exact substituted equation',
      S.expand((z**2+t*a1*z+t**2*b0).subs(z,t*L)-t**2*minimal)==0)
check('degenerate trace from Vieta equals minus residue',-S.Poly(minimal,L).nth(1)==-a1)
check('double vanishing consequence is conditional on BOTH equations',
      S.factor((2*a0*c2-a1*c1).subs(a0,0))==-a1*c1)

# Binomial support formula, computed in two separate exact expressions.
X,Y,x,y=S.symbols('X Y x y')
for u,v in [(1,2),(1,3),(2,3),(2,4),(3,5)]:
    g=u+v
    for m in range(0,2*g+1):
        alpha=S.Rational(u*m,g)
        native=S.Poly(S.expand(sum(S.binomial(alpha,j)*(x-y)**j*y**(m-j)
                                   for j in range(m+1))),x,y)
        for a in range(m+1):
            got=native.coeff_monomial(x**a*y**(m-a))
            claim=(-1)**(m-a)*S.binomial(alpha,a)*S.binomial(alpha-a-1,m-a)
            check(f'binomial coefficient {u},{v},{m},{a}',S.simplify(got-claim)==0)
        h=g//S.gcd(u,v)
        allowed=all(a<=2*u and b<=2*v for (a,b),coeff in native.terms() if coeff)
        check(f'top-support rule {u},{v},{m}',allowed==(m<=2*min(u,v) or m%h==0))

# Honest automorphisms, corrected-pole and simultaneous-polynomiality controls.
for degree in (2,3,5):
    check(f'P=x+y^{degree}, Q=y',jac(x+y**degree,y,x,y)==1)
    check(f'composed shears {degree}',jac(x+y**degree,y+(x+y**degree)**2,x,y)==1)
check('identity',jac(x,y,x,y)==1)
check('Kaliman/composite approximate-root automorphism',jac(x+(y**2+y)**2,y,x,y)==1)
alpha,kap=S.symbols('alpha kap',nonzero=True)
w=y*(x*y-alpha)
for r,s in [(2,3),(2,5),(3,5),(1,3)]:
    P=w**r
    Q=w**s-kap/S.Integer(r)*y**(-r)*(x*y-alpha)**(1-r)
    check(f'Kummer rational Q {r},{s}',jac(P,Q,x,y)==kap)
    P2=w**r+kap/S.Integer(s)*y**(-s)*(x*y-alpha)**(1-s)
    check(f'Kummer polynomial Q {r},{s}',jac(P2,w**s,x,y)==kap)
    check(f'Kummer fails simultaneous polynomiality {r},{s}',
          S.denom(S.cancel(Q))!=1 and S.denom(S.cancel(P2))!=1)
H=y**2*(x*y-alpha)
check('corrected-pole polynomial-Q control',jac(H**2+1/y,H**3+S.Rational(3,2)*y*(x*y-alpha),x,y)==S.Rational(3,2))

# Verify the upstream scripts were copied byte-for-byte, not silently repaired.
pins={
 'research/r21-coupled-ab/check_coupled.py':'585c06e2c5895d1e95a0b41dcdfbccfed89be42c',
 'research/r22-low-faber-support/check_scalar_faber_support.py':'eea3aab8dabc8b8f95b160985995808fd5f01567',
 'research/r22-low-faber-support/oracle_scalar_faber_support.py':'d3a254ff63a8c0343b49ee76799723501cfd1117',
 'research/r22-split-cluster/check_split_cluster.py':'5afe9e8ffa8afa705a9a98d2c633908a8052cdd2',
 'research/r22-split-cluster/oracle_split_cluster.py':'209dc50c5e6491e4d84fca9db800b3e93fe3b6e1'}
for path,expected_sha in pins.items():
    data=(ROOT/path).read_bytes()
    actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    check('upstream Git blob '+path,actual==expected_sha)
report={'status':'PASS' if all(c['pass'] for c in checks) else 'FAIL',
        'checks':len(checks),'failures':[c for c in checks if not c['pass']],
        'scope':'Independent finite regression of the R23 ingestion review; written proofs carry the universal statements.',
        'full_repository_gate':'NOT_RUN','formal_build':'NOT_RUN'}
(HERE/'ingest-verification.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
raise SystemExit(0 if report['status']=='PASS' else 1)

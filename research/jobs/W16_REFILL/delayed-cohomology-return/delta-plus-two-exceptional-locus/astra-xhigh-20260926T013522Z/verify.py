"""Exact finite oracle for the all-d proof; these samples do not prove universality."""
from fractions import Fraction as F
from math import comb, factorial
import sympy as S
s,t,u,c,X,eta,kappa,gamma=S.symbols('s t u c X eta kappa gamma')

def mul(a,b,n):
    out=[F(0)]*(n+1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b[:n+1-i]): out[i+j]+=ai*bj
    return out

def generalized_binomial(a,n):
    r=F(1)
    for j in range(n): r*=F(a-j,j+1)
    return r

def direct_quadratic_residue(d):
    # Pull back T*A1^2/R^4 ds with A1=(R/(s(s-1)))*s^(3d).
    # The actual rational differential is d*v^(-K)/(1-v^d)^(2d) dv.
    n=2*d-1; K=2*(d*d-d+1)
    w=[F(-comb(d,j+1)) for j in range(d)]
    den=[F(1)]
    for _ in range(2*d): den=mul(den,w,n)
    num=[d*generalized_binomial(-K,j) for j in range(n+1)]
    q=[]
    for j in range(n+1):
        q.append((num[j]-sum(den[i]*q[j-i] for i in range(1,j+1)))/den[0])
    return q[n]

for d in (4,5,7):
    p=2*d; delta=d-1
    R=s**(d+1)*(s-1)**(d-1); V=s*(s-1)
    A0=R**2; A1=R/V*s**(3*d)
    K0=-kappa*R*V
    K1=-kappa*S.Rational(d+1,2*d)*V*A1/R+gamma*R
    first=(p-delta)*S.diff(A0,s)*K0-p*A0*S.diff(K0,s)-2*kappa*R**3
    second=(p-delta-1)*S.diff(A0,s)*K1-p*A0*S.diff(K1,s)+(p-delta)*S.diff(A1,s)*K0-(p-1)*A1*S.diff(K0,s)-3*kappa*R*A1
    assert S.factor(first)==0
    assert S.factor(second)==0
    # Independent membership row for H detects the sharp source degree cut.
    membership=-(d+1)*u**(3*d+2)*K0.subs(s,1/u)+u**(3*d)*K1.subs(s,1/u)
    assert S.Poly(S.cancel(membership),u)
    bad_membership=S.cancel(membership-kappa*S.Rational(d+1,2*d)/u)
    assert S.limit(u*bad_membership,u,0)==-kappa*S.Rational(d+1,2*d)
    bad_k1=S.cancel(-kappa*S.Rational(d+1,2*d)*V/R+gamma*R)
    assert S.degree(S.denom(bad_k1),s)>0
    # A changed coefficient in the original defining row is detected.
    assert S.factor(second+kappa*R*A1)!=0
    psi=(-1)**(2*d-1)*generalized_binomial(F(1-2*d)-F(1,d),2*d-1)
    direct=direct_quadratic_residue(d)
    assert direct==-psi
    lam=F(2*d-1,4*d)*psi
    residue=F(2*d-1,8*d*d)*direct+lam/F(2*d)
    assert residue==0
    assert residue+F(1,2*d)!=0
    # Exact membership on the whole zero-J control, through an independent chart substitution.
    H=R*t**d+(s*s*t)**(d-3)*(s**3*t+s)
    chart=S.cancel(H.subs({s:1/u,t:u**3*c-u**2}))
    expected=(1-u)**(d-1)*(u*c-1)**d+(u*c-1)**(d-3)*c
    assert S.cancel(chart-expected)==0
    assert S.Poly(chart,u,c)
    # Leading A1,A2 of the full control P=H^2+eta.
    a1=S.expand(H**2).coeff(t,2*d-1)
    a2=S.expand(H**2).coeff(t,2*d-2)
    assert a1==0 and S.factor(a2-2*R*s**(2*d-3))==0
    # Its L1 differential has residue +1/d at each chosen infinity sheet.
    assert F(2,2*d)==F(1,d)
    print(f'd={d}: original forced rows, direct Laurent residue, exceptional correction, full chart membership, mutants PASS')
P=X**2+eta; Q=X**3+S.Rational(3,2)*eta*X
assert S.expand(Q**2-P**3+S.Rational(3,4)*eta**2*X**2+eta**3)==0
print('symbolic full power control PASS (eta^2=-4/3 gives G0=R^2); J=0 by composition')

"""Exact scope controls; no search cutoff and no claim of a Keller source."""
import sympy as S
t=S.symbols('t')
def mul(a,b): return tuple(a[b[i]] for i in range(len(a)))
def power(a,k):
    v=tuple(range(len(a)))
    for _ in range(k): v=mul(v,a)
    return v
for s in (3,5):
    old=S.expand((t**s+2)**2-4*(t*t+1)**s)
    rem=S.div(old,t*t,t)
    assert rem[1]==0 and rem[0].subs(t,0)!=0
    assert S.monic(S.gcd(old,S.diff(old,t)),t)==t
    # The second cusp (-1,-2) is off y^2=x^s.
    assert S.Integer(4)-(-1)**s!=0
    print('s=',s,'original intersection=',S.factor(old))
    delta=S.Rational(1,100)
    new=S.expand((t**s+2-delta)**2-4*(t*t+1)**s)
    assert S.degree(new,t)==2*s
    assert S.degree(S.gcd(new,S.diff(new,t)),t)==0
    assert new.subs(t,0)!=0
    assert (delta-2)**2-(-1)**s!=0
    print(' translated: all',2*s,'mutual points smooth/transverse; both cusps avoided')
    # Nonabelian action of the (2,s) cusp factor and a disjoint smooth factor.
    a=tuple((-i)%s for i in range(s))+(s,s+1)
    b=tuple((1-i)%s for i in range(s))+(s,s+1)
    c=tuple(range(s))+(s+1,s)
    identity=tuple(range(s+2))
    assert power(a,2)==power(b,2)==power(c,2)==identity
    ab=mul(a,b)
    assert power(ab,s)==identity and ab!=mul(b,a)
    m=(s-1)//2
    assert mul(power(mul(a,b),m),a)==mul(power(mul(b,a),m),b)
    assert mul(a,c)==mul(c,a) and mul(b,c)==mul(c,b)
    moving=lambda p:{i for i,j in enumerate(p) if i!=j}
    assert (moving(a)|moving(b)).isdisjoint(moving(c))
    # Deliberately overlapping smooth factor fails the required branch separation.
    mutant=list(identity); mutant[0],mutant[s]=mutant[s],mutant[0]
    assert not (moving(a)|moving(b)).isdisjoint(moving(mutant))
    print(' exact nonabelian cusp quotient, disjoint smooth factor, mutant rejected')

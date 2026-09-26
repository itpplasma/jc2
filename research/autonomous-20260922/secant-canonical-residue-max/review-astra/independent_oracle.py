#!/usr/bin/env python3
"""Independent elimination/residue oracle over Q(m,b); no root-weight formula."""
import sympy as S
x,y,t,s,m,b,u,v=S.symbols('x y t s m b u v')
def eq(a,b=0): assert S.cancel(a-b)==0,(a,b)
def residue_sum(num,den):
    # Finite-pole sum from the coefficient at infinity after Euclidean division.
    den=S.Poly(den,t,domain=S.QQ.frac_field(m,b))
    rem=S.Poly(num,t,domain=den.domain).rem(den)
    return S.cancel(rem.nth(den.degree()-1)/den.LC())
P=(x+y*y)**2+y; Q=-(x+y*y)
p=P.subs({x:t,y:t}); q=Q.subs({x:t,y:t})
f=S.cancel((p-p.subs(t,s))/(t-s)); g=S.cancel((q-q.subs(t,s))/(t-s))
# Explicit inverse, independent of the no-common-zero secant identity.
a,c=S.symbols('a c'); invy=a-c*c; invx=-c-invy*invy
eq(P.subs({x:invx,y:invy}),a); eq(Q.subs({x:invx,y:invy}),c)
dp=S.diff(p,t)
assert S.gcd(dp,S.diff(dp,t))==1
inv=S.invert(2*t+1,dp,t)
diagonal=residue_sum(inv,dp); eq(diagonal,-S.Rational(1,2))
# Pull back the original 2-form to t=1/u,s=(-1-u-v)/u.
tnew=1/u; snew=(-1-u-v)/u
jac=S.det(S.Matrix([[S.diff(tnew,u),S.diff(tnew,v)],[S.diff(snew,u),S.diff(snew,v)]]))
F=S.cancel(f.subs({t:tnew,s:snew})*u**3)
G=S.cancel(g.subs({t:tnew,s:snew})*u)
eq(G,v); eq(F.subs(v,0),u**3)
num=S.cancel(jac*u**4/(tnew-snew))
# f*h*g pullback = num/(F*G); eliminate F modulo G then take residues.
infinity=S.residue(S.cancel(num.subs(v,0)/u**3),u,0)
eq(infinity,S.Rational(1,2)); eq(diagonal+infinity)
print('automorphism inverse and original-form pullback: diagonal=-1/2, infinity=1/2')
for r in range(1,6):
    n=2*r
    pp=t*t; qq=m/2+b/(2*t)+t**(-n-1)
    ff=S.cancel((pp-pp.subs(t,s))/(t-s))
    gg=S.cancel((qq-qq.subs(t,s))/(t-s))
    # Change variables (t,s) -> (t,u=f), whose Jacobian is +1.
    eq(ff,t+s)
    branch=S.cancel(gg.subs(s,-t))
    # Ordered (f,g) becomes (u,branch(t)); eliminating u contributes a minus.
    reduced=S.cancel(-1/(2*t*branch))
    num,den=S.fraction(reduced)
    assert S.degree(den,t)==n
    assert S.gcd(S.Poly(den,t),S.Poly(S.diff(den,t),t)).degree()==0
    assert den.subs(t,0)!=0
    checked=0
    for i in range(n-1):
        for j in range(n-1-i):
            val=residue_sum(S.expand(num*t**i*(m*t+b)**j),den)
            if i+j<n-2: eq(val)
            else: eq(val,2*m**j/b**2)
            checked+=1
    # Removing 1/h is a changed-weight control: odd residues cancel for H=1.
    eq(residue_sum(2*t*num,den))
    first=residue_sum(num*t**(n-2),den)
    eq(first,2/b**2); assert first!=0
    if r==1: assert residue_sum(num,den)!=0
    else: eq(residue_sum(num,den))
    print(f'r={r}: direct elimination, {checked} mixed monomials, first surviving moment={first}')
print('PASS: independent original-form elimination and exact infinity-coefficient oracle')

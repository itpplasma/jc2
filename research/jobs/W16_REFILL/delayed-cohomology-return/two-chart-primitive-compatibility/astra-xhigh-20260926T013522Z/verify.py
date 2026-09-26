import sympy as sp
s,t,u,c,k=sp.symbols('s t u c k')

def jac(p,q,x=s,y=t):
    return sp.diff(p,x)*sp.diff(q,y)-sp.diff(p,y)*sp.diff(q,x)

def eq(a,b):
    assert sp.cancel(a-b)==0

def chart(f):
    return sp.factor(f.subs({s:1/u,t:u**3*c-u**2}, simultaneous=True))

# Positive inhomogeneous primitive-gluing example, in the full rings.
P=t
qs=s**3*t+s+t**2
qt=c+(u**3*c-u**2)**3
F=-(3*s**2*t+1)
eq(jac(P,qs),F)
eq(jac(chart(P),qt,c,u),u*chart(F))
eq(chart(qs)-qt,chart(t**2-t**3))
assert sp.Poly(chart(qs),u,c)
print('positive full-ring gluing and determinant transition: PASS')

# Exact forcing does not replace the missing local polynomial primitive.
P=s**3*t+s
qt=1/(2*s**2)
eq(jac(P,qt),1)
eq(chart(qt),u**2/2)
assert sp.denom(sp.cancel(qt))!=1
P=t
qs=-s
eq(jac(P,qs),1)
eq(chart(qs),-1/u)
print('chart-only and source-only exact-J controls: PASS')

# Unbounded-profile rational control. These samples check identities only.
for d in (4,5,7):
    R=s**(d+1)*(s-1)**(d-1)
    Z=R*t**d
    L=s*(s-1)*t
    P=Z**2
    Q=Z**3+1/(2*Z)-k*L/(2*Z**2)
    eq(jac(Z,L),-Z)
    eq(jac(P,Q),k)
    eq(chart(Z),(1-u)**(d-1)*(u*c-1)**d)
    eq(chart(L),(1-u)*(u*c-1))
    eq(Z/(Z-L**d),s)
    eq((Z-L**d)**2/(Z*L**(d-1)),t)
    W=sp.expand(Q**2-P**3)
    # Leading and first forced terms follow from the complete rational identity.
    eq(W, Z**2-k*Z*L+1/(4*Z**2)-k*L/(2*Z**3)+k**2*L**2/(4*Z**4))
    eq(sp.limit(W/t**(2*d),t,sp.oo),R**2)
    eq(sp.limit((W-R**2*t**(2*d))/t**(d+1),t,sp.oo),-k*R*s*(s-1))
    q1=sp.cancel(Q.subs(k,1))
    num,den=sp.fraction(q1)
    for x,a,m in ((t,0,2*d-1),(s,0,2*d+1),(s,1,2*d-3)):
        residue_lead=sp.cancel(q1*(x-a)**m).subs(x,a)
        assert residue_lead!=0 and not residue_lead.has(sp.zoo,sp.nan)
    bad=Z**3+1/(2*Z)-k*L/(2*Z)
    assert sp.cancel(jac(P,bad)-k)!=0
    print(f'd={d}: exact J, both embeddings, strict leading rows, endpoint poles, mutant rejection: PASS')
print('No universal theorem is inferred from these finite substitutions.')

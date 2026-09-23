import sympy as s
u,b,e,x,y,h=s.symbols('u b e x y h')
f=y*y-x*(x+1)**2
g=(y-e)**2-(x-b)*(x+1+b/2)**2
# Recover infinity coefficients from the equation, not the packet's expansion.
v=u**3
for k in range(4,8):
    a=s.Symbol('a')
    trial=v+a*u**k
    eq=(1-e*trial)**2*trial-(u-b*trial)*(u+(1+b/2)*trial)**2
    value=s.solve(s.expand(eq).coeff(u,k),a)[0]
    v+=value*u**k
print('infinity branch:',s.expand(v))
assert s.expand(v).coeff(u,6)==2*e
assert s.expand(s.expand(v).coeff(u,7)-5+b*(3*b+4)/4)==0
# Each exceptional singular fibre has every root at one point. Its entire
# four-generator geometric fibre basis therefore lies in the one local ball.
for bv,xv in [(-1,-1),(-2,0)]:
    gg=g.subs({b:bv,e:0})
    assert s.expand((f*gg).subs(x,xv))==y**4
    print('exception',bv,'fibre',xv,'equals y^4')
    for name,ff in [('C1',f),('C2',gg)]:
        local=s.Poly(s.expand(ff.subs(x,xv+h)),h,y)
        degree=min(sum(m) for m,c in local.terms())
        cone=sum(c*h**m[0]*y**m[1] for m,c in local.terms() if sum(m)==degree)
        print(name,'multiplicity',degree,'tangent cone',cone)
z=s.symbols('z')
A=b**3+b**2+4*z; B=b**3+2*b**2+8*z; T=(3*b+4)**3+108*z
for name,p,q in [('AB',A,B),('AT',A,T),('BT',B,T)]:
    print(name,s.factor(s.resultant(p,q,z)))
print('PASS')

"""Exact independent local-jet and global collision oracles (SymPy)."""
import sympy as S

t,u,z=S.symbols('t u z')
p=t**3+t**2
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
cs=S.symbols('c0:8')
h=sum(cs[i]*t**i for i in range(8))
q=S.integrate(h*S.diff(p,t),t)
constraints=[]
for a in [0,-S.Rational(2,3)]:
    pp=S.expand(p.subs(t,a+z)-p.subs(t,a))
    qq=S.expand(q.subs(t,a+z)-q.subs(t,a))
    A=S.symbols('A1:4')
    rem=S.expand(qq-sum(A[i-1]*pp**i for i in range(1,4)))
    even=S.solve([rem.coeff(z,j) for j in [2,4,6]],A)
    rem=S.expand(rem.subs(even))
    constraints += [rem.coeff(z,j) for j in [3,5]]
    specific=S.expand(rem.subs(dict(zip(cs,S.Poly(S.cancel(S.diff(Q,t)/S.diff(p,t)),t).all_coeffs()[::-1]))))
    assert all(specific.coeff(z,j)==0 for j in range(2,7))
    assert specific.coeff(z,7)==(384 if a==0 else -384)
    print('cusp',a,'first transverse odd coefficient',specific.coeff(z,7))
sol=S.linsolve(constraints,cs)
expected=(cs[0],0,cs[3],cs[3],cs[6]-49*cs[7]/27,2*cs[6]-14*cs[7]/5,cs[6],cs[7])
assert sol==S.FiniteSet(expected)
print('independent jet classification:',sol)

r=t*t-u*t+u*u+u
quot=S.div(S.expand(Q-Q.subs(t,u-t)),2*t-u,t)[0]
collision=S.factor(S.rem(quot,r,t))
expected_collision=-u**3*(3*u+2)*(3*u+4)**3*(6*u*u+8*u+3)
assert S.expand(collision-expected_collision)==0
print('global collision polynomial:',collision)
H=S.cancel(S.diff(Q,t)/S.diff(p,t))
slope=S.factor(S.rem(S.div(S.expand(H-H.subs(t,u-t)),2*t-u,t)[0],r,t))
node=(3*u+2)*(6*u*u+8*u+3)
assert S.gcd(node,S.diff(node,u))==1
assert S.gcd(node,u*(3*u+4))==1
assert S.gcd(node,slope)==1
# Distinct node abscissae, distinct from the two cusp abscissae, rule out triples.
x=S.symbols('x')
node_x=S.factor(S.resultant(node,x+u*(u+1)**2,u))
assert S.gcd(node_x,S.diff(node_x,x))==1
assert node_x.subs(x,0)!=0 and node_x.subs(x,S.Rational(4,27))!=0
print('slope-difference quotient:',slope)
print('node abscissa polynomial:',node_x)
# Deliberate mutation: a low-degree h perturbation destroys order-seven cusps.
assert any(S.simplify(e.subs(dict(zip(cs,[0,1,0,0,0,0,0,0]))))!=0 for e in constraints)
print('PASS: independent jet classification, both A6 germs, three transverse nodes, mutation')

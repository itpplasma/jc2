import sympy as S
t,u,z,a=S.symbols('t u z a');p=t**3+t**2
c=S.symbols('c0:12');q=sum(c[i]*t**i for i in range(12));r=t*t-u*t+u*u+u
def dd(q):return S.factor(S.rem(S.div(S.expand(q-q.subs(t,u-t)),2*t-u,t)[0],r,t))
d=dd(q);M,_=S.linear_eq_to_matrix(S.Poly(S.rem(d,u**3*(3*u+4)**3,u),u).all_coeffs(),c)
b=[sum(v[i]*t**i for i in range(12)) for v in M.nullspace()]
print('basis',b)
Q=486*t**10+360*t**9-1701*t**8-2556*t**7-980*t**6
R=S.expand(b[-1]*S.ilcm(*[x.q for x in S.Poly(b[-1],t).all_coeffs()]))
print('R=',R);N=S.factor(dd(R+a*Q)/(u**3*(3*u+4)**3));print('N=',N)
print('disc',S.factor(S.discriminant(N,u)))
print('ends',S.factor(N.subs(u,0)),S.factor(N.subs(u,-S.Rational(4,3))))
x=S.symbols('x');nx=S.factor(S.resultant(N,x+u*(u+1)**2,u));print('nx',nx);print('disc nx',S.factor(S.discriminant(nx,x)))
print('cusp collisions',S.factor(nx.subs(x,0)),S.factor(nx.subs(x,S.Rational(4,27))))

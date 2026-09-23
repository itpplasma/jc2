# Reviewer oracle 1 (sympy, full symbolic): F = Res_t(p-x, q-y) in Q[s,m,k,x,y];
# check EVERY monomial x^a y^b s^c m^d k^e has weight 4a+6b+c+2d+3e = 24 (exact, no sampling).
# Family re-derived from bb6 s.1 primitives (p' and q' as stated), not copied from grading.py.
import sympy as sp
t,s,m,k,x,y=sp.symbols('t s m k x y')
pp=4*(t**2-s*t+m)*(t+s)
qp=(t**2-s*t+m)*(6*t**3+6*s*t**2+(6*s**2-6*m)*t+k)
p=sp.integrate(sp.expand(pp),t); q=sp.integrate(sp.expand(qp),t)   # p(0)=q(0)=0
print("p =",sp.expand(p)); print("q =",sp.expand(q))
F=sp.resultant(sp.Poly(p-x,t),sp.Poly(q-y,t))
F=sp.Poly(sp.expand(F),x,y,s,m,k)
w=set(4*a+6*b+c+2*d+3*e for (a,b,c,d,e) in F.monoms())
print("nterms",len(F.monoms()),"deg_x",F.degree(x),"deg_y",F.degree(y),"weights",w)
# restriction to id-12 and s=1 base point cA: F nonzero
l=sp.symbols('l')
G=F.as_expr()
chk=sp.expand(G.subs({s:l*s,m:l**2*m,k:l**3*k,x:l**4*x,y:l**6*y},simultaneous=True)-l**24*G)
print("F(l.a)(l^4x,l^6y) - l^24 F(a)(x,y) == 0:",chk==0)

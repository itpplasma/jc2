import sympy as s

x, y, t, w, z = s.symbols('x y t w z')
G = x*(1-x**3*y**2)
P, Q = G**2-y, G**3+G-s.Rational(3, 2)*x*y
def jac(A, B, u, v):
    return s.diff(A,u)*s.diff(B,v)-s.diff(A,v)*s.diff(B,u)
J = s.expand(jac(P,Q,x,y))
expected = 1-12*x**11*y**6+21*x**8*y**4-9*x**5*y**2-4*x**3*y**2-s.Rational(3,2)*y
assert s.expand(J-expected) == 0
assert J.subs(y,0) == 1
assert J != 1
xx, yy = (1+t**2*w)/t**2, t**3/(1+t**2*w)
gm = s.factor(G.subs({x:xx,y:yy}))
assert gm == -w*(t**2*w+1)
assert s.factor(jac(xx,yy,t,w)+t**2/(1+t**2*w)) == 0
pm, qm = [s.factor(H.subs({x:xx,y:yy})) for H in (P,Q)]
assert s.limit(pm,t,0) == w**2
assert s.limit(qm,t,0) == -w**3-w
assert s.factor(jac(pm,qm,t,w)-J.subs({x:xx,y:yy})*jac(xx,yy,t,w)) == 0
xe, ye = (1+t*z)/t**2, t**3/(1+t*z)
assert s.limit(t**2*P.subs({x:xe,y:ye}),t,0) == z**2
assert s.limit(t**3*Q.subs({x:xe,y:ye}),t,0) == -z**3
print('PASS: original polynomial Jacobian, line restriction, exact E/M charts, poles and nodal restriction; global Keller identity deliberately fails.')

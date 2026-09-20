import sympy as sp
x,y,u,v,z = sp.symbols('x y u v z')

print("sympy", sp.__version__)

# Control 1: F_2 = (x, x*y**2 + y)  (non-Keller, quasi-finite, mu=2)
P,Q = x, x*y**2+y
print("C1 J =", sp.simplify(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)))
f = sp.Poly(u*y**2 + y - v, y)
print("C1 fibre poly in y:", f.as_expr(), " disc =", sp.factor(sp.discriminant(f)))
# integral element z = x*y : check z^2 + z - u*v = 0 on the graph
expr = (x*y)**2 + (x*y) - x*(x*y**2+y)
print("C1 z^2+z-u*v on graph =", sp.simplify(expr))
# Sigma = F^{-1}(S'), S' = {u=0} U {1+4uv=0}
pre = sp.factor((1 + 4*P*Q))
print("C1 preimage of 1+4uv :", pre)

# Control 2: F = (x, y**3 + x*y)  (non-Keller, finite, mu=3)
P2,Q2 = x, y**3+x*y
print("C2 J =", sp.expand(sp.diff(P2,x)*sp.diff(Q2,y)-sp.diff(P2,y)*sp.diff(Q2,x)))
g = sp.Poly(y**3 + u*y - v, y)
print("C2 disc =", sp.factor(sp.discriminant(g)))
for (uu,vv) in [(1,1),(-3,2),(0,0)]:
    r = sp.Poly(y**3+uu*y-vv, y).all_roots()
    print("   C2 fibre over",(uu,vv),"distinct roots:", len(set(r)))
# generic point of the discriminant curve 4u^3+27v^2=0: u=-3t^2, v=2t^3
t = sp.symbols('t')
h = sp.Poly(y**3 + (-3*t**2)*y - 2*t**3, y)
print("C2 fibre over cuspidal-cubic point:", sp.factor(h.as_expr()))

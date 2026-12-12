# B3 control: F=(x^2, y/(2x)) on X={x!=0}, Jacobian 1, two-to-one; check the packet's chord identities and the direction map
import sympy as sp
x,y,s,u = sp.symbols('x y s u')
P = x**2; Q = y/(2*x)
J = sp.simplify(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)); print("J =", J)
C = [sp.together((F.subs({x:x+s, y:y+u*s},simultaneous=True)-F)/s) for F in (P,Q)]
print("s=0 identity Q_y C_P - P_y C_Q =", sp.simplify(sp.cancel(sp.diff(Q,y)*C[0]-sp.diff(P,y)*C[1]).subs(s,0)))
Z = {s:-2*x, u:y/x}                      # second endpoint (-x,-y)
print("C_P, C_Q on Z:", [sp.simplify(c.subs(Z)) for c in C])
det = sp.Matrix([[sp.diff(c,v) for v in (s,u)] for c in C]).det()
print("det d(C_P,C_Q)/d(s,u) - 1/s on Z:", sp.simplify((det-1/s).subs(Z)))
print("direction u on Z = y/x, gradient:", [sp.diff(Z[u],v) for v in (x,y)])
# nonvertical chords of the polynomial automorphism (x+(y+x^2)^2, y+x^2): Z empty
P2 = x+(y+x**2)**2; Q2 = y+x**2
C2 = [sp.factor(sp.cancel((F.subs({x:x+s, y:y+u*s},simultaneous=True)-F)/s)) for F in (P2,Q2)]
G = sp.groebner([C2[0],C2[1],s*sp.Symbol('w')-1], x,y,s,u,sp.Symbol('w'), order='lex')
print("automorphism: chord ideal with s!=0 is the unit ideal:", list(G.exprs)==[1])

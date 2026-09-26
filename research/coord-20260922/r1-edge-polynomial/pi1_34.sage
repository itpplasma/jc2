# pi_1(C^2 \ S) for the (3,4) polynomial-curve strata x=t^3-3t, y=t^4+c t^2+e t
import sys
R.<x,y,t> = QQ[]
cases = {'C1_A1+2A2':(-2,0), 'C2_A1+A4':(6,-16), 'C3_2A1+A2':(0,-4), 'C4_A3+A2':(-3,-2)}
name = sys.argv[1]
c,e = cases[name]
I = R.ideal([x-(t^3-3*t), y-(t^4+c*t^2+e*t)])
f = I.elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
print(name, "f =", g)
sing = S.ideal([g, g.derivative(X), g.derivative(Y)]).variety(QQbar)
print("singular pts:", sing)
G = Curve(g).fundamental_group()
print(G)
print("abelian:", G.abelian_invariants(), "order of G/G' test via gap:", G.gap().AbelianInvariants())

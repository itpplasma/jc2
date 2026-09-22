R.<x,y,t> = QQ[]
I = R.ideal([x-(t^3-3*t), y-(t^4-2*t^2)])
f = I.elimination_ideal([t]).gens()[0]
print("f =", f)
S.<x,y> = QQ[]
g = S(f)
print("singular pts:", S.ideal([g, g.derivative(x), g.derivative(y)]).variety(QQbar))
C = Curve(g)
G = C.fundamental_group()
print(G)
print(G.gap())

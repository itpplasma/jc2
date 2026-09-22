import sys
a,b = [QQ(v) for v in sys.argv[1:3]]
c = -7-5*a-3*b
R.<x,y,t> = QQ[]
f = R.ideal([x-(t^3-3*t), y-(t^7+a*t^5+b*t^3+c*t)]).elimination_ideal([t]).gens()[0]
S.<x,y> = QQ[]; g = S(f)
sp = S.ideal([g, g.derivative(x), g.derivative(y)]).variety(QQbar)
G = Curve(g).fundamental_group()
print((a,b,c), "nsing", len(sp), "ngens", G.ngens(), "abelian?", G.gap().IsAbelian() if G.ngens()<=4 else "?", G.relations()[:6])

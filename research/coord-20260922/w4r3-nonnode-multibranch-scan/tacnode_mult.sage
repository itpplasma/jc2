R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
a = QQ(4394)/1029; b = QQ(213)/49; c = QQ(0)
Y0 = t^4 + a*t^3 + b*t^2 + c*t
f_ideal = R.ideal([x-X0, y-Y0]).elimination_ideal([t])
f = f_ideal.gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
p0 = QQ(286)/343
# shift
h = g(X+p0, Y)
h = h - h.subs(X=0,Y=0)
terms_by_deg = {}
for m,co in zip(h.monomials(), h.coefficients()):
    d = m.degree()
    terms_by_deg.setdefault(d,0)
    terms_by_deg[d]+=co*m
for d in sorted(terms_by_deg):
    print(d, terms_by_deg[d])

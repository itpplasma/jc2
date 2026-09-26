R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
a = QQ(4394)/1029; b = QQ(213)/49; c = QQ(0)
Y0 = t^4 + a*t^3 + b*t^2 + c*t
f_ideal = R.ideal([x-X0, y-Y0]).elimination_ideal([t])
f = f_ideal.gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
p0 = QQ(286)/343
q0 = QQ(92444)/352947
h = g(X+p0, Y+q0)
c0 = h.subs(X=0,Y=0)
print("value at point (should be 0):", c0)
h = h - c0
for d in range(0,5):
    part = sum(co*m for m,co in zip(h.monomials(), h.coefficients()) if m.degree()==d)
    print(d, part)

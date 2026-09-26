R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
Y0 = t^4 - 3*t^2 - 2*t
f_ideal = R.ideal([x-X0, y-Y0]).elimination_ideal([t])
f = f_ideal.gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X, y=Y))
print("f =", g)
print("deg =", g.degree())
# singular locus
J = g.jacobian_ideal()
Sing = S.ideal([g]) + J
print("singular points (variety over QQbar approx via factor):")
# find singular points by solving g=gx=gy=0
gx = g.derivative(X); gy = g.derivative(Y)
I = S.ideal([g,gx,gy])
print("Groebner basis of singular ideal:", I.groebner_basis())

R.<x,y,t> = QQ[]
X0 = t^3 - 3*t
a = QQ(4394)/1029; b = QQ(213)/49; c = QQ(0)
Y0 = t^4 + a*t^3 + b*t^2 + c*t
t1 = QQ(-2)/7; t2 = QQ(-11)/7
print("p(t1),p(t2):", X0(t=t1), X0(t=t2))
print("q(t1),q(t2):", Y0(t=t1), Y0(t=t2))
pp = X0.derivative(t); qp = Y0.derivative(t)
print("p'(t1),p'(t2):", pp(t=t1), pp(t=t2))
print("q'(t1),q'(t2):", qp(t=t1), qp(t=t2))
print("tangency check q'(t1)p'(t2)-q'(t2)p'(t1):", qp(t=t1)*pp(t=t2)-qp(t=t2)*pp(t=t1))
f_ideal = R.ideal([x-X0, y-Y0]).elimination_ideal([t])
f = f_ideal.gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
print("implicit curve degree:", g.degree())
gx = g.derivative(X); gy = g.derivative(Y)
I = S.ideal([g,gx,gy])
print("singular ideal groebner basis:", I.groebner_basis())
print("variety (numeric):")
V = I.variety(AA)
for pt in V:
    print(pt)

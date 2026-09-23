# Second-projection Lemma LC test: shear x -> x - lam*y, recompute the "bad locus"
# E'(a) analogous to bb5/bb6's E(a), for the (4,14) s=7 family, and check whether
# the 21 open bad values (roots of Q2,Q3,Q4, and a=28/3) are roots of E'(a).
R.<a,x,y,T,lam> = QQ[]
p = T^4 + 4*T
qa = T^7 - (3*a/10)*T^5 + a*T^3 + (70-6*a)*T
# original F(a,x,y) = Res_T(p(T)-x, qa(T)-y)
F0 = (p - x).resultant(qa - y, T)
print("F0 done, degree in y:", F0.degree(y))

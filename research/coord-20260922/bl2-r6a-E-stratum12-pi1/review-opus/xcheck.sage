# Cross-check reviewer's Groebner-path D on id-12 against the author's resultant-path D (step1) restricted.
D = load("D_id12.sobj"); Rx.<x> = QQ[]
for (s0,m0) in [(1,1),(2,-1)]:
    print((s0,m0), Rx([c.subs(s=s0,m=m0) for c in D.list()]).factor())
# author's route: F=Res_t(p-x,q-y) over Q[s,m,k], then substitute k and compare D
R.<s,m,k> = QQ[]; Rt.<t> = R[]
p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m-2*s^3+k/3)*t^3 + (3*s^2*m-3*m^2-s*k/2)*t^2 + m*k*t
S.<X,Y> = R[]; St.<tt> = S[]
F = (St(p)-X).resultant(St(q)-Y)
F12 = F.map_coefficients(lambda c: c.subs(k=6*s*(s^2+m)))
Dres = F12.polynomial(Y).discriminant()
Dmine = D.parent()(0)
T = D.parent(); B = T.base_ring()
Dres_T = T([B(Dres.coefficient({X:i}).subs(k=0)) if False else 0 for i in range(1)])
# compare coefficientwise in X
ok = all(B(R(Dres.polynomial(X)[i]).subs(k=0)) == D[i] for i in range(16))
print("reviewer D == author-route D on id-12:", ok)

"""Recover the exact degree-11 Q4 factor and inspect its embeddings."""
P.<a_,x_,y_,T_> = QQ[]
fac = load("Dfac.sobj")
f10 = [f for f,m in fac if m == 2][0]
A.<a> = QQ[]
Ax.<X> = A[]
coeffs = f10.polynomial(x_)
F10 = Ax([A(c.univariate_polynomial()) if c != 0 and c.degree() > 0
          else A(c.constant_coefficient()) for c in coeffs.list()])
E = F10.leading_coefficient() * F10.discriminant() * F10.resultant(Ax(X+3)) * F10.resultant(Ax(X^2-3*X+9))
rad = prod(g for g,m in E.factor())
q4 = [g for g,m in rad.factor() if g.degree() == 11][0].monic()
print("Q4 monic:", q4)
print("Q4 irreducible:", q4.is_irreducible())
print("Q4 real roots:", [r.n(30) for r,m in q4.roots(RR)])
print("factor degrees rad(E):", sorted(g.degree() for g,m in rad.factor()))
save({'q4':q4, 'F10':F10}, "Q4.sobj")

S.<t> = QQ[]
p = t^4 + t^2
q = t*(t^2-1)^2*(t^2-4)^2
Rxy.<X,Y> = PolynomialRing(QQ,2)
Rt.<t> = PolynomialRing(Rxy)
F = (t^4+t^2-X).resultant(t*(t^2-1)^2*(t^2-4)^2-Y)
print("implicit F degree:", F.degree())
I = Rxy.ideal([F, F.derivative(X), F.derivative(Y)])
PD = I.primary_decomposition()
print("num primary singular components:", len(PD))
total_delta = 0
for c in PD:
    cl = c.vector_space_dimension()
    print(" colength", cl, " elim-X:", c.elimination_ideal([Y]).gens())
    total_delta += cl
print("total delta (colength sum):", total_delta)
print("genus-0 budget (deg-1)(deg-2)/2:", (F.degree()-1)*(F.degree()-2)/2)

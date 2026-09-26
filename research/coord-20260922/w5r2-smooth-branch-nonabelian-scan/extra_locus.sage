Rab.<ta,tb> = PolynomialRing(QQ,2)
comp = Rab.ideal([ta^2+tb^2+1, tb^8 - 12*ta*tb^5 + 2*tb^6 - 12*ta*tb^3 + 57*tb^4 - 84*ta*tb + 56*tb^2 + 100])
print("vector space dim (num (ta,tb) with mult):", comp.vector_space_dimension())
# map to (X,Y) points to see how many distinct affine image points and multiplicities
S.<t> = QQ[]
p = t^4+t^2; q = t*(t^2-1)^2*(t^2-4)^2
Rxy.<X,Y> = PolynomialRing(QQ,2)
elimX = comp.elimination_ideal([tb])
print("elim ideal in ta,X-related? just check ta poly:", elimX.gens())

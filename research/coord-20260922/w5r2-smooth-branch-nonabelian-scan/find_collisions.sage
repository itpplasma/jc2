Rab.<ta,tb> = PolynomialRing(QQ,2)
p = ta^4+ta^2 - (tb^4+tb^2)
q = ta*(ta^2-1)^2*(ta^2-4)^2 - tb*(tb^2-1)^2*(tb^2-4)^2
# factor out the trivial diagonal ta=tb
Pd = p // (ta-tb) if (ta-tb).divides(p) else p
Qd = q // (ta-tb) if (ta-tb).divides(q) else q
print("p/(ta-tb) factors:", Pd.factor())
# resultant of p and q eliminating tb (after removing diagonal) gives collision locus in ta
I = Rab.ideal([p,q])
# remove diagonal component
J = I.saturation(Rab.ideal(ta-tb))[0]
print("gens of saturated ideal:", J.gens())
PD = J.primary_decomposition()
print("num components:", len(PD))
for c in PD:
    print(" dim", c.dimension(), " gens:", c.gens())

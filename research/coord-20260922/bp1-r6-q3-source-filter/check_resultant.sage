"""Independent fibre resultant check at the exact Q3 fibre coordinate."""
R.<a> = PolynomialRing(QQ)
Phi = 53217*a^6-3063960*a^5+73045600*a^4-922272000*a^3+6499200000*a^2-24217600000*a+37248000000
K.<alpha> = NumberField(Phi)
X = (-4629879*alpha^5+235964745*alpha^4-4752841200*alpha^3+47168152000*alpha^2-229946784000*alpha+439305600000)/89120000
V.<y> = PolynomialRing(K)
T.<t> = PolynomialRing(V)
p = t^4+4*t
q = t^14+14*t^11+70*t^8+140*t^5+70*t^2 - (3*alpha/10)*(t^10+10*t^7+30*t^4+20*t) + alpha*(t^6+6*t^3+6)+(70-6*alpha)*t^2
F = (p-X).resultant(q-y)
fac = F.factor()
assert F.degree()==4
assert sorted((f.degree(),m) for f,m in fac) == [(1,1),(1,3)]
assert (p-X).discriminant()!=0
print('direct resultant factor degrees/multiplicities:', sorted((f.degree(),m) for f,m in fac))
print('p-fibre discriminant nonzero: PASS')

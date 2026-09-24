R.<a> = PolynomialRing(QQ)
Phi = 53217*a^6-3063960*a^5+73045600*a^4-922272000*a^3+6499200000*a^2-24217600000*a+37248000000
K.<alpha> = NumberField(Phi)
X = (-4629879*alpha^5+235964745*alpha^4-4752841200*alpha^3+47168152000*alpha^2-229946784000*alpha+439305600000)/89120000
Rx.<x> = PolynomialRing(K)
C = x^3-(3*alpha/10)*x^2+alpha*x-6*alpha+60
D = 2*x^2-(3*alpha/5)*x+2*alpha
r = C(X)/D(X)
T.<t> = PolynomialRing(K)
p = t^4+4*t
q = t^14+14*t^11+70*t^8+140*t^5+70*t^2 - (3*alpha/10)*(t^10+10*t^7+30*t^4+20*t) + alpha*(t^6+6*t^3+6)+(70-6*alpha)*t^2
assert r^4+4*r == X
G = (p-X)//(t-r)
assert (p-X)%(t-r) == 0 and G.discriminant()!=0
assert G.gcd(p.derivative()).degree() == 0
S.<s> = PolynomialRing(K)
U.<u> = PolynomialRing(S)
GU = U([S(c) for c in G.list()])
pu = U([S(c) for c in p.derivative().list()])
qu = U([S(c) for c in q.derivative().list()])
# The resultant is the cubic whose roots are the three branch slopes q'(u)/p'(u).
slopes = GU.resultant(qu-s*pu)
assert slopes.degree() == 3
assert slopes.discriminant() != 0
print('three branch slopes have a squarefree cubic: PASS')

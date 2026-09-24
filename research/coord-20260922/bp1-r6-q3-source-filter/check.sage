"""Exact Q3 triple-point certificate; Sage 10.9, no numerical embeddings."""
R.<a> = PolynomialRing(QQ)
Phi = 53217*a^6-3063960*a^5+73045600*a^4-922272000*a^3+6499200000*a^2-24217600000*a+37248000000
K.<alpha> = NumberField(Phi)
S.<x> = PolynomialRing(K)
T.<t> = PolynomialRing(S)
p = t^4+4*t
q = t^14+14*t^11+70*t^8+140*t^5+70*t^2 - (3*alpha/10)*(t^10+10*t^7+30*t^4+20*t) + alpha*(t^6+6*t^3+6)+(70-6*alpha)*t^2
v = q % (p-x)
A,B,C,D = [v[i] for i in range(4)]
H1 = B*D-C^2
H2 = C^4+4*C*D^3-x*D^4
g = H1.gcd(H2).monic()
assert g.degree() == 1
X = -g[0]
assert H1(X)==0 and H2(X)==0
assert D(X)!=0
r = C(X)/D(X)
assert r^4+4*r == X
Y = A(X)-D(X)*(r^3+4)
assert (q-Y) % (p-X) == D(X)*(t^3+r*t^2+r^2*t+r^3+4)
assert (p-X).discriminant()!=0
assert (p-X)(r)==0 and q(r)!=Y
triple = (p-X)//(t-r)
assert triple.degree()==3
assert triple.discriminant()!=0
assert (q-Y) % triple == 0
# For all unordered pairs of the three parameter roots, the tangent determinant
# is p'(u)q'(v)-p'(v)q'(u).  Eliminate v using the two other roots of triple.
U.<u> = PolynomialRing(K)
G = U([K(c) for c in triple.list()])
assert G.degree()==3
V.<z> = PolynomialRing(U)
pp = p.derivative(); qq = q.derivative()
pu = U([K(c) for c in pp.list()]); qu = U([K(c) for c in qq.list()])
pz = V([U(K(c)) for c in pp.list()]); qz = V([U(K(c)) for c in qq.list()])
Gz = V([U(K(c)) for c in G.list()])
W = (Gz-V(G))//(z-u)
Jz = pu*qz-pz*qu
res = W.resultant(Jz)
assert G.gcd(res).degree()==0
assert p.derivative().gcd(q.derivative()) == t^2-t+1
pu0 = U([K(c) for c in p.list()]); qu0 = U([K(c) for c in q.list()])
pv0 = V([U(K(c)) for c in p.list()]); qv0 = V([U(K(c)) for c in q.list()])
assert ((pv0-V(pu0))//(z-u)).resultant((qv0-V(qu0))//(z-u)) != 0
assert Phi.change_ring(GF(11)).is_irreducible()
# Deliberately move the parameter off Q3; the fibre equations must lose
# their common root rather than report a generic triple point.
Q.<w> = PolynomialRing(QQ)
a7,b7,c7,d7 = 6*w^2-QQ(9)/5*7*w+42, -4*w+QQ(6)/5*7, w^3-QQ(3)/10*7*w^2+7*w-42+60, 2*w^2-QQ(3)/5*7*w+14
assert (b7*d7-c7^2).gcd(c7^4+4*c7*d7^3-w*d7^4).degree()==0
print('Phi irreducible:', Phi.is_irreducible())
print('degrees A B C D:', [f.degree() for f in (A,B,C,D)])
for name, f in zip('ABCD', (A,B,C,D)):
    print(name+'='+str(f))
print('deg H1 H2, gcd:', H1.degree(), H2.degree(), g.degree())
print('X=', X)
print('D(X) nonzero, p discriminant nonzero, fourth value distinct: PASS')
print('three tangents pairwise distinct: PASS')
print('tangent resultant coprime to triple cubic: PASS')
print('normalization map birational by divided-difference resultant: PASS')
print('off-orbit a=7 negative control: PASS')

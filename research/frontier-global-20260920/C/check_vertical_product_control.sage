R = PolynomialRing(QQ, 't')
t = R.gen()
S = PolynomialRing(R, 'z')
z = S.gen()
f = z**4 - 2*z**2
ft = t**4 - 2*t**2
fpt = 4*t**3 - 4*t
base = f - ft - fpt*(z-t)
q, rem = base.quo_rem((z-t)**2)
assert rem == 0
H = R((12*t**2-4)*q.discriminant())
assert H.gcd(H.derivative()).degree() == 0
delta = QQ(1)/50
K = R((base+delta).discriminant())
assert K.degree() == 8
assert K.gcd(K.derivative()).degree() == 0
Kint = K*K.denominator()
Kint = Kint / gcd([ZZ(c) for c in Kint.list()])
print('ordinary H factorization:', H.factor())
print('mutual discriminant primitive polynomial:', Kint)
print('mutual discriminant degree:', K.degree(), 'gcd degree:', K.gcd(K.derivative()).degree())

U = matrix(ZZ, [[1, 1], [0, 1]])
V = matrix(ZZ, [[1, 0], [-1, 1]])
assert U*V*U == V*U*V
A = V*U*V.inverse()
B = U*V*U.inverse()
assert A*B != B*A
C = A*B*A.inverse()*B.inverse()
assert C != identity_matrix(ZZ, 2)
print('crossing half-twist matrix A:', list(A))
print('crossing half-twist matrix B:', list(B))
print('commutator matrix:', list(C))

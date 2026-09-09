import sympy as s

A, D, B, C = s.symbols('A D B C')
alpha, beta, gamma = s.symbols('alpha beta gamma')
Z = (A, D, B, C)
U = A + D**2
V = D + U**3
P, Q = U + V**2, V
J = s.Matrix([P, Q]).jacobian((A, D))
assert s.expand(J.det()) == 1

# Existing full-seven HB control: independent four- and three-dimensional
# varying mixed/base blocks of its doubled Hessian.
Jvar = J-J.subs({A: 0, D: 0})
JM = s.Matrix([[s.Poly(s.expand(p), A, D).coeff_monomial(mon)
                for mon in [(0, 1), (0, 4), (0, 5), (0, 10)]] for p in Jvar])
HM = s.Matrix([[s.Poly(s.expand(p), A, D).coeff_monomial(mon)
                for mon in [(0, 0), (0, 3), (0, 4)]]
               for p in [s.diff(P, A, 2), s.diff(P, A, D), s.diff(P, D, 2)]])
assert JM.det() == -432
assert HM.det() == 1440

f0 = B*P+C*Q
g = (B**2*s.diff(Q, A)+C**2*s.diff(P, D))/2
g += alpha*B**2/2+beta*B*C+gamma*C**2/2
H = s.hessian(f0, Z)
K = s.hessian(g, Z)
assert s.expand(s.diff(g, B, 2)-s.diff(Q, A)-alpha) == 0
assert s.diff(g, B, C) == beta
assert s.expand(s.diff(g, C, 2)-s.diff(P, D)-gamma) == 0

# Independent determinant oracle: multilinearity, with no inverse-matrix
# trace formula in this computation. Differentiate before restricting D=C=0.
H0 = H.subs({D: 0, C: 0})
K0 = K.subs({D: 0, C: 0})
variation = 0
for column in range(4):
    M = H0.copy()
    M[:, column] = K0[:, column]
    variation += M.det()
variation = s.expand(variation)
coeff = s.Poly(variation, B).coeff_monomial(B)

m11 = 108*A**9+30*A**4
m12 = -216*A**12-96*A**7-6*A**2
m22 = 432*A**15+264*A**10+36*A**5+4
expected = 12*A-(3*A**2+alpha)*m11-2*beta*m12-(2*A**3+gamma)*m22
assert s.expand(coeff-expected) == 0
assert s.Poly(coeff, A).coeff_monomial(A**18) == -864
assert s.Poly(coeff, A).degree() == 18
print('PASS: 9 exact assertions; universal free BP1+CQ1+R1 directions are handled by the written block-determinant proof.')
print('mixed/base rank minors:', JM.det(), HM.det())
print('[t B A^18 D^0 C^0] det(Hess(f0+t g)) = -864, independent of alpha,beta,gamma')

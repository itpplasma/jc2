# Independent SageMath replay of the main separated construction.
# It shares no code with independent_oracle.py or the author packet.
R.<c,u> = PolynomialRing(QQ)
F = lambda Z: Z^3 + 2*Z
g = u^2 + 3*u + 1
h = u + 1
Z = h*c + u^2
A = F(Z) + g
# L(T)=T+1 and integral_0^Z L(A-F(s)) ds.
Phi = (A + 1)*Z - Z^4/4 - Z^2
B = A^2 - A + Phi
rho = -h * g.derivative(u) * (g + 1)
J = A.derivative(c)*B.derivative(u) - A.derivative(u)*B.derivative(c)
assert J == rho
assert Phi == B - (A^2 - A)
# The leading coefficient in Z is -1/4, hence the relation is monic after
# division by a nonzero constant, exactly as in (2.5).
S.<zz> = PolynomialRing(R)
rel = ((A + 1)*zz - zz^4/4 - zz^2) - (B - (A^2 - A))
assert rel.leading_coefficient() == -1/4
assert (rel / (-1/4)).leading_coefficient() == 1
print("PASS: independent Sage exact CI controls")

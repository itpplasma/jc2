R.<s,m,k> = QQ[]
Rx = PolynomialRing(R,'x')
x = Rx.gen()

lin = x + s^4 + 2*s^2*m
quad = x^2 + (s^4 - 6*s^2*m + 2*m^2)*x - 2*s^4*m^2 + 10*s^2*m^3 + m^4
lcf4 = 46656*s^6 + 93312*s^4*m + 46656*s^2*m^2 - 15552*s^3*k - 15552*s*m*k + 1296*k^2

# verify lcf4 == 1296*(6s^3+6sm-k)^2
id12 = 6*s^3 + 6*s*m - k
print("lcf4 == 1296*id12^2:", lcf4 == 1296*id12^2)

# The 13 E-factors (per bb8 table), up to scalar:
facs = {
 0: s,
 5: m,
 1: s^2-4*m,
 6: 2*s^2+m,
 12: id12,
}
# disc_x(quad), res(lin,quad) computed directly (still functions of s,m only)
disc_quad = quad.discriminant()
res_lin_quad = lin.resultant(quad)
facs['discquad'] = disc_quad
facs['reslinquad'] = res_lin_quad
print("disc_quad factor:", disc_quad.factor())
print("res_lin_quad factor:", res_lin_quad.factor())

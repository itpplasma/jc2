# Recompute exact.py's discriminant with Sage/Singular (not sympy), plus lc, and the (N)-degree for D of type (4,6), kappa_D=4.
R.<a,b,w1,w2> = QQ[]; S.<s> = R[]
h = (b + 2*s^3)^2 - (a + s^2)^3
print('deg', h.degree(), 'lc', h.leading_coefficient())
print('disc factor:', h.discriminant().factor())
for ee in [1, 3, 5]:
    hw = (2*s^6 + s^ee + w2)^2 - (s^4 + w1)^3
    print('ee', ee, 'deg h_w', hw.degree(), 'lc', hw.leading_coefficient())

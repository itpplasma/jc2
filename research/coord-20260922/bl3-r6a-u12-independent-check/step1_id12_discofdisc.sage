# Independent rederivation of the U12 bad locus via "discriminant of discriminant",
# NOT the reviewer's per-factor disc(quad)/disc(cub)/res(...) chain, and not the
# author's resultant chain either. Own order: substitute id-12 (k=6s(s^2+m)) BEFORE
# building F; work in a pure polynomial ring throughout (no fraction-field
# discriminant, which is what stalled a first attempt) using Sylvester-matrix
# resultants twice: once to get D=Res_y(F,F_y), once to get Res_x(D,D_x).

R.<t,s,m,x,y> = QQ[]
k = 6*s*(s^2+m)

p = t^4 + (2*m-2*s^2)*t^2 + 4*s*m*t
q = t^6 + (4*s*m - 2*s^3 + k/3)*t^3 + (3*s^2*m - 3*m^2 - s*k/2)*t^2 + m*k*t

pprime_check = 4*(t^2 - s*t + m)*(t+s)
qprime_check = (t^2 - s*t + m)*(6*t^3 + 6*s*t^2 + (6*s^2-6*m)*t + k)
assert (p.derivative(t) - pprime_check) == 0
assert (q.derivative(t) - qprime_check) == 0
print("p,q derivative check vs family.sage formulas: OK")

Fxy = (p - x).resultant(q - y, t)
lcy = Fxy.coefficient({y:4, t:0})
print("degrees: deg_y F =", Fxy.degree(y), " deg_x F =", Fxy.degree(x), " lc_y(F) const term check")

# Move to Bring = QQ[s,m,x], then Ry = Bring[y], pure polynomial (no fraction field).
Bring = PolynomialRing(QQ, ['s','m','x'])
s_, m_, x_ = Bring.gens()
Ry = PolynomialRing(Bring, 'y')
yy = Ry.gen()

Fy_dict = Fxy.polynomial(y).dict()  # {exponent: coeff in QQ[t,s,m,x]} -- but t should be gone
Fy_poly = Ry(0)
for e, c in Fy_dict.items():
    c_b = Bring(c)  # c should not depend on t
    Fy_poly += c_b * yy^e
print("Fy_poly (over Bring[y]) built, degree", Fy_poly.degree())

D1 = Fy_poly.resultant(Fy_poly.derivative())  # in Bring = QQ[s,m,x]; = const*disc_y(F)
D1 = Bring(D1)
print("D1 = Res_y(F,F_y) computed. deg_x D1 =", D1.degree(x_))
save(D1, 'D1_id12')

# Now the "discriminant of discriminant": treat D1 as poly in x over QQ[s,m], take
# its own resultant with its x-derivative. This single polynomial in (s,m) should
# vanish exactly where D1(s,m,x) (as a poly in x) has a repeated root OR its x-degree
# drops (both captured by the Sylvester-matrix resultant using the formal top degree).
Bsm = PolynomialRing(QQ, ['s', 'm'])
s2, m2 = Bsm.gens()
Rx = PolynomialRing(Bsm, 'x')
xx = Rx.gen()

D1x_dict = D1.polynomial(x_).dict()
D1x_poly = Rx(0)
for e, c in D1x_dict.items():
    D1x_poly += Bsm(c) * xx^e
print("D1x_poly degree in x:", D1x_poly.degree())

DDnaive = D1x_poly.resultant(D1x_poly.derivative())  # in Bsm = QQ[s,m]
print("Naive Res_x(D1,D1_x) =", DDnaive, " (expected identically 0: D1 has BUILT-IN")
print("repeated factors quad^3*cub^2 from the A2-cusp/node branch structure, for")
print("ALL (s,m), so its resultant with its own x-derivative vanishes identically.")
print("This is itself informative: naive disc-of-disc is degenerate by construction.")

# Own fix: strip the built-in multiplicity first via squarefree decomposition in x
# over the FIELD Frac(QQ[s,m]) (squarefree_decomposition needs a field base ring),
# THEN take Res_x(rad, rad_x) back over the polynomial ring. This isolates
# genuinely NEW coincidences (extra collisions beyond the generic A2/node pattern).
FracBsm = Bsm.fraction_field()
RxF = PolynomialRing(FracBsm, 'x')
D1xF = RxF(D1x_poly)
sfd = D1xF.squarefree_decomposition()
print("Squarefree decomposition of D1 (own route, in x over Frac(QQ[s,m])):")
radF = RxF(1)
for fac, e in sfd:
    print("  multiplicity", e, ": degree_x", fac.degree())
    radF = radF * fac

print("radical degree in x:", radF.degree())
DDf = radF.resultant(radF.derivative())  # in FracBsm
DD = Bsm(DDf.numerator())
print("Discriminant-of-discriminant of the RADICAL, DD computed, total degree", DD.degree())
save(DD, 'DD_own')
print("Factoring DD (own elimination route) ...")
Ffac = DD.factor()
print("Factorization of DD (own route):")
for fac, e in Ffac:
    print("  exponent", e, ":", fac)

# Extra check: does the leading (x^6) coefficient of the radical itself vanish on
# a locus NOT already in DD's factor list? (degree-drop of rad, separate from
# root-collision, in case Res_x(rad,rad') at fixed formal degree 6 misses it)
# recover leading coeff directly from radF (element of RxF over FracBsm)
lc_frac = radF.leading_coefficient()
lc_num = Bsm(lc_frac.numerator())
print("leading coefficient (x^6) of radical, as poly in (s,m):")
print(" ", lc_num.factor())

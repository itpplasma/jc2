import sys
R.<a,x,y,t> = QQ[]
p = t^4 + 4*t
Polw  = t^2
Polw3 = t^6 + 6*t^3 + 6
Polw5 = t^10 + 10*t^7 + 30*t^4 + 20*t
Polw7 = t^14 + 14*t^11 + 70*t^8 + 140*t^5 + 70*t^2
qa = Polw7 - (Rational(3)/10)*a*Polw5 + a*Polw3 + (70-6*a)*Polw
F0 = (p - x).resultant(qa - y, t)
lam = 3
coeffs_str = sys.argv[1]   # e.g. "1,-220/7,400" low->high? we'll pass as list literal
coeffs = [QQ(c) for c in coeffs_str.split(",")]
label = sys.argv[2]
Ra = QQ['A']
A = Ra.gen()
minpoly = sum(c*A^i for i,c in enumerate(coeffs))
K.<a0> = NumberField(minpoly)
RxyK.<xp,yv> = K[]
F0K = F0.change_ring(K)
aK, xK, yK, tK = F0K.parent().gens()
F0a = F0K.subs({aK:a0})
F0a = F0a.polynomial(xK) if False else F0a
# F0a now lives in K[x,y] effectively (a substituted); map into RxyK via x->xp+lam*yv, y->yv
Fp = RxyK(0)
for mono, coef in F0a.dict().items():
    ex, ey = mono[1], mono[2]
    Fp += coef * (xp+lam*yv)^ex * yv^ey

Dp = Fp.discriminant(yv)
deg = Dp.degree(xp)
lc = Dp.leading_coefficient()
print(label, "deg:", deg, "lc nonzero:", lc != 0)
if lc == 0:
    print(label, "DEGENERATE (leading coeff vanishes)")
else:
    g = gcd(Dp, Dp.derivative(xp))
    sqfree_deg = deg - g.degree()
    print(label, "sqfree(distinct-root) deg:", sqfree_deg)

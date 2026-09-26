R.<a,x,y,t> = QQ[]
p = t^4 + 4*t
Polw  = t^2
Polw3 = t^6 + 6*t^3 + 6
Polw5 = t^10 + 10*t^7 + 30*t^4 + 20*t
Polw7 = t^14 + 14*t^11 + 70*t^8 + 140*t^5 + 70*t^2
qa = Polw7 - (Rational(3)/10)*a*Polw5 + a*Polw3 + (70-6*a)*Polw
F0 = (p - x).resultant(qa - y, t)
# shear x -> xp + lam*y, evaluate at generic rational a=2, lam=3
Rxy.<xp,yv> = QQ[]
lam = 3
a0 = 2
F0a = F0.subs({a:a0})
Fp = F0a.subs({x: xp + lam*yv, y: yv})
Fp = Rxy(Fp)
Dp = Fp.discriminant(yv)
print("generic a=2: Dp degree xp:", Dp.degree(xp))
g = gcd(Dp, Dp.derivative(xp))
print("gcd degree (0 means squarefree):", g.degree())
print("leading coeff:", Dp.coefficients()[0] if False else Dp.leading_coefficient())

R.<a,x,y,t> = QQ[]
D0 = load("D0.sobj")
fac = D0.factor()
f10 = None
for f,e in fac:
    if f.degree(x) == 10:
        f10 = f
Ra = PolynomialRing(QQ,'a')
Rax = PolynomialRing(Ra,'x')
f10ax = Rax(f10)
lcx = f10ax.leading_coefficient()
discx = f10ax.discriminant()
Resx_fold = f10ax.resultant(Rax(x+3))
Resx_cusp = f10ax.resultant(Rax(x^2-3*x+9))
E = Ra(lcx)*Ra(discx)*Ra(Resx_fold)*Ra(Resx_cusp)
g = gcd(E, E.derivative())
Esf = E // g
Esf = Esf * Esf.leading_coefficient()^(-1)
print("E squarefree deg:", Esf.degree())
facs = Esf.factor()
for f,e in facs:
    print("deg", f.degree(), " poly:", f)
save(Esf,"E_sf.sobj")

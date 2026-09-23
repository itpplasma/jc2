R.<a,x,y,t> = QQ[]
D0 = load("D0.sobj")
fac = D0.factor()
f10 = None
for f,e in fac:
    if f.degree(x) == 10:
        f10 = f
print("f10 found, dega:", f10.degree(a))
Ra = PolynomialRing(QQ,'a')
Rax = PolynomialRing(Ra,'x')
f10ax = Rax(f10)
lcx = f10ax.leading_coefficient()
discx = f10ax.discriminant()
Resx_fold = f10ax.resultant(Rax(x+3))
Resx_cusp = f10ax.resultant(Rax(x^2-3*x+9))
print("lcx deg:", lcx.degree())
print("discx deg:", discx.degree())
print("Res fold deg:", Resx_fold.degree())
print("Res cusp deg:", Resx_cusp.degree())
E = lcx*discx*Resx_fold*Resx_cusp
E = Ra(E)
print("E raw deg:", E.degree())
Esf = E / gcd(E, E.derivative())
Esf = Esf / Esf.leading_coefficient()
print("E squarefree deg:", Esf.degree())
print(Esf.factor())
save(Esf,"E_sf.sobj")

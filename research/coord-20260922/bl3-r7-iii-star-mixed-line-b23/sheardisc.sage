# Generic-pattern device for the sheared projection X=x+eps*y on the line b=-2/3
import sys
eps = QQ(sys.argv[1])
R.<x,y,e> = QQ[]
X = x - eps*y
f1 = y^2 - X*(X+1)^2
f2 = (y-e)^2 - (X+2/3)^3
print("eps =", eps, " lc_y f1, f2:", f1.polynomial(y).leading_coefficient(), f2.polynomial(y).leading_coefficient())
D1 = f1.discriminant(y); D2 = f2.discriminant(y); M = f1.resultant(f2,y)
B = prod(p for p,_ in factor(D1*D2*M) if p.degree(x)>0)
Bx = B.polynomial(x)
print("deg_x squarefree bad poly:", Bx.degree(), " lc:", factor(Bx.leading_coefficient()))
dd = factor(Bx.discriminant())
print("disc_x (poly in e):", dd)
T.<t> = QQ[]
fac = [T(p.univariate_polynomial()) if p.degree()>0 else None for p,_ in dd]
fac = [q for q in fac if q is not None] + [T(t^3)]
print("factors in e:", fac)
print("27t^2-8 divides a factor?", any(q % (27*t^2-8) == 0 for q in fac))
print("27t^2+1 / 27t^2+2 divide a factor?", any(q % (27*t^2+1) == 0 for q in fac), any(q % (27*t^2+2) == 0 for q in fac))
print("values at e0=1 (all nonzero => generic):", [q(1) for q in fac])
print("values at e0=-5/2:", [q(-5/2) for q in fac])

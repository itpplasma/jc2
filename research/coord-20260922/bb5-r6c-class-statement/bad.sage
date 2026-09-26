# Bad set E: lc_x(f10), disc_x(f10), Res_x(f10, x+3), Res_x(f10, x^2-3x+9), in QQ[a].
import time; t0=time.time()
P.<a_,x_,y_,T_> = QQ[]
fac = load("Dfac.sobj")
print("unit:", fac.unit())
f10 = [f for f,m in fac if m==2][0]
g1  = [f for f,m in fac if m==1][0]; g2=[f for f,m in fac if m==3][0]
print("fold factor", g1, "  cusp factor", g2)
A.<a> = QQ[]
Ax.<X> = A[]
# convert f10 in (a_,x_) to A[X]
coeffs = f10.polynomial(x_)
F10 = Ax([A(c.univariate_polynomial()) if c!=0 and c.degree()>0 else A(c.constant_coefficient()) for c in coeffs.list()])
print("deg_X f10:", F10.degree(), "  lc:", F10.leading_coefficient().factor())
dsc = F10.discriminant()
print("disc_X f10 factored:", dsc.factor())
r1 = F10.resultant(Ax(X+3)); r2 = F10.resultant(Ax(X^2-3*X+9))
print("Res(f10,x+3):", r1.factor())
print("Res(f10,x^2-3x+9):", r2.factor())
save({'F10':F10,'dsc':dsc,'r1':r1,'r2':r2}, "bad.sobj")
print("time %.1f"%(time.time()-t0))

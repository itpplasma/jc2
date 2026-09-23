from sage.schemes.curves.zariski_vankampen import braid_monodromy
Rxy.<x,y> = QQ[]
Rfull.<T> = Rxy[]
p = T**3-3*T
q = T**4-2*T**2
res = (y-q).resultant(p-x)
print("res:", res)
f2 = Rxy(res)
print("f2 in Rxy:", f2, f2.parent())
bm = braid_monodromy(f2)
print("num braids:", len(bm[0]), "strands:", bm[3])
for i,b in enumerate(bm[0]):
    print(i, b)
Dx = f2.resultant(f2.derivative(y), y)
print("disc roots:", Dx.univariate_polynomial().roots(ring=CC, multiplicities=False))

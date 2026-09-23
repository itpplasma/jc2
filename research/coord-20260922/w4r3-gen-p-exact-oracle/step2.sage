from sage.schemes.curves.zariski_vankampen import braid_monodromy
Rxy.<x,y> = QQ[]
Rfull.<T> = Rxy[]
p = T**3-3*T
q = T**4-2*T**2
res = (y-q).resultant(p-x)
f2 = Rxy(res)
bm = braid_monodromy(f2)
for i,b in enumerate(bm[0]):
    print(i, b.Tietze())

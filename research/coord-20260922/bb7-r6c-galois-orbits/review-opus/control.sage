# Negative control for the reviewer pipeline: C = cusp u (other cusp), pi_1 surjects onto B_3 (nonabelian).
import pickle
R.<x,y>=QQ[]; F=(y^2-x^3)*((y-3)^2-(x-2)^3+x)
Fy=F.polynomial(y); D=Fy.discriminant(); Ux.<u>=QQ[]; D=Ux(D.list())
pts=[]
for g,e in D.squarefree_decomposition():
    for r,m in g.roots(CC): pts.append((complex(r),e))
cof=[[complex(c) for c in Ux(Fy[k].list()).list()] or [0j] for k in range(5)]
pickle.dump((pts,cof),open("ctrl.pkl","wb")); print(len(pts),"points", [e for _,e in pts])

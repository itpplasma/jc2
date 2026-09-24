from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
from pathlib import Path
out=Path('research/coord-20260924/r6-i2-carrier')
R.<v,x,y,t> = QQ[]
p=t^4-2*t^2
q=t^6-3*t^4+3*t^2+v*(t^3-3*t)
F=(p-x).resultant(q-y,t)
D=F.discriminant(y)
print('F=',F,flush=True)
print('D=',D.factor(),flush=True)
S.<v,x>=QQ[]
fac=[(S(f),m) for f,m in D.factor()]
N=prod(f for f,m in fac if f.degree(x)>0)
print('reduced discriminant=',N,flush=True)
print('bad parameter resultant=',N.discriminant(x).factor(),flush=True)
print('leading=',N.coefficient({x:N.degree(x)}).factor(),flush=True)
A.<x,y>=QQ[]
Fa=A(F(v=1,t=0))
bm=braid_monodromy(Fa)[0]
save(bm,str(out/'bm.sobj'))
print('braids=',[list(b.Tietze()) for b in bm],flush=True)
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
print('group=',G,flush=True)
print('abelian=',G.abelian_invariants(),flush=True)

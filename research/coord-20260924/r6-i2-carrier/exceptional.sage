from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
import sys
v2=QQ(sys.argv[1])^2 if sys.argv[1]!='sqrt2' else QQ(2)
R.<v,x,y,t>=QQ[]
p=t^4-2*t^2
q=t^6-3*t^4+3*t^2+v*(t^3-3*t)
F=(p-x).resultant(q-y,t)
A.<x,y>=QQ[]
F=A(sum(c*v2^(m.degree(v)//2)*x^m.degree(R.gen(1))*y^m.degree(R.gen(2)) for c,m in F))
bm=braid_monodromy(F)[0]
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
print('parameter squared',v2,'group',G,'abelian',G.abelian_invariants(),flush=True)
save(bm,'research/coord-20260924/r6-i2-carrier/bm-'+sys.argv[1]+'.sobj')

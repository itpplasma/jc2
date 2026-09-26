from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y,t>=QQ[]
p=t^4-2*t^2
q=t^6-3*t^4+3*t^2+t^3-3*t
F=(p-x).resultant(q-y,t)
A.<x,y>=QQ[]
F=A(F)
G=fundamental_group_from_braid_mon(braid_monodromy(F(y,x))[0],projective=False).simplified()
print('second projection group=',G,flush=True)
print('abelian=',G.abelian_invariants(),flush=True)
for name,f in [('smooth parabola',y^2-x),('cusp',y^2-x^3),('node',y^2-x^2)]:
    H=fundamental_group_from_braid_mon(braid_monodromy(f)[0],projective=False).simplified()
    print(name,H,'abelian=',H.abelian_invariants(),flush=True)

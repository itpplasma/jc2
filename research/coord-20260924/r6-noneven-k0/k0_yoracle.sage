from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
A.<x,y>=QQ[]
F=load('research/coord-20260924/r6-noneven-k0/F-anchor.sobj')
Fa=A(F)
bm=braid_monodromy(Fa(y,x))[0]
save(bm,'research/coord-20260924/r6-noneven-k0/bm-y-anchor.sobj')
print('y-projection braids:',[list(b.Tietze()) for b in bm])
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
print('y affine full group:',G,'abelian:',G.abelian_invariants())

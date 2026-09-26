from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
from pathlib import Path
out=Path('research/coord-20260924/r6-next-i2-carrier')
K.<h,v,x>=PolynomialRing(QQ)
L=K.fraction_field()
R.<t>=PolynomialRing(L)
p=t^4-4*h*t^3/3-2*t^2+4*h*t-x
q=t^6-2*h*t^5+(-3+2*h^2/3)*t^4+(v+10*h/3)*t^3+(3-4*h^2/3)*t^2-3*v*t
def tr(f): return sum((f*t^i % p)[i] for i in range(4))
D=matrix(L,4,4,lambda i,j:tr(q^(i+j))).det()
saved=load(str(out/'D.sobj'))
phi=saved.parent().hom([h,v,x,L(0),L(0)],L)
assert D==phi(saved)
assert D!=phi(saved)+1
print('independent generic trace discriminant matches; mutated identity rejected',flush=True)
A.<x,y>=QQ[]
F=load(str(out/'F.sobj'))
Fa=A(F(h=1/2,v=1,t=0))
G=fundamental_group_from_braid_mon(braid_monodromy(Fa(y,x))[0],projective=False).simplified()
print('independent degree-six projection:',G,'abelian',G.abelian_invariants(),flush=True)
for name,f in [('smooth parabola',y^2-x),('cusp',y^2-x^3),('node',y^2-x^2)]:
    H=fundamental_group_from_braid_mon(braid_monodromy(f)[0],projective=False).simplified()
    print(name,H,'abelian',H.abelian_invariants(),flush=True)

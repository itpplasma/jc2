from sage.schemes.curves.zariski_vankampen import braid_monodromy,fundamental_group_from_braid_mon
from pathlib import Path
out=Path('research/coord-20260924/mixed-trigonal-union')
R.<x,y>=QQ[]
f=y^3-x^4
g=(y-2)^3-(x-1)^5
R=f.resultant(g,y)
assert R.degree(x)==15 and R.gcd(R.derivative(x))==1
assert f(x=1,y=2)!=0 and g(x=0,y=0)!=0
F=f*g
print('discriminant:',F.discriminant(y).factor(),flush=True)
bm=braid_monodromy(F)[0]
save(bm,str(out/'bm-cones.sobj'))
print('braid count:',len(bm),flush=True)
G=fundamental_group_from_braid_mon(bm,projective=False)
save(G,str(out/'G-cones.sobj'))
print('raw group:',G,flush=True)
print('simplified:',G.simplified(),flush=True)

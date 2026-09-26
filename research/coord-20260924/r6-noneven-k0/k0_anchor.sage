from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
from pathlib import Path
R.<h,v,x,y,t>=QQ[]
p=t^4-4*h*t^3/3-2*t^2+4*h*t
q=t^6-2*h*t^5+(-3+2*h^2/3)*t^4+(v+10*h/3)*t^3+(3-4*h^2/3)*t^2-3*v*t
h0=QQ(1)/2
v0=QQ(127)/54
p0=p(h=h0)
q0=q(h=h0,v=v0)
r=q0^2-p0^3
print('h,v:',h0,v0)
print('p:',p0)
print('q:',q0)
print('q^2-p^3 degree, leading coefficient:',r.degree(t),r.leading_coefficient())
print('q^2-p^3 factorization:',r.factor())
print('p critical values +/-1,h:',[p0(t=a) for a in [-1,1,h0]])
print('q prime gcd:',p0.derivative(t).gcd(q0.derivative(t)).factor())
Aminus=(8*h^3+60*h^2+66*h+9*v+36)(h=h0,v=v0)
Aplus=(8*h^3-60*h^2+66*h+9*v-36)(h=h0,v=v0)
B=(-4*h^3-18*h+9*v)(h=h0,v=v0)
K=(-4*h^3-126*h+27*v)(h=h0,v=v0)
print('K,B,Aminus,Aplus:',K,B,Aminus,Aplus)
F=(p0-x).resultant(q0-y,t)
print('resultant degrees x,y:',F.degree(x),F.degree(y))
D=F.discriminant(y)
print('disc degree x, leading coefficient:',D.degree(x),D.leading_coefficient())
print('disc factorization:',D.factor())
fac=list(D.factor())
N=prod(f for f,m in fac)
print('reduced discrim degree, squarefree:',N.degree(x),N.gcd(N.derivative(x))==1)
print('reduced discrim factorization:',N.factor())
Path('research/coord-20260924/r6-noneven-k0').mkdir(exist_ok=True)
save(F,'research/coord-20260924/r6-noneven-k0/F-anchor.sobj')
save(D,'research/coord-20260924/r6-noneven-k0/D-anchor.sobj')
A.<x,y>=QQ[]
Fa=A(F)
bm=braid_monodromy(Fa)[0]
save(bm,'research/coord-20260924/r6-noneven-k0/bm-x-anchor.sobj')
print('x braids:',[list(b.Tietze()) for b in bm])
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
print('x affine full group:',G,'abelian:',G.abelian_invariants())

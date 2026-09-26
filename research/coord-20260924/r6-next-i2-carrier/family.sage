from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
from pathlib import Path
out=Path('research/coord-20260924/r6-next-i2-carrier')
R.<h,v,x,y,t>=QQ[]
p=t^4-4*h*t^3/3-2*t^2+4*h*t
q=t^6-2*h*t^5+(-3+2*h^2/3)*t^4+(v+10*h/3)*t^3+(3-4*h^2/3)*t^2-3*v*t
assert p.derivative(t)==4*(t^2-1)*(t-h)
assert q.derivative(t)==6*(t^2-1)*(t^3-5*h*t^2/3+(-1+4*h^2/9)*t+v/2)
print('critical p values:',[p(t=a) for a in [-1,1,h]],flush=True)
print('cusp determinants:',[(p.derivative(t,2)*q.derivative(t,3)-p.derivative(t,3)*q.derivative(t,2))(t=a).factor() for a in [-1,1]],flush=True)
print('fold qprime:',q.derivative(t)(t=h).factor(),flush=True)
print('infinity:',(q^2-p^3).degree(t),flush=True)
F=(p-x).resultant(q-y,t)
save(F,str(out/'F.sobj'))
D=F.discriminant(y)
fac=list(D.factor())
H=[f for f,m in fac if m==2][0]
save(H,str(out/'H.sobj'))
N=(-8*h+3*x+3)*(8*h+3*x+3)*(h^4-6*h^2+3*x)*H
save(N,str(out/'N.sobj'))
print('disc factor degrees/multiplicities:',[(f.degree(x),m) for f,m in fac],flush=True)
print('node leading coefficient:',H.coefficient({x:4}).factor(),flush=True)
print('degree-nine infinity coefficient:',(q^2-p^3).coefficient({t:9}).factor(),flush=True)
Ha=H(h=1/2,v=1)
Na=N(h=1/2,v=1)
print('anchor node polynomial:',Ha,flush=True)
print('anchor reduced discriminant squarefree:',Na.gcd(Na.derivative(x))==1,flush=True)
assert Na.gcd(Na.derivative(x))==1
save(D,str(out/'D.sobj'))
A.<x,y>=QQ[]
Fa=A(F(h=1/2,v=1,t=0))
bm=braid_monodromy(Fa)[0]
save(bm,str(out/'bm-anchor.sobj'))
print('anchor braids:',[list(b.Tietze()) for b in bm],flush=True)
G=fundamental_group_from_braid_mon(bm,projective=False).simplified()
print('anchor group:',G,'abelian',G.abelian_invariants(),flush=True)

#!/usr/bin/env python3
"""Automatic top-weight table for the full (3,n) Jacobian identity, n=4 and n=5, ring arithmetic.
At each weight (a,b) (in the order of m3-weighted-collapse-and-pole-endgame.md section 3), take the
top-weight coefficient equations of J(F,G)+kappa(r+w) after the accumulated zero substitutions;
if the top equation is a constant times a power of one coefficient, that coefficient is forced to
zero; otherwise stop at that weight and print the equation (a Lemma T step is needed)."""
import sys, time, sympy as S
from sympy.polys.rings import ring
n=int(sys.argv[1]) if len(sys.argv)>1 else 4
names='r w a b d e f g h '+' '.join(f'w{i}' for i in range(5))+' '+' '.join(f'y{i}' for i in range(6))+' '+' '.join(f'u{i}' for i in range(8))+' '+' '.join(f'z{i}' for i in range(9))+' '+' '.join(f'x{i}' for i in range(10))+' '+' '.join(f'v{i}' for i in range(12))+' lambda4 lambda2 lambda1 kappa'
R,*gens=ring(names,S.QQ); G=dict(zip(names.split(),gens)); rr,ww=G['r'],G['w']
Q=lambda p,q: R(S.Rational(p,q))
c=lambda nm:G[nm]; poly=lambda pre,N:sum((c(pre+str(i))*rr**i for i in range(N+1)),R.zero)
a,b,d,e,f,g,h=[c(x) for x in 'a b d e f g h'.split()]
A2=a*rr-1; A1=b*rr**2+d*rr+a; A0=e*rr**3+f*rr**2+g*rr+h
A=-rr*ww**3+A2*ww**2+A1*ww+A0
W,Y,U,Z,X,V=poly('w',4),poly('y',5),poly('u',7),poly('z',8),poly('x',9),poly('v',11)
K=rr*Y-A2*W; L=rr*X-A2*Z
B=rr*W*ww**2+K*ww+U; C=rr*Z*ww**2+L*ww+V
F=A**3+A*B+C
Qq=-rr*W*Z*ww-W*L-Z*K-A2*W*Z; Rr=rr*W**3
P4=A**4+Q(4,3)*(A*A*B+A*C)+Q(2,9)*B*B+Q(4,9)*Qq-Q(4,81)*Rr
P2=A*A+Q(2,3)*B
def wcoeff(p,j):  # coefficient of w^j
    return R({tuple([m[0],0]+list(m[2:])):co for m,co in p.terms() if m[1]==j})
if n==4:
    Gp=P4+c('lambda2')*P2+c('lambda1')*A
else:
    qbb=-rr*W*W*ww-2*W*K-A2*W*W
    sig=B*B-A*qbb; ee=wcoeff(sig,2); assert all(m[0]>=1 for m,_ in ee.terms()); ee=R({tuple([m[0]-1]+list(m[1:])):co for m,co in ee.terms()})
    q3=B*qbb-rr*W*ee*ww-W*wcoeff(sig,1)-(K+A2*W)*ee
    qcc=-rr*Z*Z*ww-2*Z*L-A2*Z*Z
    P5=A**5+Q(5,3)*(A**3*B+A*A*C)+Q(5,9)*A*B*B+Q(10,9)*B*C+Q(5,9)*qcc-Q(5,81)*q3-Q(5,27)*rr*W*W*Z
    Gp=P5+c('lambda4')*P4+c('lambda1')*A
t0=time.time()
J=F.diff(rr)*Gp.diff(ww)-F.diff(ww)*Gp.diff(rr)+c('kappa')*(rr+ww)
eqs={}
for mon,co in J.terms():
    eqs.setdefault((mon[0],mon[1]),{})[tuple([0,0]+list(mon[2:]))]=co
eqs={k:R(v) for k,v in eqs.items()}
print(f'n={n}: J has {len(J)} terms, {len(eqs)} coefficient equations ({round(time.time()-t0,1)} s)',flush=True)
zeros=[]
def subst(p): return p.compose([(G[z],R(0)) for z in zeros]) if zeros else p
weights=[(9,8),(8,7),(7,6),(6,5),(5,4),(9,7),(4,3),(7,5),(3,2),(8,5),(5,3),(7,4),(9,5),(2,1),(9,4),(7,3),(5,2),(8,3),(3,1),(4,1),(5,1),(6,1),(7,1),(1,0)]
for (aw,bw) in weights:
    while True:
        byw={}
        for (i,j),p in eqs.items():
            ps=subst(p)
            if ps: byw.setdefault(aw*i+bw*j,[]).append(((i,j),ps))
        if not byw: break
        wt=max(byw)
        if wt<=max(aw,bw): print(f'({aw},{bw}): nothing above the source weight'); break
        forced=None
        for (i,j),ps in byw[wt]:
            ex=ps.as_expr(); fl=S.factor_list(ex)[1]
            if len(fl)==1 and fl[0][0].is_Symbol: forced=fl[0][0]; print(f'({aw},{bw}) wt {wt} r^{i}w^{j}: {S.factor(ex)}  => {forced}=0'); break
        if forced is None:
            (i,j),ps=byw[wt][0]; ex=ps.as_expr()
            print(f'({aw},{bw}) wt {wt}: STOP, top equation not a pure power: r^{i}w^{j}: {str(S.factor(ex))[:160]}'); break
        zeros.append(str(forced))
print('forced zeros:',zeros,len(zeros))

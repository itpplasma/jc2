#!/usr/bin/env python3
"""Weighted analysis of the full (3,4) Jacobian identity J(F,G) = -kappa(r+w) in the shifted chart,
G = P4 + lambda2 P2 + lambda1 A, with all 57 coefficients symbolic (ring arithmetic).
Group the coefficient equations by weight (a,b) and print the top-weight equations on the
stratum after the Lemma S vanishings, to see which equations force e (then b, f) to vanish."""
import sys, time, sympy as S
from sympy.polys.rings import ring
sys.path.insert(0,'/home/ert/proj/jc2/research/general-pq-carry-20260911')
import importlib.util
spec=importlib.util.spec_from_file_location('m3','/home/ert/proj/jc2/research/general-pq-carry-20260911/solve_chart_system_m3.py'); m3=importlib.util.module_from_spec(spec); spec.loader.exec_module(m3)
r,w=m3.r,m3.w
names='r w a b d e f g h '+' '.join(f'w{i}' for i in range(5))+' '+' '.join(f'y{i}' for i in range(6))+' '+' '.join(f'u{i}' for i in range(8))+' '+' '.join(f'z{i}' for i in range(9))+' '+' '.join(f'x{i}' for i in range(10))+' '+' '.join(f'v{i}' for i in range(12))+' lambda2 lambda1 kappa'
R,*gens=ring(names,S.QQ); G=dict(zip(names.split(),gens)); rr,ww=G['r'],G['w']
c=lambda nm:G[nm]
poly=lambda pre,N:sum((c(pre+str(i))*rr**i for i in range(N+1)),R.zero)
a,b,d,e,f,g,h=[c(x) for x in 'a b d e f g h'.split()]
A2=a*rr-1; A1=b*rr**2+d*rr+a; A0=e*rr**3+f*rr**2+g*rr+h
A=-rr*ww**3+A2*ww**2+A1*ww+A0
W,Y,U,Z,X,V=poly('w',4),poly('y',5),poly('u',7),poly('z',8),poly('x',9),poly('v',11)
K=rr*Y-A2*W; L=rr*X-A2*Z
B=rr*W*ww**2+K*ww+U; C=rr*Z*ww**2+L*ww+V
F=A**3+A*B+C
Q=-rr*W*Z*ww-W*L-Z*K-A2*W*Z; Rr=rr*W**3
third=R(S.Rational(1,3)); 
P4=A**4+R(S.Rational(4,3))*(A*A*B+A*C)+R(S.Rational(2,9))*B*B+R(S.Rational(4,9))*Q-R(S.Rational(4,81))*Rr
P2=A*A+R(S.Rational(2,3))*B
Gp=P4+c('lambda2')*P2+c('lambda1')*A
t0=time.time()
J=F.diff(rr)*Gp.diff(ww)-F.diff(ww)*Gp.diff(rr)+c('kappa')*(rr+ww)
print('J computed:',len(J),'terms',round(time.time()-t0,1),'s',flush=True)
# collect coefficient equations: J as polynomial in r,w with coefficients in the parameter ring
eqs={}
for mon,co in J.terms():
    key=(mon[0],mon[1]); rest=tuple([0,0]+list(mon[2:]))
    eqs.setdefault(key,{})[rest]=co
eqs={k:R(vv) for k,vv in eqs.items()}
print('coefficient equations:',len(eqs),flush=True)
import pickle; pickle.dump({k:str(vv.as_expr()) for k,vv in eqs.items()},open('/home/ert/data/jc2-scratch/m3/J_m3n4_eqs.pkl','wb'))
def report(aw,bw,subs,topk=6):
    byw={}
    for (i,j),vv in eqs.items():
        vs=vv.compose([(G[k],R(0)) for k in subs]) if subs else vv
        if vs==0: continue
        byw.setdefault(aw*i+bw*j,[]).append(((i,j),vs))
    ws=sorted(byw,reverse=True)[:topk]
    print(f'--- weight ({aw},{bw}) after zeros {sorted(subs)}: top weights',ws)
    for wt in ws:
        for (i,j),vs in byw[wt]:
            ex=vs.as_expr(); print(f'   wt {wt} r^{i} w^{j}: {S.factor(ex) if len(vs)<40 else str(ex)[:150]+" ..."}')
zeros=[]
report(6,5,zeros)

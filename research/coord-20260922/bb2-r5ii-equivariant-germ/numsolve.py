# Numerical feasibility: quasi-homogeneous equivariant germ with wt(u)=W,wt(c)=1,
# P=c^{gp}+sum_{a>=1} al_a u^a c^{gp-Wa}, Q=c^{gq}+sum_{a>=1} be_a u^a c^{gq-Wa}, J=kappa*u^{e-1}.
# Unknowns complex; Levenberg-Marquardt on real/imag parts from random starts. Reports min residual.
import sys, numpy as np
from scipy.optimize import least_squares
g,x,p,q=map(int,sys.argv[1:5]); e=g+x
assert (g*(p+q)-1)%e==0; W=(g*(p+q)-1)//e
inv=lambda a,b:(a-x*b)%g==0
MP=[(a,g*p-W*a) for a in range(1,g*p//W+1) if inv(a,g*p-W*a)]
MQ=[(a,g*q-W*a) for a in range(1,g*q//W+1) if inv(a,g*q-W*a)]
wJ=g*p+g*q-W-1; MJ=[(a,wJ-W*a) for a in range(0,wJ//W+1)]
idx={m:i for i,m in enumerate(MJ)}
def J(al,be):
    Pt=[(1,0,g*p)]+[(al[i],a,b) for i,(a,b) in enumerate(MP)]
    Qt=[(1,0,g*q)]+[(be[i],a,b) for i,(a,b) in enumerate(MQ)]
    out=np.zeros(len(MJ),complex)
    for cp,a1,b1 in Pt:
        for cq,a2,b2 in Qt:
            coef=cp*cq*(a1*b2-b1*a2)
            if coef!=0: out[idx[(a1+a2-1,b1+b2-1)]]+=coef
    return out
nP,nQ=len(MP),len(MQ); tgt=(e-1,wJ-W*(e-1))
print("W=%d  #P-extra=%d #Q-extra=%d #J-eqs=%d, target mono %s in list: %s"%(W,nP,nQ,len(MJ),tgt,tgt in idx))
def res(z):
    zc=z[:nP+nQ]+1j*z[nP+nQ:]; al,be=zc[:nP],zc[nP:]
    r=J(al,be); r[idx[tgt]]=0   # kappa free
    # normalization against scaling: fix first P-extra coefficient to 1 if present
    extra=[al[0]-1] if nP else []
    r=np.concatenate([r,extra])
    return np.concatenate([r.real,r.imag])
rng=np.random.default_rng(1); best=[]
for t in range(int(sys.argv[5]) if len(sys.argv)>5 else 200):
    z0=rng.normal(size=2*(nP+nQ))
    s=least_squares(res,z0,xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=4000)
    zc=s.x[:nP+nQ]+1j*s.x[nP+nQ:]
    kap=J(zc[:nP],zc[nP:])[idx[tgt]]
    best.append((np.linalg.norm(s.fun),abs(kap),t))
best.sort(); print("best residuals (res,|kappa|,start):",[(float('%.2e'%a),float('%.3g'%b),c) for a,b,c in best[:5]])

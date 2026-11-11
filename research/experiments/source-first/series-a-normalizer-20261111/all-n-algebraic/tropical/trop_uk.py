# 2-adic tropical prevariety of the coefficient equations (E_m), m = 1..2d, of (III) in the unknowns
# a_j = v_2(k_j), b_j = v_2(y_j) (Y = U - 1, all coefficients assumed nonzero, |a_j|, |b_j| <= 40), as a
# mixed-integer program (HiGHS). Modes: unit (v(k_1) = v(y_1) = 0), keller (also v(k_2) = v(y_2) = 0).
# usage: python3 trop_uk.py mode d1,d2,... [time_limit]
# For each equation: mu_m <= f_s for all terms s;  f_s <= mu_m + M(1 - z_s);  sum_s z_s >= 2;  z binary.
import sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from trop_terms import terms
def solve(d, fixed, B=40.0, tlimit=100, ms=None):
    n=2*d; ms=ms or list(range(1,2*d+1))
    T={m:terms(d,m) for m in ms}
    nz=sum(len(T[m]) for m in ms); nv=n+len(ms)+nz
    M=8*B+20
    rows=[]; lo=[]; hi=[]
    zoff=n+len(ms); zi=0
    for mi,m in enumerate(ms):
        L=T[m]; zrow=np.zeros(nv)
        for s,(c,e,_) in enumerate(L):
            # f_s - mu >= 0  ->  e.x - mu >= -c
            r=np.zeros(nv); r[:n]=e; r[n+mi]=-1; rows.append(r); lo.append(-c); hi.append(np.inf)
            # f_s - mu + M z <= M  -> e.x - mu + M z <= M - c
            r=np.zeros(nv); r[:n]=e; r[n+mi]=-1; r[zoff+zi]=M; rows.append(r); lo.append(-np.inf); hi.append(M-c)
            zrow[zoff+zi]=1; zi+=1
        rows.append(zrow); lo.append(2); hi.append(np.inf)
    lb=np.concatenate([np.full(n,-B), np.full(len(ms),-4*B-10), np.zeros(nz)])
    ub=np.concatenate([np.full(n, B), np.full(len(ms), 4*B+10), np.ones(nz)])
    for i,val in fixed.items(): lb[i]=ub[i]=val
    integrality=np.concatenate([np.zeros(n+len(ms)), np.ones(nz)])
    t0=time.time()
    res=milp(c=np.zeros(nv), constraints=LinearConstraint(np.array(rows), lo, hi), integrality=integrality,
             bounds=Bounds(lb,ub), options={'time_limit':tlimit, 'mip_rel_gap':0})
    return res, time.time()-t0, T
def modefix(d,mode):
    if mode=='unit': return {0:0.0, d:0.0}
    if mode=='keller': return {0:0.0,1:0.0,d:0.0,d+1:0.0}
    if mode=='data': return {d:-1.0}
    return {}
if __name__=='__main__':
    mode=sys.argv[1]; ds=[int(x) for x in sys.argv[2].split(',')]
    tl=float(sys.argv[3]) if len(sys.argv)>3 else 100
    for d in ds:
        res,t,T=solve(d, modefix(d,mode), tlimit=tl)
        st={0:'FEASIBLE',2:'INFEASIBLE (tropically empty)',1:'time limit',4:'other'}.get(res.status,str(res.status))
        line='d=%d mode=%s: %s  (%.1fs)'%(d,mode,st,t)
        if res.status==0 and res.x is not None:
            x=res.x; line+='\n   a='+str([round(float(v),3) for v in x[:d]])+'\n   b='+str([round(float(v),3) for v in x[d:2*d]])
        print(line); sys.stdout.flush()

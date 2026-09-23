# Independent (R'') oracle: along x in (1-r,0) compute distance of every non-carried puncture
# y_j = x xi_j - P1(xi_j) to the real segment [y_0, y_+]; report the minimum (and where).
import numpy as np, sys
def dist_seg(z,a,b):
    lo,hi=min(a,b),max(a,b); xr=min(max(z.real,lo),hi); return abs(z-xr)
for r in range(3,int(sys.argv[1])+1):
    rho=r**(1/(r-1))
    c=np.zeros(r+1); c[0]=1; c[r-1]=-r         # high->low: t^r - r t
    P1=np.polyint(c)
    best=(1e9,None,None); worst_real=1e9
    for x in np.linspace(1-r,0,40001)[1:-1]:
        cc=c.copy(); cc[-1]-=x; xi=np.roots(cc); y=x*xi-np.polyval(P1,xi)
        re=[i for i in range(r) if abs(xi[i].imag)<1e-9]
        i0=[i for i in re if 0<xi[i].real<1]; ip=[i for i in re if 1<xi[i].real<rho]
        assert len(i0)==1 and len(ip)==1, (r,x,xi)
        a,b=y[i0[0]].real,y[ip[0]].real
        for j in range(r):
            if j in (i0[0],ip[0]): continue
            d=dist_seg(y[j],a,b)
            if d<best[0]: best=(d,x,(y[j],a,b,xi[j]))
    d,x,(yj,a,b,xj)=best
    print(f"r={r} min dist={d:.4g} at x={x:.4f}: y_j={yj:.4f} (xi={xj:.3f}) seg=[{a:.4f},{b:.4f}]")

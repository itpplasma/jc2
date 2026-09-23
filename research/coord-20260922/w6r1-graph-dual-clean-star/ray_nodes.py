# On the real ray x in (1-r,0) (k=0; other rays by the Z_(r-1) symmetry): list all x where two sheets have
# equal y (nodes), with the node y-value Y_n and the carried segment [y_0(x), y_+(x)] (real sheets in (0,1),(1,rho)).
import numpy as np, sys
from numpy.polynomial import polynomial as Pl
for r in range(3,int(sys.argv[1])+1):
    pc=np.zeros(r+1); pc[r]=1; pc[1]=-r                  # low->high
    P1=Pl.polyint(pc)
    def ys(x):
        c=pc.copy(); c[0]-=x; xi=Pl.polyroots(c); return xi, xi*x-Pl.polyval(xi,P1)
    X=np.linspace(1-r+1e-6,-1e-6,200001); prev=None; out=[]
    for x in X:
        xi,y=ys(x)
        # imag parts of y for nonreal xi: sign change of Im y marks a real-y crossing of a conjugate pair
        s=[(xi[i],y[i]) for i in range(r) if xi[i].imag>1e-9]
        v=[yy.imag for _,yy in s]; key=sorted(v)
        if prev is not None and len(prev)==len(key):
            for a,b in zip(prev,key):
                if a*b<0:
                    re=[yy.real for _,yy in s]
                    rl=sorted([ (xx.real,yy.real) for xx,yy in zip(xi,y) if abs(xx.imag)<1e-9])
                    y0=[yy for xx,yy in rl if 0<=xx<1]; yp=[yy for xx,yy in rl if 1<xx]
                    Yn=[yy.real for _,yy in s if abs(yy.imag)<1e-2*max(1,abs(yy))]
                    out.append((round(x,5),[round(t,4) for t in Yn],round(y0[0],4),round(min(yp),4) if yp else None))
        prev=key
    print(f"r={r}", out[:6])

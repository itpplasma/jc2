# Reviewer oracle for (B)/(O): numerical monodromy of a pulled-back cover y: t*y^3 - y + 1 = 0 over the t-line
# (a stand-in for nu^*(F): a non-proper point t=0 with one finite sheet (X-point) and an e=2,f=1 escaping place).
# Checks: (i) big-circle monodromy = ordered product of lasso monodromies; (ii) c(local) = #finite + sum f_j;
# (iii) Riemann-Hurwitz: sum(2-2g) = 2mu - sum_p (mu - c_p) with #components <= c(infinity).
import numpy as np, cmath
def roots(t): return np.roots([t,0,-1,1])
def track(path, ys):
    ys=list(ys)
    for t in path[1:]:
        r=list(roots(t)); new=[]
        for y in ys:
            k=min(range(len(r)),key=lambda i:abs(r[i]-y)); new.append(r.pop(k))
        ys=new
    return ys
def perm(path):
    y0=sorted(roots(path[0]),key=lambda z:(round(z.real,6),round(z.imag,6))); y1=track(path,y0)
    return tuple(min(range(3),key=lambda i:abs(y0[i]-y)) for y in y1)
def seg(a,b,n=4000): return [a+(b-a)*s for s in np.linspace(0,1,n)]
def circ(c,r,th0,n=20000): return [c+r*cmath.exp(1j*(th0+2*np.pi*s)) for s in np.linspace(0,1,n)]
t0=3.0+0.0j   # base point on the positive real axis, beyond both branch points 0 and 4/27
def lasso(p,r=0.02):
    a=p+r*(t0-p)/abs(t0-p)
    th=cmath.phase(a-p)
    # approach along a slightly bent path above the real axis to fix the lasso system
    mid=(t0+a)/2+0.3j
    return seg(t0,mid)+seg(mid,a)[1:]+circ(p,r,th)[1:]+seg(a,mid)[1:]+seg(mid,t0)[1:]
comp=lambda p,q: tuple(q[p[i]] for i in range(3))  # first p then q (paths concatenated)
g0=perm(lasso(0.0)); g1=perm(lasso(4/27))
big=perm(circ(0.0,3.0,0.0,60000))
cyc=lambda p: sorted(len(c) for c in cycles(p))
def cycles(p):
    seen=set(); out=[]
    for i in range(3):
        if i in seen: continue
        c=[];j=i
        while j not in seen: seen.add(j); c.append(j); j=p[j]
        out.append(c)
    return out
print("rho(lasso at 0)    =",g0,"cycle type",cyc(g0),"(expect [1,2]: 1 X-point + one e=2 place, c=mu-(e-1)=2)")
print("rho(lasso at 4/27) =",g1,"cycle type",cyc(g1))
prods={"g0*g1":comp(g0,g1),"g1*g0":comp(g1,g0)}
print("rho(big circle)    =",big,"cycle type",cyc(big)," products:",prods, " match:",[k for k,v in prods.items() if v==big])
c=[len(cycles(g0)),len(cycles(g1)),len(cycles(big))]
print("RH: sum(2-2g) = 2*3 - sum(3-c_p) =",6-sum(3-x for x in c),"; #components <= c(inf) =",c[2])

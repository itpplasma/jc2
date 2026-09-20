# Second adversarial control: a nonproper component carrying a RAMIFIED missing
# divisor (e_j = 2, f_j = 1), which no control in the packet exercises.
# G = A o F3,  F3(x,y) = (x, x y^3 + y),  A(u,v) = (u+v^2, v);  mu = 3.
# Over a generic point of the nonproper component: 1 retained sheet (y ~ v),
# 2 escaping sheets forming ONE branch with e=2,f=1 -> m=2, F=1, kappa = m-F = 1.
import numpy as np, cmath
np.seterr(all='ignore')
c = 1.7 + 0.3j
def roots(vp):
    x = c - vp*vp
    return np.roots([x, 0.0, 1.0, -vp])
para = [np.sqrt(c), -np.sqrt(c)]
bran = list(np.roots([-27.0, 0.0, 27.0*c, 0.0, 4.0]))
punct = [("nonproper",p) for p in para] + [("branch",p) for p in bran]
base = 0.0 + 4.0j
def track(path):
    cur = roots(path[0]); err=0.0
    for t in path[1:]:
        nxt = roots(t); used=[False]*len(nxt); new=np.empty_like(cur)
        for i,y in enumerate(cur):
            d=[abs(y-nxt[j]) if not used[j] else np.inf for j in range(len(nxt))]
            j=int(np.argmin(d)); used[j]=True; new[i]=nxt[j]
            err=max(err,min(d)/(1.0+abs(y)))
        cur=new
    end=roots(path[-1]); used=[False]*len(end); s=[]
    for i,y in enumerate(cur):
        d=[abs(y-end[j]) if not used[j] else np.inf for j in range(len(end))]
        j=int(np.argmin(d)); used[j]=True; s.append(j)
    return tuple(s), err
def lasso(p, rho=0.03, n=12000):
    a=p+rho*(base-p)/abs(base-p)
    seg=[base+(a-base)*t for t in np.linspace(0,1,n//6)]
    cir=[p+(a-p)*cmath.exp(2j*np.pi*t) for t in np.linspace(0,1,n)]
    return seg+cir+seg[::-1]
def cyc(p):
    n=len(p); seen=[False]*n; o=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=True; j=p[j]; l+=1
            o.append(l)
    return tuple(sorted(o,reverse=True))
print(f"u'-pencil at c={c}: #punctures={len(punct)} (deg_u' D' = 2 + 4 = 6)")
gens=[]; tot=0; me=0.0
for lbl,p in punct:
    s,e=track(lasso(p)); gens.append(s); me=max(me,e)
    k=len(s)-len(cyc(s)); tot+=k
    print(f"   {lbl:9s} v'={p:+.4f}: perm={s} cycle type={cyc(s)} kappa={k}")
seen={0}; st=[0]
while st:
    x=st.pop()
    for g in gens:
        if g[x] not in seen: seen.add(g[x]); st.append(g[x])
print(f"sum kappa={tot}  mu-1=2  bound holds: {tot>=2}  transitive: {len(seen)==3}")
print(f"nonproper meridian cycle type == (1^d, e^f) = (2,1) as step (iii) predicts: "
      f"{all(cyc(gens[i])==(2,1) for i in (0,1))}")
print(f"max relative tracking error: {me:.2e}")

# Adversarial geometric control the packet does NOT have: a map with a genuine
# NONPROPER set (not just a branch curve), whose nonproper component is NOT a
# fibre of the pencil, so (ZVK) applies.  Tests step (iii) of Theorem (GB):
# retained sheets fixed, missing divisor gives an e_j-cycle, kappa_i = m_i - F_i.
#
# G = A o F2,  F2(x,y) = (x, x y^2 + y),  A(u,v) = (u+v^2, v).
# mu = 2.  S_G = A({u=0}) = parabola {u' = v'^2}  (m=1, e=f=1, d=1 -> kappa=0)
# branch(G) = A({1+4uv=0}) = {4 v'(u'-v'^2) + 1 = 0}  (a transposition, kappa=1)
# u'|_D' is PROPER of degree 2+3 = 5.   Fibre over (u',v'): x = u'-v'^2,
# y a root of  x y^2 + y - v' = 0.
import numpy as np, itertools, cmath
np.seterr(all='ignore')

c = 1.7 + 0.3j              # generic value of the pencil coordinate u'
def roots(vp):
    x = c - vp*vp
    return np.roots([x, 1.0, -vp])      # 2 roots while x != 0

# punctures on the line u'=c
para = [ np.sqrt(c), -np.sqrt(c) ]                       # x = 0  (nonproper)
bran = list(np.roots([4.0, 0.0, -4.0*c, -1.0]))          # 4v^3-4cv-1 = 0
punct = [("nonproper", p) for p in para] + [("branch", p) for p in bran]
print(f"u'-pencil at c={c}: #punctures = {len(punct)} (expected deg_u' D' = 5)")
for lbl,p in punct: print(f"   {lbl:9s} v' = {p:.6f}")

base = 0.0 + 3.5j
def track(path):
    ys = roots(path[0]); perm = list(range(len(ys)))
    cur = ys.copy(); err = 0.0
    for t in path[1:]:
        nxt = roots(t); used=[False]*len(nxt); newc=np.empty_like(cur)
        for i,y in enumerate(cur):
            d = [abs(y-nxt[j]) if not used[j] else np.inf for j in range(len(nxt))]
            j = int(np.argmin(d)); used[j]=True; newc[i]=nxt[j]
            err = max(err, min(d)/ (1.0+abs(y)))
        cur = newc
    end = roots(path[-1])
    sigma=[]; used=[False]*len(end)
    for i,y in enumerate(cur):
        d=[abs(y-end[j]) if not used[j] else np.inf for j in range(len(end))]
        j=int(np.argmin(d)); used[j]=True; sigma.append(j)
    return tuple(sigma), err

def lasso(p, rho=0.06, n=1600):
    a = p + rho*(base-p)/abs(base-p)
    seg = [base + (a-base)*t for t in np.linspace(0,1,n//4)]
    cir = [p + (a-p)*cmath.exp(2j*np.pi*t) for t in np.linspace(0,1,n)]
    return seg + cir + seg[::-1]

def cyc(p):
    n=len(p); seen=[False]*n; out=[]
    for i in range(n):
        if not seen[i]:
            l=0; j=i
            while not seen[j]: seen[j]=True; j=p[j]; l+=1
            out.append(l)
    return tuple(sorted(out,reverse=True))

gens=[]; tot=0; maxerr=0.0
for lbl,p in punct:
    s,e = track(lasso(p)); gens.append(s); maxerr=max(maxerr,e)
    k = len(s)-len(cyc(s))
    tot += k
    print(f"   meridian at {lbl:9s} v'={p:+.4f}: perm={s} cycle type={cyc(s)} kappa={k}")
# transitivity of the generated group
seen={0}; st=[0]
while st:
    x=st.pop()
    for g in gens:
        if g[x] not in seen: seen.add(g[x]); st.append(g[x])
mu=2
print(f"sum kappa = {tot}   mu-1 = {mu-1}   bound holds: {tot>=mu-1}   transitive: {len(seen)==mu}")
print(f"nonproper meridians are the IDENTITY (kappa=0, m=F=1) as (GB) step (iii) predicts: "
      f"{all(cyc(gens[i])==(1,1) for i in (0,1))}")
print(f"max relative tracking error: {maxerr:.2e}")

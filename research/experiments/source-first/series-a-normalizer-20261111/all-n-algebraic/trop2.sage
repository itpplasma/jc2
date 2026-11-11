# tropical (2-adic) prevariety of the conditions u_k=0, 2n+2<=k<=4n+2, for n=2, in (v(b1), v(b2))
import sys, itertools
n = 2
p = int(sys.argv[1]) if len(sys.argv)>1 else 2
S = PolynomialRing(QQ, ['b%d'%i for i in range(1,n+1)])
b = [S(0)] + list(S.gens())
N = 4*n+2
def mul(f,g,N):
    h=[S(0)]*(N+1)
    for i,x in enumerate(f):
        if x==0: continue
        for j,y in enumerate(g):
            if i+j>N: break
            if y!=0: h[i+j]+=x*y
    return h
be = b + [S(0)]*(N+1-len(b))
be2 = mul(be,be,N)
g = [S(0)]+be2[:N]
g2 = mul(g,g,N)
u=[S(1)]
for k in range(1,N+1):
    Sk = sum(u[i]*u[k-i] for i in range(1,k))
    Gk = sum(g[i]*u[k-i] for i in range(1,k+1))
    rhs = 6*Gk - 3*g[k] - 3*g2[k] + (3 if k==1 else 0) - (1-k)*Sk
    u.append(rhs/QQ(2*(1-k)-1))
gens = [u[k] for k in range(2*n+2, N+1)]
def terms(f):
    return [(tuple(e), QQ(c).valuation(p)) for e,c in zip(f.exponents(), f.coefficients())]
T = [terms(f) for f in gens]
def tropmin(t, w):
    vals = sorted(v + sum(a*x for a,x in zip(e,w)) for e,v in t)
    return vals
def on_trop(t, w, eps=0):
    vals = tropmin(t,w)
    return vals[1]-vals[0] == 0
# candidate points: intersections of pairs of 'bisector' lines from f_i and f_j
pts=set()
for i in range(len(T)):
    for j in range(i+1,len(T)):
        for (e1,v1),(e2,v2) in itertools.combinations(T[i],2):
            for (f1,w1),(f2,w2) in itertools.combinations(T[j],2):
                A = matrix(QQ,[[e1[0]-e2[0], e1[1]-e2[1]],[f1[0]-f2[0], f1[1]-f2[1]]])
                if A.det()==0: continue
                rhs = vector(QQ,[v2-v1, w2-w1])
                w = A.solve_right(rhs)
                pts.add(tuple(w))
good=[w for w in pts if all(on_trop(t,w) for t in T)]
print('p =',p,' candidate points',len(pts),' common points of all tropical curves:',sorted(good))
# pairwise: which pairs/triples of tropical curves have common points
for sub in itertools.combinations(range(len(T)),3):
    g3=[w for w in pts if all(on_trop(T[i],w) for i in sub)]
    print(' triple', [2*n+2+i for i in sub], len(g3), sorted(g3)[:6])

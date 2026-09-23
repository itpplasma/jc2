# Independent reconstruction of the NG-level no-go models (review of existential-generation s.4 b3).
# Own code: free-group words, Artin action, braid-closure presentations, permutation checks.
# Does NOT import or reuse family_e6.py.
import itertools, sys
# words: lists of nonzero ints (+i generator, -i inverse), generators 1..n
def inv(w): return [-a for a in reversed(w)]
def red(w):
    out=[]
    for a in w:
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return out
def artin(i, sign, word_images):
    # apply sigma_i^{sign} to images of generators x_1..x_n (list of words); convention:
    # sigma_i: x_i -> x_i x_{i+1} x_i^-1, x_{i+1} -> x_i, others fixed (sign=+1)
    x = [list(w) for w in word_images]
    a, b = x[i-1], x[i]
    if sign>0:
        x[i-1] = red(a+b+inv(a)); x[i] = a
    else:
        x[i-1] = b; x[i] = red(inv(b)+a+b)
    return x
def braid_images(n, braid):
    imgs=[[k] for k in range(1,n+1)]
    for s in braid:
        imgs = artin(abs(s), 1 if s>0 else -1, imgs)
    return imgs
def closure_relators(n, braid):
    imgs = braid_images(n, braid)
    return [red(imgs[k]+[-(k+1)]) for k in range(n)]   # beta(x_k) x_k^-1
# permutations as tuples on range(mu); composition: (p*q)(i) = p(q(i))  (apply q first)
def comp(p,q): return tuple(p[q[i]] for i in range(len(p)))
def pinv(p):
    r=[0]*len(p)
    for i,j in enumerate(p): r[j]=i
    return tuple(r)
def ident(mu): return tuple(range(mu))
def cyc(mu, *cycles):
    p=list(range(mu))
    for c in cycles:
        for k in range(len(c)): p[c[k]]=c[(k+1)%len(c)]
    return tuple(p)
def evalw(w, gens, mu):
    r=ident(mu)
    for a in w:
        g = gens[abs(a)-1] if a>0 else pinv(gens[abs(a)-1])
        r = comp(r,g)
    return r
def supp(p): return {i for i in range(len(p)) if p[i]!=i}
def orbits(gens, mu):
    seen=set(); orbs=[]
    for s in range(mu):
        if s in seen: continue
        o={s}; st=[s]
        while st:
            x=st.pop()
            for g in gens:
                for y in (g[x], pinv(g)[x]):
                    if y not in o: o.add(y); st.append(y)
        seen|=o; orbs.append(o)
    return orbs
def gen_group(gens, mu, cap=10**6):
    G={ident(mu)}; fr=[ident(mu)]
    while fr:
        nf=[]
        for h in fr:
            for g in gens:
                k=comp(g,h)
                if k not in G: G.add(k); nf.append(k)
        fr=nf
        if len(G)>cap: return None
    return G

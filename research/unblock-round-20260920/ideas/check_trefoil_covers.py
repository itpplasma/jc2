"""Independent check of packet F1 control (a): trefoil exterior E(K) = A^2 \ {u^2=v^3}.
G = <x,y | xyxy^-1x^-1y^-1>, presentation 2-complex is aspherical (one-relator,
relator not a proper power) hence a K(G,1) spine of E(K).
For every transitive rho: G -> S_mu we compute
  b_1(M)  (M = cover of E(K) for Stab(1)),
  b       (# boundary tori = # orbits of the peripheral subgroup P=<m,l>,
           m = x, l = Delta^2 m^-6, Delta^2 = (xyx)^2 central),
  Fix     (# fixed points of rho(m)) and the retained-orbit bound.
"""
import itertools, sys
from fractions import Fraction

def perm_apply(p, i): return p[i]

def word_act(word, sigma, i):
    # right action: apply letters left to right
    for (g, e) in word:
        p = sigma[g] if e == 1 else sigma[g+"_inv"]
        i = p[i]
    return i

def inv(p):
    q = [0]*len(p)
    for i,v in enumerate(p): q[v] = i
    return q

def smith_rank(M, n):
    # rational rank of integer matrix
    import copy
    A = [row[:] for row in M]
    rows = len(A); cols = n
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i][c] != 0: piv = i; break
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(rows):
            if i != r and A[i][c] != 0:
                f = Fraction(A[i][c], A[r][c])
                A[i] = [A[i][k] - f*A[r][k] for k in range(cols)]
        r += 1
        if r == rows: break
    return r

REL = [("x",1),("y",1),("x",1),("y",-1),("x",-1),("y",-1)]   # xyx = yxy

def analyse(sx, sy, n):
    sigma = {"x": sx, "y": sy, "x_inv": inv(sx), "y_inv": inv(sy)}
    # relator must act trivially
    for i in range(n):
        if word_act(REL, sigma, i) != i: return None
    # transitivity
    seen = {0}; stack=[0]
    while stack:
        i = stack.pop()
        for g in ("x","y","x_inv","y_inv"):
            j = sigma[g][i]
            if j not in seen: seen.add(j); stack.append(j)
    if len(seen) != n: return None
    # d_2 of the cover of the presentation complex
    gens = ["x","y"]
    eidx = {(i,g): 2*i + gi for i in range(n) for gi,g in enumerate(gens)}
    D2 = []
    for i in range(n):
        row = [0]*(2*n); v = i
        for (g,e) in REL:
            if e == 1:
                row[eidx[(v,g)]] += 1; v = sigma[g][v]
            else:
                v = sigma[g+"_inv"][v]; row[eidx[(v,g)]] -= 1
        assert v == i
        D2.append(row)
    r2 = smith_rank(D2, 2*n)
    b1 = (n+1) - r2          # 2n - (n-1) - rank d2
    # peripheral subgroup: m = x, Delta^2 = (xyx)^2
    def wperm(word):
        return [word_act(word, sigma, i) for i in range(n)]
    m = wperm([("x",1)])
    D2w = wperm([("x",1),("y",1),("x",1),("x",1),("y",1),("x",1)])
    # orbits of <m, D2w>  (l = Delta^2 m^-6 generates the same subgroup with m)
    lab = list(range(n))
    def find(a):
        while lab[a]!=a: lab[a]=lab[lab[a]]; a=lab[a]
        return a
    def uni(a,b):
        ra,rb=find(a),find(b)
        if ra!=rb: lab[ra]=rb
    for i in range(n):
        uni(i, m[i]); uni(i, D2w[i])
    b = len({find(i) for i in range(n)})
    fix = sum(1 for i in range(n) if m[i]==i)
    # retained orbits: at most the orbits meeting Fix(m)
    retorb = len({find(i) for i in range(n) if m[i]==i})
    return b1, b, fix, retorb

def perms(n):
    return [list(p) for p in itertools.permutations(range(n))]

for n in range(2, 7):
    results = {}
    for sx in perms(n):
        for sy in perms(n):
            out = analyse(sx, sy, n)
            if out: results.setdefault(out, 0); results[out]+=1
    print("mu =", n)
    for k in sorted(results):
        b1,b,fix,retorb = k
        flag = "OK" if b1 >= b else "*** VIOLATES half-lives-half-dies ***"
        print("   b1(M)=%d  b=%d  |Fix(m)|=%d  retained-orbits<=%d   count=%d  %s"
              % (b1,b,fix,retorb,results[k],flag))

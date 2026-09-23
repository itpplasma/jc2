from oracle import *
import random
# 1. trivial cover: b1(dW) = N+1 only for e=-2N (Lemma F / H_1(dW)=Z^(N+1))
for d in (2, 3, 4):
    for e in (-2*d, -2*d+2, 0, 2*d):
        R, *_ = rels(d, d, e); gens = ['m','U','V','X','Y'] + ['s%d'%j for j in range(d)]
        P = {g: (0,) for g in gens}
        print(f"trivial d={d} e={e}: b1={b1_cover(P, gens, R, 1)[0]} (N+1={d+1})")
# 2. C/same-tube model action (right-action transcription), formula nN+1+[N=d]
def cyc(lst, n):
    p = list(range(n))
    for i in range(len(lst)): p[lst[i]] = lst[(i+1) % len(lst)]
    return tuple(p)
for d in (2, 3):
    n = d + 2
    for N in (d-1, d, d+1):
        R, A, B, Lc = rels(d, N, -2*N); I = tuple(range(n))
        # functional (rightmost-first) model -> right action: inverse permutations
        invp = lambda p: tuple(p.index(i) for i in range(n))
        P = {'m': cyc([0,1],n), 'U': invp(cyc(list(range(1,n-1)),n)), 'V': invp(cyc(list(range(0,n-1)),n)),
             'X': invp(cyc(list(range(1,n)),n)), 'Y': invp(cyc(list(range(0,n)),n))}
        for j in range(N):
            x, y = 2 + j % d, 2 + (j+1) % d
            if x == y: y = n-1 if x != n-1 else 2
            s = list(range(n)); s[0], s[x] = x, 0; s[1], s[y] = y, 1; P['s%d'%j] = invp(tuple(s))
        ok = all(act(r, P, n) == I for r in R)
        b1, comps = b1_cover(P, list(P), R, n, check_modp=True)
        print(f"model d={d} N={N}: hom={ok} comps={comps} b1={b1} formula={n*N+1+(N==d)}")
# 3. Tietze symmetry s -> m s, s m leaves b1 unchanged (random admissible s)

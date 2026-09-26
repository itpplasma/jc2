"""Independent enumerator (no GAP): transitive actions of the marked presentation
read from a bm_*.g file, mu<=NMAX, with OB filters.  Counts conjugacy classes of
transitive actions via  #classes = (1/mu!) * sum_h |C(h)|  over labeled homs h.
Generators x_k in S_mu; x_k for k in EQ[j] are set equal to x_j (the tangent
branch-point relation of that file, then re-checked by every relator)."""
import itertools, math, re, sys
src = open(sys.argv[1]).read(); NMAX = int(sys.argv[2])
rels = eval(re.search(r"rels := (\[.*?\]);\n", src, re.S).group(1))
curve = eval(re.search(r"curve := (\[.*?\]);", src).group(1))
loc = eval(re.search(r"loc := (\[.*\]);", src, re.S).group(1))
ng = len(curve)
eq = [L[3] for L in loc if len(L[1]) == 1 and len(L[3]) == 2 and all(len(w) == 1 for w in L[3])]
alias = {}
for w1, w2 in eq: alias[abs(w2[0])] = abs(w1[0])
free = [k for k in range(1, ng+1) if k not in alias]
def mul(p, q): return tuple(q[p[i]] for i in range(len(p)))   # apply p then q
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def ev(word, im, iv):
    r = tuple(range(len(im[1])))
    for k in word: r = mul(r, im[k] if k > 0 else iv[-k])
    return r
def supp(p): return {i for i in range(len(p)) if p[i] != i}
def transitive(gs, n):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gs:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == n
def disj(ps):
    ss = [supp(p) for p in ps]
    return all(not (ss[i] & ss[j]) for i in range(len(ss)) for j in range(i+1, len(ss)))
for n in range(2, NMAX+1):
    perms = list(itertools.permutations(range(n)))
    acc = [0.0]*4   # all, OB free nodes, OB multibranch, OB all
    for choice in itertools.product(perms, repeat=len(free)):
        im = dict(zip(free, choice))
        for k, j in alias.items(): im[k] = im[j]
        if not transitive(list(im.values()), n): continue
        iv = {k: inv(v) for k, v in im.items()}
        if any(ev(r, im, iv) != tuple(range(n)) for r in rels): continue
        cen = sum(1 for c in perms if all(mul(c, g) == mul(g, c) for g in im.values()))
        w = cen / math.factorial(n)
        obn = all(disj([ev(u, im, iv) for u in L[3]]) for L in loc if len(L[1]) == 2 and len(set(L[1])) == 1)
        obm = all(disj([ev(u, im, iv) for u in L[3]]) for L in loc if len(L[2]) >= 3)
        acc[0] += w; acc[1] += w*obn; acc[2] += w*obm; acc[3] += w*(obn and obm)
    print(n, ":", [round(a, 6) for a in acc], flush=True)

"""Second, fold-free certificate: find a map F4 -> S_k (k<=4) under which the image of
H_0 (dirty class) is a proper subgroup of the image of F4; also confirm no such map
exists for the clean class among the same maps (sanity of the word data)."""
import itertools
def mul(p, q): return tuple(p[q[i]] for i in range(len(p)))  # p after q
def inv(p):
    r = [0]*len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def gen_group(gens, k):
    e = tuple(range(k)); G = {e}; fr = [e]
    while fr:
        g = fr.pop()
        for h in gens:
            x = mul(h, g)
            if x not in G: G.add(x); fr.append(x)
    return G
def img(word, P):
    k = len(P[0]); r = tuple(range(k))
    for a in word: r = mul(r, P[a-1] if a > 0 else inv(P[-a-1]))
    return r
cases = {
 'dirty j0=2': [[2], [-2,4,2,3,-2,-4,2], [3,4,-3], [-2,1,2]],
 'clean j0=2': [[2], [-2,4,2,3,-2,-4,2], [4], [-2,1,2]],
 'dirty j0=4': [[4], [-4,3,4], [2,3,2,-3,-2], [-4,-4,2,4,1,-4,-2,4,4]],
 'clean j0=4': [[4], [-4,3,4], [2], [-4,-4,2,4,1,-4,-2,4,4]],
}
for k in (3,):
    perms = list(itertools.permutations(range(k)))
    for name, W in cases.items():
        found = None
        for P in itertools.product(perms, repeat=4):
            full = gen_group(list(P), k)
            sub = gen_group([img(w, P) for w in W], k)
            if len(sub) < len(full): found = (P, len(sub), len(full)); break
        print(f"S_{k} {name}: proper-image witness {found}")

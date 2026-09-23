"""Search homomorphisms G -> S_k sending every meridian generator (all conjugate,
irreducible curve) into one conjugacy class; report a transitive nonabelian image.
Reads the GAP presentation file written by bm.py."""
import sys, re, itertools, time
def parse(fn):
    txt = open(fn).read(); n = int(re.search(r'FreeGroup\((\d+)\)', txt).group(1))
    body = txt[txt.index('[')+1: txt.rindex(']')]
    rels = []
    for line in body.split(',\n'):
        w = []
        for m in re.finditer(r'f\.(\d+)(\^-1)?', line):
            g = int(m.group(1)); w.append(-g if m.group(2) else g)
        rels.append(w)
    return n, rels
def mul(p, q): return tuple(q[i] for i in p)          # apply p then q
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def cyctype(p):
    seen = set(); ct = []
    for i in range(len(p)):
        if i in seen: continue
        l = 0; j = i
        while j not in seen: seen.add(j); j = p[j]; l += 1
        ct.append(l)
    return tuple(sorted(ct, reverse=True))
def orbits_transitive(gens, k):
    seen = {0}; st = [0]
    while st:
        i = st.pop()
        for g in gens:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == k
def main(fn, k):
    n, rels = parse(fn)
    idp = tuple(range(k))
    need = [max(abs(a) for a in r) for r in rels]
    perms = list(itertools.permutations(range(k)))
    classes = {}
    for p in perms: classes.setdefault(cyctype(p), []).append(p)
    for ct, cl in classes.items():
        if ct == (1,)*k: continue
        t0 = time.time(); count = 0
        def ev(r, img):
            x = idp
            for a in r: x = mul(x, img[a] if a > 0 else inv(img[-a]))
            return x
        img = {1: cl[0]}   # g1 fixed up to conjugation
        def bt(j):
            nonlocal count
            if j > n:
                gens = [img[i] for i in range(1, n+1)]
                if orbits_transitive(gens, k) and any(mul(a, b) != mul(b, a) for a in gens for b in gens):
                    return gens
                return None
            for p in cl:
                img[j] = p; count += 1
                if all(ev(r, img) == idp for r, m in zip(rels, need) if m == j):
                    res = bt(j+1)
                    if res: return res
            del img[j]
            return None
        if all(ev(r, img) == idp for r, m in zip(rels, need) if m == 1):
            res = bt(2)
        else: res = None
        print(f"  S_{k} class {ct}: {'FOUND transitive nonabelian ' + str(res) if res else 'none'} ({count} nodes, {time.time()-t0:.1f}s)")
        if res: return True
    return False
if __name__ == '__main__':
    fn = sys.argv[1]
    for k in map(int, sys.argv[2:]):
        print(f"== {fn} into S_{k}")
        if main(fn, k): break

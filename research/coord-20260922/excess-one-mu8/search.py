# Independent S_8 oracle (does not use the Tietze simplification or the centrality argument).
# Enumerates rho on the 4 fibre meridians of G_<kind>.g: Gamma_1 strands (comp 2) -> cycle type CT,
# Gamma_0 strands (comp 1) -> transpositions; one Gamma_1 image fixed up to conjugacy.
# Reports homomorphisms and transitive homomorphisms.  usage: python3 search.py gen 4,1,1,1,1
import sys, re, itertools
kind, CT = sys.argv[1], tuple(sorted(map(int, sys.argv[2].split(',')), reverse=True))
txt = open('G_%s.g' % kind).read()
body = txt.split('rels := [')[1].split('];;')[0]
rels = []
for r in body.split(','):
    w = []
    for g, e in re.findall(r'f\.(\d+)(\^-1)?', r):
        w.append(-int(g) if e else int(g))
    rels.append(w)
rels.sort(key=len)
comp = eval(re.search(r'comp := (\[.*\]);;', txt).group(1))
n = 8
def mul(p, q): return tuple(q[p[i]] for i in range(n))      # apply p then q
def inv(p):
    r = [0]*n
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def ctype(p):
    seen, c = set(), []
    for i in range(n):
        if i in seen: continue
        k, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; k += 1
        c.append(k)
    return tuple(sorted(c, reverse=True))
perms = list(itertools.permutations(range(n)))
cls4 = [p for p in perms if ctype(p) == CT]
tr = [p for p in perms if ctype(p) == (2,) + (1,)*6]
rep = cls4[0]
def ok(img):
    ii = {k: inv(v) for k, v in img.items()}
    for w in rels:
        p = tuple(range(n))
        for a in w: p = mul(p, img[a] if a > 0 else ii[-a])
        if p != tuple(range(n)): return False
    return True
def transitive(gs):
    orb, st = {0}, [0]
    while st:
        i = st.pop()
        for g in gs:
            if g[i] not in orb: orb.add(g[i]); st.append(g[i])
    return len(orb) == n
g1 = [i+1 for i in range(4) if comp[i] == 2]; g0 = [i+1 for i in range(4) if comp[i] == 1]
assert len(g1) == 2 and len(g0) == 2
homs = trans = 0
for b in cls4:
    for c in tr:
        for d in tr:
            img = {g1[0]: rep, g1[1]: b, g0[0]: c, g0[1]: d}
            if ok(img):
                homs += 1
                if transitive(list(img.values())): trans += 1
print(kind, 'CT', CT, 'relators', len(rels), '#classes', len(cls4), 'homs (one Gamma_1 image fixed)', homs,
      'transitive', trans)

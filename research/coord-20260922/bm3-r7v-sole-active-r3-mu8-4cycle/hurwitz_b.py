# Stage (b), supplementary (not load-bearing): Hurwitz census of transitive
# triples of 4-cycles in S_8 up to simultaneous conjugation, braid orbits,
# product (infinity) cycle type, and which orbits contain an adjacent cusp pair
# of the U=5 type (S_5, n=5 mod 10), of the U=6 types, or a disjoint pair
# (collision / node, Delta=0).  Writes orbit representatives for GAP (F1).
from pairs_py import cyc, mul, inv, supp, fourcycles, cusp_residues, ID, N
from itertools import permutations
a = cyc((0, 1, 2, 3)); C4 = fourcycles()
def conj(x, h): return mul(mul(inv(h), x), h)      # h^-1 x h
cent = [h for h in (tuple(p) for p in permutations(range(N))) if False]
# centraliser of a in S_8: <a> x Sym{4..7}
cent = []
for i in range(4):
    ai = ID
    for _ in range(i): ai = mul(ai, a)
    for q in permutations(range(4, 8)):
        cent.append(mul(ai, tuple(list(range(4)) + list(q))))
assert len(cent) == 96 and all(conj(a, h) == a for h in cent)
to_a = {}
for g in C4:  # a conjugator h with h^-1 g h = a
    sg = [x for x in range(N) if g[x] != x]; c0 = sg[0]; cy = [c0]
    while g[cy[-1]] != c0: cy.append(g[cy[-1]])
    rest = [x for x in range(N) if g[x] == x]
    h = [0]*N  # h maps position j of a-structure to g-structure: need h^-1 g h = a
    tgt = cy + rest; src = [0, 1, 2, 3, 4, 5, 6, 7]
    hh = [0]*N
    for s, t in zip(src, tgt): hh[s] = t   # hh: a-label -> g-label
    H = tuple(hh)                            # then H^-1 ... check below
    for cand in (H, inv(H)):
        if conj(g, cand) == a: to_a[g] = cand; break
    assert g in to_a
def canon(T):
    h0 = to_a[T[0]]; g2, g3 = conj(T[1], h0), conj(T[2], h0)
    return (a,) + min((conj(g2, h), conj(g3, h)) for h in cent)
def transitive(T):
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for g in T:
            y = g[x]
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == N
def ctype(p):
    seen = set(); out = []
    for i in range(N):
        if i in seen: continue
        l = 0; j = i
        while j not in seen: seen.add(j); j = p[j]; l += 1
        out.append(l)
    return tuple(sorted(out, reverse=True))
def moves(T):
    g1, g2, g3 = T
    return [(g2, conj(g1, g2), g3), (mul(mul(g1, g2), inv(g1)), g1, g3),
            (g1, g3, conj(g2, g3)), (g1, mul(mul(g2, g3), inv(g2)), g2)]
def pairtype(x, y):
    U = len(supp(x) | supp(y))
    if U == 8: return 'disj'
    if U in (5, 6) and cusp_residues(x, y)[1]: return f'cusp{U}o{cusp_residues(x, y)[0]}'
    return None
classes = set()
for g2 in C4:
    for g3 in C4:
        T = (a, g2, g3)
        if transitive(T): classes.add(canon(T))
print("transitive triple classes (up to S_8 conjugation):", len(classes))
done = set(); orbits = []
for c in sorted(classes):
    if c in done: continue
    orb = {c}; st = [c]
    while st:
        T = st.pop()
        for M in moves(T):
            cM = canon(M)
            if cM not in orb: orb.add(cM); st.append(cM)
    done |= orb
    types = set()
    for T in orb:
        p = pairtype(T[0], T[1])
        if p: types.add(p)
    P = mul(mul(c[0], c[1]), c[2])
    orbits.append((len(orb), ctype(P), tuple(sorted(types)), c))
print("braid orbits:", len(orbits))
tally = {}
for o in orbits:
    k = (o[1], o[2]); tally[k] = tally.get(k, 0) + 1
for k, v in sorted(tally.items()):
    print(f"  product type {k[0]}  adjacent-pair types {list(k[1])}: {v} orbits")
with open("hurwitz_reps.g", "w") as f:
    f.write("reps := [\n")
    for i, o in enumerate(orbits):
        gens = ",".join("PermList([" + ",".join(str(x+1) for x in g) + "])" for g in o[3])
        f.write(f"  [{o[0]}, \"{'-'.join(map(str,o[1]))}\", \"{'/'.join(o[2])}\", [{gens}]]" + (",\n" if i < len(orbits)-1 else "\n"))
    f.write("];\n")

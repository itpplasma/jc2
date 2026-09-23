# Independent exact word oracle (w4r1): target P = Z x B_3 x B_3, B_3 via reduced Burau (faithful for B_3).
# Each simplified generator goes to its component's factor; a 1-generator factor is Z (exponent sum), a
# 2-generator factor is B_3 (first gen -> sigma_1, second -> sigma_2). A word is trivial in P iff every
# projection is trivial. Also checks that all cross-component commutators occur verbatim (cyclically).
import sys, re
kind = sys.argv[1]
txt = open('rels_%s.txt' % kind).read().replace('\\\n', '').replace('\n', ' ')
lists = []; depth = 0; start = None
for i, ch in enumerate(txt):
    if ch == '[':
        if depth == 0: start = i
        depth += 1
    elif ch == ']':
        depth -= 1
        if depth == 0: lists.append(eval(txt[start:i+1]))
rels, mer, comp = lists
ngen = max(abs(a) for r in rels for a in r)
gcomp = {}
for m, c in zip(mer, comp):
    if len(m) == 1: gcomp[abs(m[0])] = c
assert sorted(gcomp) == list(range(1, ngen+1)), gcomp
L.<q> = LaurentPolynomialRing(ZZ)
s1 = matrix(L, [[-q, 1], [0, 1]]); s2 = matrix(L, [[1, 0], [q, -q]])
assert s1*s2*s1 == s2*s1*s2 and s1*s2 != s2*s1
fac = {}
for c in sorted(set(gcomp.values())):
    fac[c] = sorted(g for g in gcomp if gcomp[g] == c)
def proj(r, c):
    gs = fac[c]; w = [a for a in r if abs(a) in gs]
    if len(gs) == 1: return sum(sign(a) for a in w) == 0
    M = identity_matrix(L, 2); img = {gs[0]: s1, gs[1]: s2}
    for a in w: M = M * (img[abs(a)] if a > 0 else img[abs(a)].inverse())
    return M == 1
bad = [k for k, r in enumerate(rels) if not all(proj(r, c) for c in fac)]
def cyc(r): return [tuple(r[i:] + r[:i]) for i in range(len(r))]
allc = set(); [allc.update(cyc(r)) or allc.update(cyc([-a for a in reversed(r)])) for r in rels]
miss = [(i, j) for i in gcomp for j in gcomp if i < j and gcomp[i] != gcomp[j]
        and (i, j, -i, -j) not in allc and (j, i, -j, -i) not in allc]
braid = {c: any(len(r) == 6 and set(map(abs, r)) == set(fac[c]) and proj(r, c) for r in rels) for c in fac if len(fac[c]) == 2}
print(kind, 'factors', fac, '#rels', len(rels), 'nontrivial in P:', bad, 'missing cross commutators:', miss, 'braid rel present:', braid)
# mutation control: flip one exponent in the longest relator
r = max(rels, key=len); k = len(r)//2; rm = r[:k] + [-r[k]] + r[k+1:]
print('mutation control (longest relator, one letter inverted) trivial in P:', all(proj(rm, c) for c in fac))

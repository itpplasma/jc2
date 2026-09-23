# Exact word oracle, independent of ../r2-r5-cone-pair-product/check_mixed.py (which uses Z2*Z3 normal forms):
# the reduced Burau representation of B_3 = T(2,3) is faithful (Magnus-Peluso), so a word in a T23 factor
# <a,b | aba = bab> is trivial iff its Burau image is the identity; a Z factor is checked by exponent sum.
# usage: sage burau_check.sage LOG "f1,f6:T" "f2:Z" "f3,f4:T"   (T: generators a,b of a T23 factor)
import sys, re
L.<q> = LaurentPolynomialRing(ZZ)
S1 = matrix(L, [[-q, 1], [0, 1]]); S2 = matrix(L, [[1, 0], [q, -q]])
assert S1*S2*S1 == S2*S1*S2 and S1*S2 != S2*S1
txt = open(sys.argv[1]).read().replace('\\\n', '').replace('\n', ' ')
body = txt.split('G simplified:')[1].split('G_1 simplified')[0]
rels = [x.strip() for x in body.split('rels [')[1].rsplit(']', 1)[0].replace(' ', '').split(',')]
facs = []
for a in sys.argv[2:]:
    g, t = a.split(':'); facs.append((g.split(','), t))
def expand(w):
    out = []
    for tok in re.findall(r'\(([^()]*)\)\^(-?\d+)|(f\d+)(\^-?\d+)?', w):
        if tok[0]:
            u = expand(tok[0]); e = int(tok[1])
            out += (u * e) if e > 0 else [(g, -x) for g, x in reversed(u)] * (-e)
        else:
            e = int(tok[3][1:]) if tok[3] else 1
            out += [(tok[2], 1 if e > 0 else -1)] * abs(e)
    return out
def triv(word, fac):
    gens, t = fac
    if t == 'Z': return sum(e for g, e in word) == 0
    M = identity_matrix(L, 2)
    for g, e in word:
        A = S1 if gens.index(g) == 0 else S2
        M = M * (A if e > 0 else A.inverse())
    return M == 1
allok = True
for i, r in enumerate(rels):
    w = expand(r)
    comps = [j for j, f in enumerate(facs) if any(g in f[0] for g, e in w)]
    ok = all(triv([(g, e) for g, e in w if g in f[0]], f) for f in facs)
    allok &= ok
    print('relator %2d len %3d components %s trivial in product: %s' % (i + 1, len(w), [c + 1 for c in comps], ok))
def cyc(u, v):
    vi = [(g, -e) for g, e in reversed(v)]
    return any(u[i:] + u[:i] in (v, vi) for i in range(len(u)))
W = [expand(r) for r in rels]
need = []
for i in range(len(facs)):
    for j in range(i + 1, len(facs)):
        need += [[(x, 1), (y, 1), (x, -1), (y, -1)] for x in facs[i][0] for y in facs[j][0]]
    if facs[i][1] == 'T':
        a, b = facs[i][0]; need.append([(a, 1), (b, 1), (a, 1), (b, -1), (a, -1), (b, -1)])
occ = sum(any(cyc(w, n) for w in W) for n in need)
print('ALL relators trivial in product:', allok, '| product relators present verbatim:', occ, 'of', len(need))
print('sanity: [a,b] trivial in T23?', triv([('a',1),('b',1),('a',-1),('b',-1)], (['a','b'],'T')),
      '| (ab)^3 trivial?', triv([('a',1),('b',1)]*3, (['a','b'],'T')),
      '| (aba)^2 (bab)^-2 trivial?', triv([('a',1),('b',1),('a',1)]*2 + [('b',-1),('a',-1),('b',-1)]*2, (['a','b'],'T')))

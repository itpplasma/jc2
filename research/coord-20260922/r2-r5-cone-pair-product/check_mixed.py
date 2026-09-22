# Exact oracle: every relator of a simplified presentation of M(r,s) is trivial in L x L, L = T(r,s).
# usage: python3 check_mixed.py LOG r s  "f5,f6,f1"  "f2,f3,f4"
# The two lists name the generators of factor 1 and factor 2 in the order (a,b[,c]) of the standard
# factor presentation (verified here to occur among the relators): r=2: (ab)^k a = b (ab)^k, s=2k+1;
# r=3,s=4: abca = bcab = cabc.  Tietze (proof.md section 4): L = <u,v | u^r = v^s>, and
#   r=2: a = v^-k u, b = u^-1 v^(k+1);   (3,4): a = v^-1 u, b = u^-1 v^-1 u^2, c = u^-2 v^3.
# w in L is trivial iff its image in L/centre = Z_r * Z_s (u->X, v->Y) is trivial AND its exponent
# sum (abelianization, meridian = 1) is 0: the centre is <u^r>, of exponent sum rs != 0.
import re, sys
LOG, r, s = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
fac = [sys.argv[4].split(','), sys.argv[5].split(',')]
txt = open(LOG).read().replace('\\\n', '')
body = txt.split('G simplified:')[1].split('G1 simplified')[0]
rels = [x.strip() for x in body.split('rels [')[1].split(']')[0].replace('\n', '').replace(' ', '').split(',')]
def expand(t):
    out = []
    for tok in re.findall(r'\(([^()]*)\)\^(-?\d+)|(f\d+)(\^-?\d+)?', t):
        if tok[0]:
            w = expand(tok[0]); e = int(tok[1])
            out += (w * e) if e > 0 else [(g, -x) for g, x in reversed(w)] * (-e)
        else:
            e = int(tok[3][1:]) if tok[3] else 1
            out += [(tok[2], 1 if e > 0 else -1)] * abs(e)
    return out
# images in Z_r * Z_s as lists of ('X',k) / ('Y',k)
if r == 2:
    k = (s - 1) // 2
    IMG = [[('Y', -k), ('X', 1)], [('X', -1), ('Y', k + 1)]]
elif (r, s) == (3, 4):
    IMG = [[('Y', -1), ('X', 1)], [('X', -1), ('Y', -1), ('X', 2)], [('X', -2), ('Y', 3)]]
else:
    sys.exit('no factor table for (%d,%d)' % (r, s))
def trivial(word, names):
    st = []
    for g, e in word:
        seq = IMG[names.index(g)]
        if e < 0: seq = [(c, -m) for c, m in reversed(seq)]
        for c, m in seq:
            mod = r if c == 'X' else s
            if st and st[-1][0] == c:
                m2 = (st[-1][1] + m) % mod; st.pop()
                if m2: st.append((c, m2))
            elif m % mod: st.append((c, m % mod))
    return not st and sum(e for g, e in word) == 0
def std_rels(n):   # standard factor relators in letters n = (a,b[,c])
    if r == 2:
        a, b = n; k = (s - 1) // 2
        lhs = [a, b] * k + [a]; rhs = [b] + [a, b] * k
        return [[(x, 1) for x in lhs] + [(x, -1) for x in reversed(rhs)]]
    a, b, c = n
    w1, w2, w3 = [a, b, c, a], [b, c, a, b], [c, a, b, c]
    return [[(x, 1) for x in P] + [(x, -1) for x in reversed(Q)] for P, Q in ((w1, w2), (w2, w3))]
def cyc_eq(u, v):  # u equals v or v^-1 up to cyclic rotation (free words, both reduced)
    vi = [(g, -e) for g, e in reversed(v)]
    return any(u[i:] + u[:i] in (v, vi) for i in range(len(u)))
W = [expand(x) for x in rels]
# (1) every relator trivial in L x L (the mixed ones are the content)
allok = True
for i, w in enumerate(W):
    oks = [trivial([(g, e) for g, e in w if g in fac[j]], fac[j]) for j in (0, 1)]
    allok &= all(oks)
    kind = 'mixed' if all(any(g in fac[j] for g, e in w) for j in (0, 1)) else 'pure'
    comm = len(w) == 4 and w[0][0] == w[2][0] and w[1][0] == w[3][0] and w[0][1] == -w[2][1] and w[1][1] == -w[3][1]
    print('relator %2d len %3d %s%s trivial in LxL: %s' % (i + 1, len(w), kind, ' (commutator)' if comm else '', all(oks)))
# (2) the relators of L x L occur verbatim (up to cyclic rotation / inversion)
need = [[(x, 1), (y, 1), (x, -1), (y, -1)] for x in fac[0] for y in fac[1]] + std_rels(fac[0]) + std_rels(fac[1])
occ = [any(cyc_eq(w, n) or cyc_eq([(g, -e) for g, e in reversed(w)], n) for w in W) for n in need]
print('all relators trivial in LxL:', allok, '| relators of LxL present verbatim:', sum(occ), 'of', len(need))
# behavioural sanity of the oracle: standard relator trivial, commutator [a,b] and a single letter not
n0 = fac[0]
print('sanity: std rel trivial', all(trivial(x, n0) for x in std_rels(n0)),
      '| [a,b] trivial', trivial([(n0[0], 1), (n0[1], 1), (n0[0], -1), (n0[1], -1)], n0),
      '| a^r trivial', trivial([(n0[0], 1)] * r, n0))

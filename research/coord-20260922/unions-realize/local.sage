# Build G (ZvK generators x0..x5 = vertical-fibre meridians) and the local meridian words
# at each singular point, from saved braid monodromy.  Output: GAP file.
import sys
kind = sys.argv[1]
bm = load('bm_%s.sobj' % kind)
braids, strand_comp, vert, d = bm
B = braids[0].parent(); F = FreeGroup(d)
from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
G = fundamental_group_from_braid_mon(braids, puiseux=False, simplified=False)
s = B.gens()
models = {1: [('tangency', s[0], 2)], 2: [('node', s[0]^2, 2)], 3: [('cusp', s[0]^3, 2)],
          8: [('E6', (s[0]*s[1])^4, 3)]}
def gapword(w):
    tz = w.Tietze()
    if not tz: return 'One(f)'
    return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % (-a)) for a in tz)
out = []
for k, b in enumerate(braids):
    e = b.exponent_sum()
    found = None
    for name, delta, nst in models.get(e, []):
        c = b.conjugating_braid(B(delta))
        if c is not None:
            found = (name, c, nst); break
    if found is None:
        print('braid', k, 'exp', e, 'UNCLASSIFIED'); continue
    name, c, nst = found
    ws = [F.gen(i) * c^-1 for i in range(nst)]
    # component of each local meridian: via permutation of the braid c^-1 (strand tracking)
    out.append((name, [gapword(w) for w in ws]))
    print(k, name, 'len', [len(w.Tietze()) for w in ws])
with open('G_%s.g' % kind, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\n' % d)
    fh.write('rels := [%s];;\n' % ',\n'.join(gapword(F(r)) for r in G.relations()))
    fh.write('G := f/rels;;\n')
    fh.write('comp := %s;;\n' % [strand_comp[i] + 1 for i in range(d)])
    fh.write('loc := [%s];;\n' % ',\n'.join('["%s", [%s]]' % (n, ','.join(ws)) for n, ws in out))
print('strand components', strand_comp)

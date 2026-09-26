# Braid monodromy of Gamma_1 u Gamma_2 u Gamma_3, raw ZvK presentation on the 6 fibre meridians,
# and local meridian words at every discriminant point (conjugating the braid to a model,
# as in unions-realize/local.sage).  Output: G_<pos>.g (GAP) and a census on stdout.
import sys, time
load('curves23.sage')
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
pos = sys.argv[1]
fl, par = setup(pos)
t0 = time.time()
bm = braid_monodromy(prod(fl), arrangement=tuple(fl))
print('braid monodromy time %.1f' % (time.time() - t0))
save(bm, 'bm_%s.sobj' % pos)
braids, strand_comp, vert, d = bm
B = braids[0].parent(); F = FreeGroup(d); s = B.gens()
models = {1: ('tangency', s[0]), 2: ('node', s[0]^2), 3: ('cusp', s[0]^3)}
def gapword(w):
    tz = w.Tietze()
    if not tz: return 'One(f)'
    return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % (-a)) for a in tz)
comp = [strand_comp[i] for i in range(d)]
out = []; cnt = {}
for k, b in enumerate(braids):
    e = b.exponent_sum()
    name, delta = models.get(e, ('?', None))
    c = b.conjugating_braid(B(delta)) if delta is not None else None
    if c is None:
        print('braid', k, 'exp', e, 'UNCLASSIFIED'); continue
    ws = [F.gen(i) * c^-1 for i in range(2)]
    # abelianized component of each local meridian (must be a unit vector)
    ab = []
    for w in ws:
        v = [0, 0, 0]
        for a in w.Tietze():
            v[comp[abs(a) - 1]] += sign(a)
        ab.append(v)
    lab = [v.index(1) if sorted(v) == [0, 0, 1] else None for v in ab]
    cnt[(name, tuple(sorted(lab)))] = cnt.get((name, tuple(sorted(lab))), 0) + 1
    out.append((name, lab, [gapword(w) for w in ws]))
print('strand components', comp)
for key in sorted(cnt): print(key, cnt[key])
with open('G_%s.g' % pos, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\n' % d)
    fh.write('# relations: local model relation of each braid, transported by c^-1 (equivalent to ZvK)\n')
    fh.write('mkrel := function(t, w) if t = "tangency" then return [w[1]/w[2]]; elif t = "node" then return [Comm(w[1], w[2])]; else return [w[1]*w[2]*w[1]/(w[2]*w[1]*w[2])]; fi; end;;\n')
    fh.write('comp := %s;;\n' % [c + 1 for c in comp])
    fh.write('loc := [%s];;\n' % ',\n'.join('["%s", %s, [%s]]' % (n, [l + 1 for l in lab], ','.join(ws)) for n, lab, ws in out))
    fh.write('rels := Concatenation(List(loc, L -> mkrel(L[1], L[3])));;\nG := f/rels;;\n')

# Own Zariski-van Kampen with free reduction: relations x_i^b = x_i for every braid b of the monodromy
# (Sage's right Artin action: x_i*s_i = x_i x_{i+1} x_i^-1, x_{i+1}*s_i = x_i; checked on s_1 below).
# Writes GAP file G_<kind>.g with the presentation and the strand->component map (1-based).
import sys, time
kind = sys.argv[1]
braids, strand_comp, vert, d = load('bm_%s.sobj' % kind)
def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out
def inv(w): return [-a for a in reversed(w)]
def subst(w, imgs):   # imgs[k] = image of generator k+1
    out = []
    for a in w:
        out.extend(imgs[a-1] if a > 0 else inv(imgs[-a-1]))
    return red(out)
def gen_images(s):     # phi_s on generators, s = +-(i) Tietze letter, 1-based
    i = abs(s); imgs = [[k+1] for k in range(d)]
    if s > 0: imgs[i-1] = [i, i+1, -i]; imgs[i] = [i]
    else:     imgs[i-1] = [i+1];        imgs[i] = [-(i+1), i, i+1]
    return imgs
def action(b):         # images of all generators under w -> w*b
    imgs = [[k+1] for k in range(d)]
    for s in b.Tietze():                       # w*(b s) = phi_s applied to (w*b)
        g = gen_images(s); imgs = [subst(I, g) for I in imgs]
    return imgs
F = FreeGroup(d)
t0 = time.time(); rels = []
if braids:
    B = braids[0].parent()
    assert action(B([1]))[0] == [1, 2, -1] and (F.gen(0) * B([1])).Tietze() == (1, 2, -1)
    if d >= 4: b2 = B([1, -2, 3, 2]); assert all(tuple(action(b2)[i]) == (F.gen(i) * b2).Tietze() for i in range(d))
    for b in braids:
        A = action(b)
        for i in range(d):
            r = red(A[i] + [-(i+1)])
            if r: rels.append(r)
print('rels', len(rels), 'max len', (max(len(r) for r in rels) if rels else 0), '%.1fs' % (time.time()-t0))
def gw(r): return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % (-a)) for a in r)
with open('G_%s.g' % kind, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\nrels := [%s];;\nG := f/rels;;\n' % (d, ',\n'.join(gw(r) for r in rels)))
    fh.write('comp := %s;;\n' % [strand_comp[i] + 1 for i in range(d)])

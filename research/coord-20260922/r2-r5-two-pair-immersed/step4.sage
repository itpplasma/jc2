import time
X.<xx,yy> = QQ[]
a,b,c,e = QQ(1),QQ(-2),QQ(3),QQ(-1)
T.<t> = QQ[]
p = t^4 + a*t^2 + b*t
q = t^6 + t^5 + c*t^3 + e*t
S.<xxx,yyy,tt> = QQ[]
F = (S(p(tt)) - xxx).resultant(S(q(tt)) - yyy, tt)
F = F/F.lc()
Fxy = F.parent().hom([xx,yy,0], X)(F)
from sage.schemes.curves.zariski_vankampen import braid_monodromy
bm = braid_monodromy(Fxy)
braids, strand_comp, vert, d = bm
def red(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out
def inv(w): return [-a for a in reversed(w)]
def subst(w, imgs):
    out = []
    for a in w:
        out.extend(imgs[a-1] if a > 0 else inv(imgs[-a-1]))
    return red(out)
def gen_images(s):
    i = abs(s); imgs = [[k+1] for k in range(d)]
    if s > 0: imgs[i-1] = [i, i+1, -i]; imgs[i] = [i]
    else:     imgs[i-1] = [i+1];        imgs[i] = [-(i+1), i, i+1]
    return imgs
def action(b):
    imgs = [[k+1] for k in range(d)]
    for s in b.Tietze():
        g = gen_images(s); imgs = [subst(I, g) for I in imgs]
    return imgs
F0 = FreeGroup(d); B = braids[0].parent()
assert action(B([1]))[0] == [1, 2, -1]
rels = []
for b in braids:
    A = action(b)
    for i in range(d):
        r = red(A[i] + [-(i+1)])
        if r: rels.append(r)
print('d(strands)=', d, 'rels', len(rels), 'max len', max(len(r) for r in rels) if rels else 0)
def gw(r): return '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % (-a)) for a in r)
with open('G_r2r5.g', 'w') as fh:
    fh.write('f := FreeGroup(%d);;\nrels := [%s];;\nG := f/rels;;\n' % (d, ',\n'.join(gw(r) for r in rels)))
    fh.write('comp := %s;;\n' % [strand_comp[i] + 1 for i in range(d)])
print("wrote G_r2r5.g")

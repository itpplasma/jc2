# Independent ZvK presentation: own Artin action on the saved sirocco braids, GAP Tietze.
# Does not call fundamental_group_from_braid_mon. Usage: sage zvk_own.sage [0|1]
import sys
from sage.all import *
sw = int(sys.argv[1]) if len(sys.argv) > 1 else 0
bm = load("bm_swap%d.sobj" % sw); n = bm[0].strands()
def red(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def inv(w): return [-a for a in reversed(w)]
def act(imgs, s):
    # right action: new image of x_k = old images substituted through sigma_s
    i = abs(s) - 1; new = list(imgs)
    if s > 0:
        new[i] = red(imgs[i] + imgs[i+1] + inv(imgs[i])); new[i+1] = imgs[i]
    else:
        new[i] = imgs[i+1]; new[i+1] = red(inv(imgs[i+1]) + imgs[i] + imgs[i+1])
    return new
rels = []
for b in bm:
    imgs = [[k+1] for k in range(n)]
    for s in b.Tietze(): imgs = act(imgs, s)
    for k in range(n):
        r = red(imgs[k] + [-(k+1)])
        if r: rels.append(r)
Fg = libgap.FreeGroup(n); gens = libgap.GeneratorsOfGroup(Fg)
def word(w):
    e = Fg.One()
    for a in w: e = e * (gens[a-1] if a > 0 else gens[-a-1]**-1)
    return e
G = Fg / [word(r) for r in rels]
H = libgap.SimplifiedFpGroup(G)
print("swap", sw, "strands", n, "relators", len(rels))
print("simplified generators", libgap.GeneratorsOfGroup(H), " relators", libgap.RelatorsOfFpGroup(H))
print("abelian invariants", libgap.AbelianInvariants(G))
# sanity: sigma_1^3 alone on B_3 gives the trefoil group (non-abelian) with this action

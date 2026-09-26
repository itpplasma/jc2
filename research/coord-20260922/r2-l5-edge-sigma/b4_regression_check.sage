from sage.schemes.curves.zariski_vankampen import fundamental_group
R.<x,y,t> = QQ[]
X0,Y0 = t^3-3*t, t^4-2*t^2
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
G = fundamental_group(g, simplified=False)
Gg = G.gap()
L = libgap.LowIndexSubgroupsFpGroup(Gg, 4)
m0 = Gg.GeneratorsOfGroup()[0]
hom=None
for H in L:
    n = int(libgap.Index(Gg, H))
    if n != 4: continue
    h = libgap.FactorCosetAction(Gg, H)
    I = libgap.Image(h)
    if bool(libgap.IsAbelian(I)): continue
    m = libgap.Image(h, m0)
    if int(libgap.NrMovedPoints(m))==2 and int(libgap.Size(I))==24:
        hom=h; break
assert hom is not None
f_ = Gg.FreeGroupOfFpGroup(); fam = libgap.FamilyObj(libgap.One(Gg)); gens=f_.GeneratorsOfGroup()
def elt(t):
    w=f_.One()
    for a in t:
        w = w*(gens[a-1] if a>0 else gens[-a-1]^-1)
    return libgap.ElementOfFpGroup(fam,w)
def img(t): return libgap.Image(hom, elt(t))
a_A2a=(3,); b_A2a=(-3,-2,1,2,3)
a_node=(3,); b_node=(-3,-2,-1,2,1,2,3)
a_A2b=(1,); b_A2b=(2,)
for name,(aw,bw) in [('A2a',(a_A2a,b_A2a)),('node',(a_node,b_node)),('A2b',(a_A2b,b_A2b))]:
    ma,mb = img(aw), img(bw)
    print(name, ma, mb, "moved a", libgap.MovedPoints(ma), "moved b", libgap.MovedPoints(mb))
    ra = (ma*mb*ma == mb*ma*mb)
    print("  aba=bab check:", ra)
def fixed(perms):
    s=set(range(1,5))
    for p in perms: s -= set(int(x) for x in libgap.MovedPoints(p))
    return s
ma1,mb1=img(a_A2a),img(b_A2a); ma2,mb2=img(a_node),img(b_node); ma3,mb3=img(a_A2b),img(b_A2b)
print("n_A2a", fixed([ma1,mb1]))
print("n_node", fixed([ma2,mb2]))
print("n_A2b", fixed([ma3,mb3]))
print("meridian x1 image", libgap.Image(hom, Gg.GeneratorsOfGroup()[0]))

from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y,t> = QQ[]
X0,Y0 = t^3-3*t, t^5-5/2*t^4+5*t^2-5*t
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
bm = braid_monodromy(g)
braids = bm[0]
B = braids[0].parent()
s0,s1 = B.gens()
names = {0:('A4',5), 1:('node',2), 2:('A2',3)}
F = FreeGroup(3)
def gapword(w):
    tz = w.Tietze()
    if not tz: return 'One(f)'
    return '*'.join(('f.%d'%a) if a>0 else ('f.%d^-1'%(-a)) for a in tz)
results = []
for i,b in enumerate(braids):
    name, e = names[i]
    found = None
    for gen in (s0, s1):
        model = gen^e
        c = b.conjugating_braid(model)
        if c is not None:
            found = (gen, c)
            break
    if found is None:
        print(i, name, "NOT CONJUGATE to s0^%d or s1^%d"%(e,e)); continue
    gen, c = found
    idx0 = 0 if gen==s0 else 1
    w1 = F.gen(idx0) * c^-1
    w2 = F.gen(idx0+1) * c^-1
    print(i, name, "model", gen, "^", e, "conj_braid_Tietze", c.Tietze())
    print("   local merid 1:", w1.Tietze())
    print("   local merid 2:", w2.Tietze())
    results.append((name, gapword(w1), gapword(w2)))
G = fundamental_group_from_braid_mon(braids, puiseux=False, simplified=False)
with open('/tmp/L5_locals.g','w') as fh:
    fh.write('f := FreeGroup(3);;\n')
    fh.write('rels := [%s];;\n' % ',\n'.join(gapword(r) for r in G.relations()))
    fh.write('G := f/rels;;\n')
    for name,w1,w2 in results:
        fh.write('a_%s := %s;;\n' % (name, w1.replace('f.','f.')))
        fh.write('b_%s := %s;;\n' % (name, w2))
print("wrote /tmp/L5_locals.g")

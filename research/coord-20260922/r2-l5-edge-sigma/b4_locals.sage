from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
R.<x,y,t> = QQ[]
X0,Y0 = t^3-3*t, t^4-2*t^2
f = R.ideal([x-X0, y-Y0]).elimination_ideal([t]).gens()[0]
S.<X,Y> = QQ[]
g = S(f.subs(x=X,y=Y))
bm = braid_monodromy(g)
braids = bm[0]
B = braids[0].parent(); s0,s1 = B.gens()
names = {0:('A2a',3), 1:('node',2), 2:('A2b',3)}
F = FreeGroup(3)
for i,b in enumerate(braids):
    name,e = names[i]
    found=None
    for gen in (s0,s1):
        c = b.conjugating_braid(gen^e)
        if c is not None:
            found=(gen,c); break
    gen,c = found
    idx0 = 0 if gen==s0 else 1
    w1 = F.gen(idx0)*c^-1; w2 = F.gen(idx0+1)*c^-1
    print(i,name,"w1",w1.Tietze(),"w2",w2.Tietze())

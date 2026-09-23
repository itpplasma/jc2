E = load('/home/ert/proj/jc2/research/coord-20260922/bb8-r6a-E-strata-zvk/E13_final.sobj')
C.<c> = QQ[]
for kname,kf in [("id7",lambda c:54-30*c),("id8",lambda c:6-6*c)]:
    print("==",kname," restricted to s=1,m=c,k=k_i(1,c)")
    for i,f in enumerate(E):
        g=f.parent().gens(); r = C(f.subs({g[0]:1,g[1]:c,g[2]:kf(c)}))
        if r==0: print("  id",i,": identically zero"); continue
        fac=[(ff.degree(),e) for ff,e in r.factor()]
        rr=r.roots(QQ,multiplicities=False)
        print("  id",i,"rational roots",rr,"factor degs",fac)

E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
for idx,f in enumerate(E13):
    print(idx, f/f.lc())

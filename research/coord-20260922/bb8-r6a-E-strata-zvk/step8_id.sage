E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
target = {"s":s, "m":m, "s^2-4m": s^2-4*m, "2s^2+m": 2*s^2+m, "lc=6s^3+6sm-k": 6*s^3+6*s*m-k}
for idx,f in enumerate(E13):
    for name,g in target.items():
        if f == g or f == -g:
            print(idx, "=", name)

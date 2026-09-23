E = load('/home/ert/proj/jc2/research/coord-20260922/bb8-r6a-E-strata-zvk/E13_final.sobj')
print(type(E), len(E))
items = list(E.items()) if isinstance(E,dict) else list(enumerate(E))
for (lab,f) in items:
    f0 = f[0] if isinstance(f,(tuple,list)) else f
    R = f0.parent(); g = R.gens()
    vals = [f0.subs({g[0]:QQ(s),g[1]:QQ(m),g[2]:QQ(k)}) for (s,m,k) in [(1,1,24),(1,1,0),(1,3,-36),(1,1,25)]]
    print(lab, "deg", f0.total_degree(), "vals id7c1,id8c1,id7c3,offE:", [v==0 for v in vals])

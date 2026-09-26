import sage.schemes.curves.zariski_vankampen as zvk
R.<x,y> = QQ[]
f = (y^2 - x^3) * (y^2 - x^3 + 3/4*x - 1/4)   # author's polynomial
g = f(x + 2*y, y - 3*x)                        # generic linear change (bb6 c1 map)
G = zvk.fundamental_group(g, projective=False)
H = G.gap()
L = H.LowIndexSubgroupsFpGroup(5)
print("sheared author poly counts<=5:", [sum(1 for U in L if H.Index(U) == k) for k in range(1, 6)])

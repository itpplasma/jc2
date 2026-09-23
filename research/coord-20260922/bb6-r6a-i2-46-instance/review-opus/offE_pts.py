import random, sympy as sp
random.seed(7); s,m,k=sp.symbols('s m k')
pts=[tuple(sp.Rational(random.randint(-9,9),random.randint(1,4)) for _ in range(3)) for _ in range(10)]
# points on simple components of E: s=0, m=0, 2s^2+m=0, s^2=4m, k=6s^3+6sm, k=-6s^3+6sm... (last is lc of the fold/third-root factor)
pts += [(0,2,5),(3,0,7),(1,-2,5),(2,1,9),(1,2,18),(1,2,6),(2,3,-12)]
open('pts.txt','w').write("\n".join(" ".join(str(v) for v in p) for p in pts)+"\n")

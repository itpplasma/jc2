import sympy as sp
f,u,x,y = sp.symbols('f u x y')
eta = sp.Rational(1,1)

maps = {
 'M1_d3': (u**2+f,            u**3+eta*u),
 'M2_d4': (u**2+f*u,          u**3+eta*u+f**2),
 'M3_d5': (u**2+f**2,         u**3+eta*u+f*u**2),
 'M4_d6': (u**2+f*u**2,       u**3+eta*u+f**2*u),
}

import random
random.seed(1)
for name,(P,Q) in maps.items():
    x0 = sp.Rational(random.randint(2,9), random.randint(1,3))
    y0 = sp.Rational(random.randint(2,9), random.randint(1,3))
    eqs = [sp.Poly(P-x0, f, u), sp.Poly(Q-y0, f, u)]
    G = sp.groebner([P-x0, Q-y0], f, u, order='lex')
    # get univariate poly in u from groebner basis (last elimination poly, hopefully pure in u)
    uni = None
    for p in G.polys:
        pl = sp.Poly(p, f, u)
        if pl.degree(f)==0:
            uni = pl
    deg_u = uni.degree(u) if uni is not None else None
    print(name, " random pt:",x0,y0," groebner size:",len(G.polys)," pure-u poly degree:",deg_u)

import sympy as sp
x, y, L = sp.symbols('x y L')
def vA(f):
    P = sp.Poly(sp.expand(f), x, y)
    byd = {}
    for (i, j), co in P.terms():
        byd.setdefault(2*i+3*j, 0); byd[2*i+3*j] += co*L**(i+j)
    best=None
    for d, fd in byd.items():
        g = sp.Poly(sp.expand(fd.subs(L, L+1)), L)
        r = min(m[0] for m in g.monoms())
        val = -d+7*r
        best = val if best is None else min(best, val)
    return best, d
for a in range(0,6):
    for b in range(0,10):
        d = 2*b+6*a
        if d==0 or d>34: continue
        g = x**b*(y**2-x**3)**a
        v,_ = vA(g)
        if v>=0:
            print('a=%d b=%d weighted_deg=%d v_E=%d'%(a,b,d,v))

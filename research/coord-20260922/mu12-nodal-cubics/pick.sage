# Search small-integer representatives with the generic census: 21 singular points, scheme length 21
# (3 self-nodes + 18 transverse mutual nodes, no triple point); cusp variant: 21 points, length 22 (A_2 has Tjurina 2).
load('curves.sage')
import itertools
set_random_seed(1)
def good(cs, want_pts, want_len):
    fs = [implicit(p, q) for p, q in cs]
    ks = [q.lc()^2/p.lc()^3 for p,q in cs]
    if len(set(ks)) < 3: return False
    F = prod(fs); I = R.ideal([F, F.derivative(x), F.derivative(y)])
    return I.vector_space_dimension() == want_len and len(I.variety(QQbar)) == want_pts
def rnd(cusp=False):
    a = ZZ.random_element(1,3)*(-1)^ZZ.random_element(0,2); c = ZZ.random_element(-3,4)
    b = ZZ.random_element(1,4); d, g = ZZ.random_element(-3,4), ZZ.random_element(-3,4)
    e = 0 if cusp else ZZ.random_element(-3,4)
    if e == 0 and not cusp: e = 1
    return (a*t^2 + c, b*t^3 + d*t^2 + e*t + g)
for kind in ['cusp']:
    for trial in range(200):
        cs = [rnd(), rnd(), rnd(kind == 'cusp')]
        if good(cs, 21, 21 if kind=='gen' else 22):
            print(kind, cs); break

# pointpick.sage -- pick a rational point on a prime ideal Q of P = QQ[vars]: choose a maximal independent
# set of variables (Singular indepSet), substitute small random rationals, solve the 0-dim remainder over QQ.
from sage.all import *
import random

def rational_point(Q, tries=40, seed=0, avoid=None):
    P = Q.ring(); names = P.variable_names()
    S = Q._singular_()
    ind = S.indepSet()          # list of 0/1 flags
    free = [P.gen(i) for i in range(P.ngens()) if int(ind[i + 1]) == 1]
    random.seed(int(seed))
    for t in range(tries):
        vals = {v: QQ(random.choice([-3, -2, -1, 1, 2, 3])) for v in free}
        I2 = P.ideal(list(Q.gens()) + [v - vals[v] for v in free])
        if I2.dimension() != 0:
            continue
        V = I2.variety(QQ)
        for pt in V:
            if avoid is None or avoid(pt) != 0:
                return pt
    return None

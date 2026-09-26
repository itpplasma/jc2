# Cone pairs K_1 u K_2' = {y^r = x^s} u {y^r = 2^-s (x-1)^s} (kappa ratio 2^-s != 1) and single cones.
import sys
R.<x,y> = QQ[]
T.<t> = QQ[]
def implicit(p, q):
    S.<X,Y,tt> = QQ[]
    r = (p(tt) - X).resultant(q(tt) - Y, tt)
    f = R(r(x, y, 0)); return f / f.lc()
CONFIGS = {'m27': [(t^2, t^7), (2*t^2 + 1, t^7)], 'c27': [(t^2, t^7)],
           'm35': [(t^3, t^5), (2*t^3 + 1, t^5)], 'c35': [(t^3, t^5)]}
def setup(kind):
    cs = CONFIGS[kind]
    return [implicit(p, q) for p, q in cs], cs

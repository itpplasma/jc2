# emit q(t) = integral of (t^2-1)*h(t) with random small integer h, deg q = d
import random, sys
from fractions import Fraction as Fr
d, n, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)
for _ in range(n):
    h = [random.randint(-3,3) for _ in range(d-3)] + [1]      # h_0..h_{d-3}, monic
    qp = [0]*(d)                                               # coefficients of (t^2-1)h
    for i,c in enumerate(h):
        qp[i+2] += c; qp[i] -= c
    terms = []
    for i,c in enumerate(qp):
        if c: terms.append("(%s)*t^%d" % (Fr(c, i+1), i+1))
    print("+".join(terms))

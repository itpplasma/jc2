import sys, itertools, mv
from mv import mul, inv, pw, sign, orbits, ctype
from collections import Counter
d = int(sys.argv[1]); n = d + 2
m = tuple([1, 0] + list(range(2, n))); allp = list(itertools.permutations(range(n)))
for u in range(0, d):
    R = set(range(2 + u, n)); notR = set(range(n)) - R
    if 2*len(R) - n < 0: print('u', u, 'n_node<0: excluded by C126'); continue
    cusp = Counter()
    for V in allp:
        U = mul(m, V)
        if pw(U, d) != pw(V, d+1) or sign(U) != (-1)**(d+1) or sign(V) != (-1)**d: continue
        if len([k for k in R if U[k] == k and V[k] == k]) == 1:
            Lc = mul(pw(U, d), pw(m, -d*(d+1)))
            cusp[(ctype(U), ctype(V), {Lc[x] for x in R} == R)] += 1
    inf = Counter()
    for Y in allp:
        X = mul(m, Y)
        if pw(X, d+1) == pw(Y, d+2) and sign(X) == (-1)**d and sign(Y) == (-1)**(d+1): inf[(ctype(X), ctype(Y))] += 1
    nodes = set()
    for s in allp:
        a = mul(s, m, inv(s))
        if mul(m, a) == mul(a, m) and not ({s[x] for x in notR} & notR):
            nodes.add(min(s, mul(m, s), mul(s, m), mul(m, s, m)))
    print('d', d, 'u', u, '|R|', len(R), 'cusp', dict(cusp), 'inf', dict(inf), 'node classes', len(nodes))

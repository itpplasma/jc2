import sys; sys.path.insert(0, '.')
from oracle import *
def order(gens, n):
    idt = tuple(range(n)); seen = {idt}; fr = [idt]
    while fr:
        nf = []
        for x in fr:
            for p in gens:
                y = tuple(int(p[x[i]]) for i in range(n))
                if y not in seen: seen.add(y); nf.append(y)
        fr = nf
    return len(seen)
L4 = load_ext(R + 'w10r2-edge-r2-census/pres_L4.g')
L7 = load_ext(R + 'w10r2-edge-r2-census/pres_L7.g')
L5 = load_L5()
print('L5 relator lengths', [len(free_reduce(w)) for w in L5])
for name, rels in [('L4', L4), ('L7', L7), ('L5', L5)]:
    for (n, e) in [(5, 3), (5, 5), (6, 3), (6, 5), (6, 4)]:
        N, pre, raw, tr, C = search(rels, n, e)
        ords = sorted(set(order([C[0], C[j], C[k]], n) for j, k in tr))
        print(name, 'n=%d e=%d class=%d g2pre=%d raw=%d transitive=%d orders=%s' % (n, e, N, pre, raw, len(tr), ords))

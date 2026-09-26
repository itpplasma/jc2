"""w11r3 explicit local orbits (trefoil / T(2,5)); paths A and B from check_orbit."""
from check_orbit import comp, inv, pw, cycles, transitive, path_A, path_B
from itertools import permutations
def report(name, X, Y, P, Q, k):
    n = len(X); M = comp(pw(inv(Y), k), X)          # meridian y^-k x
    assert transitive([X, Y], n)
    ra = path_A(X, Y, M, P, Q)
    b1, tors, Mp = path_B(X, Y, [('y', -1)] * k + [('x', 1)], P, Q)
    print(name, 'n=%d m-type' % n, sorted((len(z) for z in cycles(Mp)), reverse=True),
          'c=%d N=%d 2g=%d cones=%s | pathB b1=%d tors=%s' % (ra['c'], ra['N'], ra['g2'], ra['cones'], b1, tors))
# fold cusp W=(z^3+wz,w): S_3 on 3 sheets
report('fold', (1, 0, 2), (1, 2, 0), 2, 3, 1)
# A_4 map: darts 0..3, edge (0,1), loop (2,3); rotation (0 2 3)(1)
report('A4 e=3', (1, 0, 3, 2), (2, 1, 3, 0), 2, 3, 1)
# planar map n=22: tree A-B-C, A:V1,V2  B:V3  C:V4,L ; each Vi = pendant + loop
darts = iter(range(22)); alpha = {}; rot = {}
def edge(u, v):
    d1, d2 = next(darts), next(darts); alpha[d1] = d2; alpha[d2] = d1
    rot.setdefault(u, []).append(d1); rot.setdefault(v, []).append(d2)
for u, v in (('A', 'B'), ('B', 'C'), ('A', 'V1'), ('A', 'V2'), ('B', 'V3'), ('C', 'V4'), ('C', 'L')):
    edge(u, v)
for V in ('V1', 'V2', 'V3', 'V4'): edge(V, V)
X = tuple(alpha[i] for i in range(22)); Y = [None] * 22
for v, ds in rot.items():
    assert len(ds) in (1, 3)
    for i, d in enumerate(ds): Y[d] = ds[(i + 1) % len(ds)]
report('map e=18', X, tuple(Y), 2, 3, 1)
# T(2,5) germ: search 5 points, x involution (2,2,1), y 5-cycle, m=y^-2 x of type (3,1,1)
y5 = (1, 2, 3, 4, 0)
for g in permutations(range(5)):
    x = comp(comp(inv(g), (1, 0, 3, 2, 4)), g)
    m = comp(pw(inv(y5), 2), x)
    if sorted(len(z) for z in cycles(m)) == [1, 1, 3]:
        print('T(2,5) rep x=', x); report('T25 e=3', x, y5, 2, 5, 2); break

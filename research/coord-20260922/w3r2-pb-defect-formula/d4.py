#!/usr/bin/env python3
"""d>=4 enumeration with u unramified removed sheets. Cusp images are reduced modulo
conjugation by C = Cent(m) cap Stab(R) (which preserves every admissibility condition,
b1(dW~) and c); each representative is weighted by its C-orbit size. (2.1) is solved
by meet-in-the-middle on node pairs. Delta_PB via mv.mv_b1 (MV over the graph of covers)."""
import sys, itertools, time, random
from collections import Counter
import mv, zb
from mv import mul, inv, pw, sign, orbits, ctype
d = int(sys.argv[1]); u = int(sys.argv[2]); N = d; n = d + 2; I = tuple(range(n))
t0 = time.time()
m = tuple([1, 0] + list(range(2, n))); R = set(range(2 + u, n)); notR = set(range(n)) - R
allp = list(itertools.permutations(range(n)))
Cg = [g for g in allp if mul(g, m) == mul(m, g) and {g[x] for x in R} == R]
conj = lambda g, p: mul(inv(g), p, g)
cusp = []
for V in allp:
    U = mul(m, V)
    if pw(U, d) != pw(V, d+1) or sign(U) != (-1)**(d+1) or sign(V) != (-1)**d: continue
    if len([k for k in R if U[k] == k and V[k] == k]) != 1: continue
    Lc = mul(pw(U, d), pw(m, -d*(d+1)))
    if {Lc[x] for x in R} == R: cusp.append((U, V))
reps = {}
for (U, V) in cusp:
    key = min((conj(g, U), conj(g, V)) for g in Cg); reps[key] = reps.get(key, 0) + 1
inf = []
for Y in allp:
    X = mul(m, Y)
    if pw(X, d+1) == pw(Y, d+2) and sign(X) == (-1)**d and sign(Y) == (-1)**(d+1): inf.append((X, Y))
nodes = {}
for s in allp:
    a = mul(s, m, inv(s))
    if mul(m, a) == mul(a, m) and not ({s[x] for x in notR} & notR):
        nodes[min(s, mul(m, s), mul(s, m), mul(m, s, m))] = mul(a, inv(s), m, s)
nodes = sorted(nodes.items()); half = N // 2
def prodmap(k):
    D = {}
    for tup in itertools.product(range(len(nodes)), repeat=k):
        p = I
        for t in tup: p = mul(p, nodes[t][1])
        D.setdefault(p, []).append(tup)
    return D
L = prodmap(half); Rm = prodmap(N - half)
print(f'd={d} u={u} |R|={len(R)} |C|={len(Cg)} cusp {len(cusp)} -> {len(reps)} reps; inf {len(inf)}; node classes {len(nodes)}', flush=True)
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 0); SAMPLE = len(sys.argv) > 3
if SAMPLE: random.shuffle(inf)
zrej = Counter()
hist = Counter(); nact = 0; wtot = 0; zero = 0
class TimeoutError_(Exception): pass
try:
  for (U, V), w in sorted(reps.items()):
      Lc = mul(pw(U, d), pw(m, -d*(d+1)))
      for (X, Y) in inf:
          need = mul(inv(Lc), mul(pw(X, d+1), pw(m, -(d+1)*(d+2))), pw(m, 2*N))
          items = list(L.items())
          if SAMPLE: random.shuffle(items); items = items[:40]
          for p, lt in items:
              rt = Rm.get(mul(inv(p), need))
              if not rt: continue
              for a in lt:
                  for b in (rt if not SAMPLE else rt[:2]):
                      S = [nodes[t][0] for t in a + b]
                      if len(orbits([m, U, V, X, Y] + S, range(n))) != 1: continue
                      Lc_ = mul(pw(U, d), pw(m, -d*(d+1)))
                      GP = [m, Lc_] + [mul(s_, m, inv(s_)) for s_ in S] + [mul(inv(s_), m, s_) for s_ in S]
                      ok, why = zb.zb_ok(d, n, m, U, V, R, GP)
                      if not ok: zrej[why] += w; continue
                      b1, info = mv.mv_b1(d, N, n, m, U, V, X, Y, S, closed_check=False)
                      c = mv.tube_c(d, N, m, U, S, R)
                      dev = b1 - (2*c + n*N - 1)
                      hist[(ctype(X), ctype(Y), c, info['kerdelta'], dev)] += w
                      nact += 1; wtot += w; zero += w*(dev == 0)
                      if time.time() - t0 > 105: raise TimeoutError
except TimeoutError:
    print('TIME CAP reached: partial run'); SAMPLE = True
print(('SAMPLED (not exhaustive) ' if SAMPLE or time.time()-t0 > 110 else 'EXHAUSTIVE ') + f'actions {wtot} ({nact} reps); PB passes {zero}; {round(time.time()-t0,1)} s')
print('rejected by (Z)/(B):', dict(zrej))
for k, v in sorted(hist.items()): print('   (X,Y,c,ker,dev)', k, v)

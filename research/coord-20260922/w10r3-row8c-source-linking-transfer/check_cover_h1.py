#!/usr/bin/env python3
"""PATH B (covering homology, no linking numbers).  w9r3 (N) leaf: degree-9 cover of the cable space
P_1 (type (2,3)), pi_1=<q,c,h | [h,q],[h,c], c^3 h^bp>, sheets Z/3xZ/3 (check_leaf.py model).
Target classes in H_1(E)=Z mu_1+Z mu_2 (coordinates = (lk K_1, lk K_2)):
  q = m_K = mu_1 = (1,0);  h = fibre = +K_1 direction = (r1 s1, s1 s2) = (6,9);  3c = -bp h.
Fills: retained meridian = lift of q (a_i = 0); cap meridian lambda = nu - b m with
  F(lambda) = l + (k-be) m_K = -h + 4 q  (w9r3 (S), l = -h), lift of word q^4 h^-1 (a_i = 1).
Compute H_1(filled leaf) from the cellular chain complex of the cover of the presentation complex
plus the three filling 2-cells, find the meridian of the outer torus, push it to H_1(E),
and compute the lattice Lambda = F_*(H_1(T~)) and the partner fibre degree o_2 of h_2=(9,6)."""
import itertools
from sympy import Matrix, gcd
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

N = 3
pts = [(i, f) for i in range(N) for f in range(N)]
idx = {p: n for n, p in enumerate(pts)}
GEN = ['q', 'c', 'h']

def build(bp, a):
    tau = [0, 0, (-bp) % 3]
    P = {'h': {(i, f): (i, (f + 1) % 3) for (i, f) in pts},
         'c': {(i, f): ((i + 1) % 3, (f + tau[i]) % 3) for (i, f) in pts},
         'q': {(i, f): (i, (f + a[i]) % 3) for (i, f) in pts}}
    return P

def edge(g, p):
    return GEN.index(g) * 9 + idx[p]

def lift(P, word, p0):
    """word = list of (gen, +-1); right action p -> P[g][p]; returns (chain vector, end point)."""
    v = [0] * 27
    p = p0
    inv = {g: {y: x for x, y in P[g].items()} for g in GEN}
    for g, s in word:
        if s == 1:
            v[edge(g, p)] += 1; p = P[g][p]
        else:
            p = inv[g][p]; v[edge(g, p)] -= 1
    return v, p

def W(s):  # 'q4 H1' style: list of tokens like ('q',4),('h',-1)
    out = []
    for g, n in s:
        out += [(g, 1 if n > 0 else -1)] * abs(n)
    return out

def gcd_det(vs):
    from math import gcd as g
    d = 0
    for u in vs:
        for v in vs:
            d = g(d, abs(u[0] * v[1] - u[1] * v[0]))
    return d

def lattice_member(vs, w):
    M = Matrix([list(v) for v in vs]).T
    from sympy.matrices.normalforms import hermite_normal_form
    H = hermite_normal_form(M)
    H = H[:, [j for j in range(H.shape[1]) if any(H[i, j] != 0 for i in range(2))]]
    sol = H.solve(Matrix(w)) if H.shape[1] == 2 else None
    return sol is not None and all(x.is_integer for x in sol)

def run(bp, a, verbose=False):
    P = build(bp, a)
    rel = [W([('h', 1), ('q', 1), ('h', -1), ('q', -1)]), W([('h', 1), ('c', 1), ('h', -1), ('c', -1)]),
           W([('c', 3), ('h', bp)])]
    R = []
    for r in rel:
        for p in pts:
            v, e = lift(P, r, p); assert e == p; R.append(v)
    # fills: inner tori = orbits of <q,h>; a_i=0 -> retained (meridian q), a_i=1 -> cap (q^4 h^-1)
    for i in range(3):
        word = W([('q', 1)]) if a[i] == 0 else W([('q', 4), ('h', -1)])
        v, e = lift(P, word, (i, 0)); assert e == (i, 0); R.append(v)
    # boundary map d1
    D1 = Matrix.zeros(9, 27)
    for g in GEN:
        for p in pts:
            D1[idx[P[g][p]], edge(g, p)] += 1; D1[idx[p], edge(g, p)] -= 1
    Rm = Matrix(R).T
    assert (D1 * Rm).is_zero_matrix
    # outer torus lattice at base point (0,0): (x,y) with (qc)^x h^y fixing it; basis via small search
    qo = [('q', 1), ('c', 1)]
    def outer_word(x, y):
        return (qo * x if x >= 0 else [(g, -s) for g, s in reversed(qo)] * (-x)) + [('h', 1 if y > 0 else -1)] * abs(y)
    L = [(x, y) for x in range(-15, 16) for y in range(-15, 16) if lift(P, outer_word(x, y), (0, 0))[1] == (0, 0)]
    # H_1(filled) rank check: cycles Z = ker d1 (rank 27-8=19), relations rank
    rk = Rm.rank()
    # kernel of H_1(T~)->H_1(filled) over Q: find (x,y) in L whose cycle is in span_Q(R)
    kern = []
    for (x, y) in L:
        if (x, y) == (0, 0) or gcd(x, y) != 1: continue
        v, _ = lift(P, outer_word(x, y), (0, 0))
        if Rm.row_join(Matrix(v)).rank() == rk: kern.append((x, y))
    # integral membership check (torsion-free quotient) via SNF of relations inside Z^27
    snf = smith_normal_form(Rm, domain=ZZ)
    diag = [snf[i, i] for i in range(min(snf.shape)) if snf[i, i] != 0]
    hq = (1, 0); hh = (6, 9); hc = (-bp * 2, -bp * 3)            # [c] = -bp h/3 = -bp (2,3)
    hqo = (hq[0] + hc[0], hq[1] + hc[1])
    img = lambda x, y: (x * hqo[0] + y * hh[0], x * hqo[1] + y * hh[1])
    return L, kern, diag, img, hqo

for bp in (1, 2):
    a = (0, 0, 1)
    L, kern, diag, img, hqo = run(bp, a)
    onT = hqo[0] % 3 == 0 and hqo[1] % 3 == 0
    print(f'bp={bp} a={a}: [q_out]={hqo} lies on T (in 3Z^2): {onT}; relation SNF nonunit invariants:',
          [d for d in diag if abs(d) != 1])
    if not onT: continue
    mer = [kv for kv in kern if abs(kv[0]) + abs(kv[1]) <= 30]
    print('  meridian candidates (q_out,h)-coords:', mer, ' images in H_1(E):', [img(*m) for m in mer])
    # Lambda = F_*(H_1(T~)) in (l_x,l_y) coords (image / 3); full-rank check, index, fibre orders
    Lam = [(img(x, y)[0], img(x, y)[1]) for (x, y) in L]
    assert all(u % 3 == 0 and v % 3 == 0 for u, v in Lam)
    Lam = [(u // 3, v // 3) for u, v in Lam]
    idxL = gcd_det(Lam)
    inL = lambda X, Y: (X, Y) in set(Lam) if abs(X) + abs(Y) < 9 else None
    def order(v):
        for t in range(1, 30):
            if lattice_member(Lam, (t * v[0], t * v[1])): return t
    print('  Lambda index', idxL, ' all in {y=3x mod 9}:', all((v - 3 * u) % 9 == 0 for u, v in Lam),
          ' o_1=ord(h_1)=', order((2, 3)), ' o_2=ord(h_2)=', order((3, 2)))
    for m in mer:
        X, Y = img(*m)[0] // 3, img(*m)[1] // 3
        print('  meridian image in (l_x,l_y):', (X, Y), ' int. with h_1:', -X * 3 + Y * 2,
              ' with h_2:', -X * 2 + Y * 3, ' with l_y:', -X * 1 + Y * 0)

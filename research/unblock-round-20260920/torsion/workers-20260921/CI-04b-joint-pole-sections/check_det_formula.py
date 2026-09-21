#!/usr/bin/env python3
"""Lemma 4.1 check: det(L) = -disc(L_0)/mu^2 with L_0 = <A, B_Q>^perp spanned by
corners, VF, E_i - E_1, E'_k - E'_1, E_j - m_c E_1 - n_c E'_1.  Tested on the
M1 and M2 joint resolutions (mu = 1, from check_controls_models.py data) and on
the first mu = 3 lattice-stage candidate of abstract_search.py (W=5, NMAX=9).
"""
import sys
import sympy as sp

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    if not cond:
        fails += 1


def lemma(name, diag, edges, roles, m, n, mu):
    r = len(diag)
    M = sp.zeros(r, r)
    for i, d in enumerate(diag):
        M[i, i] = d
    for a, b in edges:
        M[a, b] = M[b, a] = 1
    A = sp.Matrix(m)
    B = sp.Matrix(n)
    check('%s: A^2 = B^2 = 0, A.B = mu' % name,
          (A.T * M * A)[0] == 0 and (B.T * M * B)[0] == 0 and (A.T * M * B)[0] == mu)
    Ps = [i for i, x in enumerate(roles) if x == 'Ps']
    Qs = [i for i, x in enumerate(roles) if x == 'Qs']
    Dd = [i for i, x in enumerate(roles) if x == 'Dd']
    other = [i for i, x in enumerate(roles) if x in ('C', 'VF')]
    basis = []
    for i in other:
        v = sp.zeros(r, 1)
        v[i] = 1
        basis.append(v)
    for i in Ps[1:]:
        v = sp.zeros(r, 1)
        v[i], v[Ps[0]] = 1, -1
        basis.append(v)
    for k in Qs[1:]:
        v = sp.zeros(r, 1)
        v[k], v[Qs[0]] = 1, -1
        basis.append(v)
    for j in Dd:
        v = sp.zeros(r, 1)
        v[j] = 1
        mc = (M * A)[j]          # A.E_j = m_c
        nc = (M * B)[j]          # B.E_j = n_c
        v[Ps[0]] -= mc
        v[Qs[0]] -= nc
        basis.append(v)
    check('%s: basis vectors orthogonal to A and B_Q, rank r-2' % name,
          all((v.T * M * A)[0] == 0 and (v.T * M * B)[0] == 0 for v in basis) and len(basis) == r - 2)
    Bm = sp.Matrix.hstack(*basis)
    G = Bm.T * M * Bm
    disc0 = G.det()
    detL = M.det()
    print('   det(L) = %s, disc(L_0) = %s, -disc(L_0)/mu^2 = %s' % (detL, disc0, -disc0 / mu ** 2))
    check('%s: det(L) = -disc(L_0)/mu^2' % name, detL == -disc0 / mu ** 2)


# M1: order L,E1,E2,E3,E4 (from check_controls_models.py output)
lemma('M1', [-1, -2, -2, -2, -1], [(0, 2), (1, 2), (2, 3), (3, 4)],
      ['C', 'Qs', 'C', 'C', 'Ps'], [2, 1, 2, 1, 0], [1, 0, 1, 1, 1], 1)
# M2: order L,E1,E2,E3,E4,E5,E6,E7
lemma('M2', [-1, -2, -2, -3, -2, -2, -2, -1],
      [(0, 2), (1, 2), (2, 3), (3, 5), (4, 5), (5, 6), (6, 7)],
      ['C', 'C', 'C', 'C', 'Ps', 'C', 'C', 'Qs'],
      [2, 1, 2, 1, 0, 1, 1, 1], [4, 2, 4, 2, 1, 2, 1, 0], 1)
# mu = 3 candidate: C0,C1,C2,P1,P2,Q1,Q2,D
lemma('mu3-candidate', [-1, -3, -3, -2, -1, -2, -1, 2],
      [(0, 1), (0, 2), (0, 7), (2, 3), (2, 4), (1, 5), (1, 6)],
      ['C', 'C', 'C', 'Ps', 'Ps', 'Qs', 'Qs', 'Dd'],
      [3, 2, 1, 0, 0, 1, 2, 0], [3, 1, 2, 1, 2, 0, 0, 0], 3)
print('FAILS =', fails)
sys.exit(1 if fails else 0)

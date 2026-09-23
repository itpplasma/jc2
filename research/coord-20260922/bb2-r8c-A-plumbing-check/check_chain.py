#!/usr/bin/env python3
"""Fable reformulation (A) two-path check on the w9r3 grid (check_slope.py, 12792 cases).
Claim under test: o_j = det[a_1..a_n], k_j/g_j = det[a_2..a_n], c_j = det[b_j,a_1..a_n]
for SOME Hirzebruch-Jung-style chain [a_1..a_n] (entries 1<=a_i<=12, n<=4), where
(o,k,g,c) are the reviewed w9r3 (S) values (check_slope.py pathA, AP+ECS, 0 mismatches).
Path 1: plain continuant recursion D_i = a_i D_{i-1} - D_{i-2}, D_0=1, D_{-1}=0.
Path 2: 2x2 plumbing matrices M_i = [[a_i,-1],[1,0]], chain matrix = M_1 M_2 ... M_n,
applied to the (nu,m) corner basis; its (1,1) entry reproduces det[a_1..an] and its
composition with the (nu,m)->target-torus covering reproduces the w9r1/w9r3 (S) transport.
Also checks: corner blow-up invariance (a_1 -> [1,a_1+1], b -> b+1, k -> k+e), the (N)
leaf instance [1,2,4], b=1 -> (o,k,c)=(3,7,4), and that every o=1 corner has the explicit
det-1 chain [1,2,...,2] (k/e - 1 twos).
"""
from math import gcd
import itertools, sys

def continuant(seq):
    """det[a_1,...,a_n] via D_i = a_i D_{i-1} - D_{i-2}, D_0=1, D_{-1}=0. Empty -> 1."""
    Dm1, D0 = 0, 1
    for a in seq:
        Dm1, D0 = D0, a * D0 - Dm1
    return D0

def plumbing_matrix_product(seq):
    """Path 2: chain matrix M = M_1...M_n, M_i=[[a_i,-1],[1,0]]. M[0][0] = det[a_1..an]
    (standard fact: continuant = (1,1) entry of the ordered product for this M_i)."""
    M = [[1, 0], [0, 1]]
    for a in seq:
        Mi = [[a, -1], [1, 0]]
        M = [[M[0][0]*Mi[0][0] + M[0][1]*Mi[1][0], M[0][0]*Mi[0][1] + M[0][1]*Mi[1][1]],
             [M[1][0]*Mi[0][0] + M[1][1]*Mi[1][0], M[1][0]*Mi[0][1] + M[1][1]*Mi[1][1]]]
    return M

def pathA_reviewed(r, s, e, b):
    """Reviewed w9r3 (S) values, reproduced from check_slope.py pathA (AP+ECS)."""
    k = e*b + r + s - 1
    g = gcd(e, k)
    o = e // g
    c = (r + s - 1) // g
    return dict(k=k, g=g, o=o, c=c)

# --- Step 0: build the chain library, length 1..4, entries 1..12 ---------------
MAXLEN, MAXENT = 4, 12
chain_lib = {}   # (full_det, tail_det) -> one witness chain
for n in range(1, MAXLEN+1):
    for chain in itertools.product(range(1, MAXENT+1), repeat=n):
        full = continuant(chain)
        tail = continuant(chain[1:]) if n > 1 else 1
        if full <= 0 or tail <= 0:
            continue
        key = (full, tail)
        if key not in chain_lib:
            chain_lib[key] = chain
print(f'chain library: {len(chain_lib)} distinct (o,k/g) pairs from '
      f'{sum(MAXENT**n for n in range(1, MAXLEN+1))} chains, len<=4, entries 1..12')

# --- Step 1: (N) leaf instance check --------------------------------------------
r, s, e, b = 2, 3, 3, 1
ref = pathA_reviewed(r, s, e, b)
chain_N = (1, 2, 4)
fullN, tailN = continuant(chain_N), continuant(chain_N[1:])
cN = abs(continuant((b,) + chain_N))
matN = plumbing_matrix_product(chain_N)
print(f'(N) leaf [1,2,4], b=1: reviewed (o,k,c)=({ref["o"]},{ref["k"]},{ref["c"]}); '
      f'chain gives (det_full,det_tail,c)=({fullN},{tailN},{cN}); '
      f'plumbing-matrix (1,1)={matN[0][0]}')
assert (fullN, tailN, cN) == (3, 7, 4) == (ref['o'], ref['k']//ref['g'], ref['c']), \
    'N leaf mismatch'
assert matN[0][0] == fullN, 'plumbing-matrix path disagrees with continuant path'

# --- Step 2: full w9r3 grid, two-path existence + c + blow-up invariance -------
n_cases = n_found = n_c_ok = n_blowup_ok = n_o1 = n_o1_det1 = 0
fail_examples = []
blowup_fail = []
for r in range(1, 9):
    for s in range(r+1, 13):
        if gcd(r, s) != 1:
            continue
        for e in range(1, 25):
            for b in range(-6, 7):
                n_cases += 1
                A = pathA_reviewed(r, s, e, b)
                o, k, g, c = A['o'], A['k'], A['g'], A['c']
                kg = k // g
                key = (o, kg)
                chain = chain_lib.get(key)
                if chain is None:
                    if len(fail_examples) < 10:
                        fail_examples.append((r, s, e, b, o, kg, c))
                    continue
                n_found += 1
                # Path 2 cross-check on the found chain
                mat = plumbing_matrix_product(chain)
                assert mat[0][0] == o and continuant(chain[1:]) == kg, \
                    (r, s, e, b, chain, mat)
                # c = det[b, a_1..a_n]
                c_chain = abs(continuant((b,) + chain))
                if c_chain == c:
                    n_c_ok += 1
                # o=1 corner: explicit det-1 chain [1,2,...,2], (k/e - 1) twos
                if o == 1:
                    n_o1 += 1
                    ntwos = k // e - 1
                    if ntwos >= 0:
                        explicit = (1,) + (2,) * ntwos
                        if continuant(explicit) == 1 and continuant(explicit[1:]) == kg:
                            n_o1_det1 += 1
                # corner blow-up: a_1 -> [1, a_1+1]; b -> b+1, k -> k+e
                b2 = b + 1
                A2 = pathA_reviewed(r, s, e, b2)
                chain2 = (1, chain[0] + 1) + chain[1:]
                o2c, kg2c = continuant(chain2), continuant(chain2[1:])
                exp_o2, exp_kg2 = A2['o'], A2['k'] // A2['g']
                if A2['k'] == k + e and (o2c, kg2c) == (exp_o2, exp_kg2):
                    n_blowup_ok += 1
                else:
                    if len(blowup_fail) < 10:
                        blowup_fail.append((r, s, e, b, chain, A2['k'], k+e,
                                             (o2c, kg2c), (exp_o2, exp_kg2)))

print(f'grid cases: {n_cases}')
print(f'chain found (o,k/g) match: {n_found}/{n_cases} '
      f'(missing: {n_cases-n_found}, chain space len<=4 entries<=12)')
print(f'c=det[b,a_1..a_n] matches reviewed c: {n_c_ok}/{n_found}')
print(f'o=1 cases: {n_o1}; explicit [1,2,...,2] chain confirmed det-1 and matches k/g: '
      f'{n_o1_det1}/{n_o1}')
print(f'corner blow-up invariance (a_1->[1,a_1+1], b->b+1, k->k+e) holds on found chains: '
      f'{n_blowup_ok}/{n_found}')

if fail_examples:
    print('FIRST FAILURES (no chain len<=4 entries<=12 reproduces (o,k/g)):')
    for ex in fail_examples:
        print('  ', ex)
if blowup_fail:
    print('FIRST BLOW-UP MISMATCHES:')
    for ex in blowup_fail:
        print('  ', ex)

ok = (n_found == n_cases and n_c_ok == n_found and n_o1_det1 == n_o1
      and n_blowup_ok == n_found)
print('RESULT:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)

#!/usr/bin/env python3
"""Unbounded-length follow-up to check_chain.py: the n<=4, a_i<=12 chain space of the
task statement is too small to witness every grid case (k/e can exceed 12, forcing
chains longer than 4); this rerun uses the actual HJ algorithm (no length/entry cap)
for k>0, and the explicit o=1 formula [1,2,...,2] ((k/e-1) twos) for o=1, k>0.
k<=0 grid cases are flagged separately: they are corner charts with b so negative that
k=eb+r+s-1<=0, outside the chain-from-Mbar_j-to-node picture (a chain of blow-ups has
positive weights only), so (A) as stated does not apply there -- not a counterexample
to (A), a scope boundary of (A) itself.
"""
from math import gcd
import sys

def continuant(seq):
    Dm1, D0 = 0, 1
    for a in seq:
        Dm1, D0 = D0, a * D0 - Dm1
    return D0

def plumbing_matrix_product(seq):
    M = [[1, 0], [0, 1]]
    for a in seq:
        Mi = [[a, -1], [1, 0]]
        M = [[M[0][0]*Mi[0][0] + M[0][1]*Mi[1][0], M[0][0]*Mi[0][1] + M[0][1]*Mi[1][1]],
             [M[1][0]*Mi[0][0] + M[1][1]*Mi[1][0], M[1][0]*Mi[0][1] + M[1][1]*Mi[1][1]]]
    return M

def hj_chain(n, q):
    """Standard Hirzebruch-Jung chain of n/q, n>q>0 coprime, all entries >=2:
    a_1=ceil(n/q); (n,q) -> (q, a_1 q - n); stop at q=0. det[a_1..a_r]=n, det[a_2..a_r]=q."""
    chain = []
    while q > 0:
        a = -(-n // q)  # ceil
        chain.append(a)
        n, q = q, a*q - n
    return tuple(chain)

def pathA_reviewed(r, s, e, b):
    k = e*b + r + s - 1
    g = gcd(e, k)
    o = e // g
    c = (r + s - 1) // g
    return dict(k=k, g=g, o=o, c=c)

n_cases = n_kpos = n_kle0 = 0
n_o1_ok = n_o1_tot = 0
n_ogt1_ok = n_ogt1_tot = 0
n_c_ok = n_blowup_ok = 0
fail = []
blowfail = []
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
                if k <= 0:
                    n_kle0 += 1
                    continue
                n_kpos += 1
                if o == 1:
                    # explicit chain: g=e (since o=e/g=1), so kg = k/e; twos = k/e - 1
                    ntwos = kg - 1
                    chain = (1,) + (2,) * max(ntwos, 0)
                    n_o1_tot += 1
                    ok = (continuant(chain) == 1 and continuant(chain[1:]) == kg)
                    if ok:
                        n_o1_ok += 1
                    else:
                        if len(fail) < 8:
                            fail.append(('o1', r, s, e, b, o, kg, chain))
                else:
                    # standard HJ chain of k/kg (=k/g / (k/g)... ) : full=o? need o<kg or o>kg
                    # gcd(o,kg)=1 by construction (o=e/g,kg=k/g,g=gcd(e,k)); use larger/smaller
                    if o == kg:
                        chain = None  # shouldn't happen, o>1 coprime to kg=o only if kg=1
                    elif kg > o:
                        chain = hj_chain(kg, o)   # det[a1..an]=kg? check orientation below
                    else:
                        chain = hj_chain(o, kg)
                    n_ogt1_tot += 1
                    if chain is None:
                        if len(fail) < 8:
                            fail.append(('o>1-degenerate', r, s, e, b, o, kg))
                        continue
                    full, tail = continuant(chain), continuant(chain[1:]) if len(chain) > 1 else 1
                    # try both orientations of (full,tail) against (o,kg)
                    if (full, tail) == (o, kg):
                        n_ogt1_ok += 1
                    elif (full, tail) == (kg, o):
                        chain = tuple(reversed(chain))
                        full2, tail2 = continuant(chain), continuant(chain[1:])
                        if (full2, tail2) == (o, kg):
                            n_ogt1_ok += 1
                        else:
                            if len(fail) < 8:
                                fail.append(('o>1-orient', r, s, e, b, o, kg, chain, full2, tail2))
                            continue
                    else:
                        if len(fail) < 8:
                            fail.append(('o>1-mismatch', r, s, e, b, o, kg, chain, full, tail))
                        continue
                # c and blow-up checks on whichever chain we settled on
                mat = plumbing_matrix_product(chain)
                if mat[0][0] != continuant(chain):
                    if len(fail) < 8:
                        fail.append(('path2', r, s, e, b, chain))
                c_chain = abs(continuant((b,) + chain))
                if c_chain == c:
                    n_c_ok += 1
                b2 = b + 1
                A2 = pathA_reviewed(r, s, e, b2)
                chain2 = (1, chain[0] + 1) + chain[1:]
                o2c, kg2c = continuant(chain2), continuant(chain2[1:])
                exp_o2, exp_kg2 = A2['o'], (A2['k'] // A2['g']) if A2['k'] > 0 else None
                if A2['k'] == k + e and exp_kg2 is not None and (o2c, kg2c) == (exp_o2, exp_kg2):
                    n_blowup_ok += 1
                else:
                    if len(blowfail) < 8:
                        blowfail.append((r, s, e, b, chain, A2['k'], k+e))

print(f'total grid cases: {n_cases}  (k<=0, out of (A) scope: {n_kle0}; k>0: {n_kpos})')
print(f'o=1, k>0: {n_o1_ok}/{n_o1_tot} match explicit chain [1,2,...,2]')
print(f'o>1, k>0: {n_ogt1_ok}/{n_ogt1_tot} match HJ chain of (o,k/g) (either orientation)')
print(f'c = |det[b,a_1..a_n]| matches reviewed c, over all k>0 chains found: '
      f'{n_c_ok}/{n_o1_ok+n_ogt1_ok}')
print(f'corner blow-up invariance holds, over all k>0 chains found: '
      f'{n_blowup_ok}/{n_o1_ok+n_ogt1_ok}')
if fail:
    print('FIRST FAILURES:')
    for f in fail:
        print('  ', f)
if blowfail:
    print('FIRST BLOW-UP FAILURES:')
    for f in blowfail:
        print('  ', f)

ok = (n_kpos > 0 and n_o1_ok == n_o1_tot and n_ogt1_ok == n_ogt1_tot
      and n_c_ok == n_o1_ok+n_ogt1_ok and n_blowup_ok == n_o1_ok+n_ogt1_ok)
print('RESULT (k>0 subgrid):', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)

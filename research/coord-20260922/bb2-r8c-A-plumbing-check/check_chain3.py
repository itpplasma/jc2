#!/usr/bin/env python3
"""Corrected general chain construction for o>1 (check_chain2.py's naive
minimal-chain-plus-reversal ansatz was wrong; this uses the actual duality:
for coprime p>q>0, chain'=(1,)+reverse(hj_chain(p,q*)) where q*=(p-o)^{-1} mod p
gives (det_full,det_tail)=(o,p) when o<p; for o>kg, the plain minimal chain works.
k<=0 grid cells remain flagged out-of-scope (b too negative: k=eb+r+s-1<=0, no
blow-up chain has non-positive total weight)."""
from math import gcd
import sys

def continuant(seq):
    Dm1, D0 = 0, 1
    for a in seq:
        Dm1, D0 = D0, a * D0 - Dm1
    return D0

def hj_chain(n, q):
    chain = []
    while q > 0:
        a = -(-n // q)
        chain.append(a)
        n, q = q, a*q - n
    return tuple(chain)

def find_chain(o, kg):
    """Return a chain with det_full=o, det_tail=kg (o,kg coprime, both >=1)."""
    if kg == 1:
        return (o,)  # length-1 chain, tail=1 by convention
    if o == 1:
        return (1,) + (2,) * (kg - 1)  # explicit o=1 chain, w9r3 s.3 / task checkpoint
    if o > kg:
        return hj_chain(o, kg)
    # o < kg: chain = (1,) + reverse(hj_chain(kg, qstar)), qstar = (kg-o)^{-1} mod kg
    qstar = pow(kg - o, -1, kg)
    base = hj_chain(kg, qstar)
    return (1,) + tuple(reversed(base))

def pathA_reviewed(r, s, e, b):
    k = e*b + r + s - 1
    g = gcd(e, k)
    o = e // g
    c = (r + s - 1) // g
    return dict(k=k, g=g, o=o, c=c)

n_cases = n_kle0 = n_kpos = n_ok = n_c_ok = n_blowup_ok = 0
fail, blowfail = [], []
for r in range(1, 9):
    for s in range(r+1, 13):
        if gcd(r, s) != 1:
            continue
        for e in range(1, 25):
            for b in range(-6, 7):
                n_cases += 1
                A = pathA_reviewed(r, s, e, b)
                o, k, g, c = A['o'], A['k'], A['g'], A['c']
                if k <= 0:
                    n_kle0 += 1
                    continue
                n_kpos += 1
                kg = k // g
                chain = find_chain(o, kg)
                full, tail = continuant(chain), (continuant(chain[1:]) if len(chain) > 1 else 1)
                if (full, tail) == (o, kg):
                    n_ok += 1
                else:
                    if len(fail) < 8:
                        fail.append((r, s, e, b, o, kg, chain, full, tail))
                    continue
                c_chain = abs(continuant((b,) + chain))
                if c_chain == c:
                    n_c_ok += 1
                else:
                    if len(fail) < 8:
                        fail.append(('c-mismatch', r, s, e, b, chain, c, c_chain))
                b2 = b + 1
                A2 = pathA_reviewed(r, s, e, b2)
                chain2 = (1, chain[0] + 1) + chain[1:]
                o2c = continuant(chain2)
                kg2c = continuant(chain2[1:])
                if A2['k'] > 0:
                    exp_o2, exp_kg2 = A2['o'], A2['k'] // A2['g']
                    if A2['k'] == k + e and (o2c, kg2c) == (exp_o2, exp_kg2):
                        n_blowup_ok += 1
                    else:
                        if len(blowfail) < 8:
                            blowfail.append((r, s, e, b, chain, (o2c, kg2c), (exp_o2, exp_kg2)))
                else:
                    n_blowup_ok += 1  # target cell out of (A)'s k>0 scope; nothing to check

print(f'total grid cases: {n_cases} (k<=0 out of (A) scope: {n_kle0}; k>0: {n_kpos})')
print(f'chain construction reproduces (o,k/g) for every k>0 case: {n_ok}/{n_kpos}')
print(f'c=|det[b,a_1..a_n]| matches reviewed c: {n_c_ok}/{n_ok}')
print(f'corner blow-up invariance holds: {n_blowup_ok}/{n_ok}')
# (N) leaf sanity re-check with the general constructor
ref = pathA_reviewed(2, 3, 3, 1)
chN = find_chain(ref['o'], ref['k']//ref['g'])
print('(N) leaf general-constructor chain:', chN, '-> (o,k/g)=',
      (continuant(chN), continuant(chN[1:])), 'reviewed', (ref['o'], ref['k']//ref['g']))
if fail:
    print('FIRST FAILURES:')
    for f in fail:
        print('  ', f)
if blowfail:
    print('FIRST BLOW-UP FAILURES:')
    for f in blowfail:
        print('  ', f)
ok = (n_ok == n_kpos and n_c_ok == n_ok and n_blowup_ok == n_ok)
print('RESULT (k>0 subgrid, general constructor):', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)

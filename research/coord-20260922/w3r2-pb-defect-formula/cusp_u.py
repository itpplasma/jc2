#!/usr/bin/env python3
"""Cusp classification for u>0 (proof.md section 3): transitive <U,V> on k=|R|+1 points,
m=UV^-1 a transposition, U^d=V^(d+1), signs; then the local link of the point x over the
cusp (branched cover of S^3 along T(d,d+1), relator m^2) must be a QHS (Theorem A)."""
import sys, itertools, flint
from mv import mul, inv, pw, sign, orbits, ctype
def b1_branched(U, V, d, k):
    # covering 2-complex of <U,V | U^d V^-(d+1), (U V^-1)^2>, sheets 0..k-1, right action
    P = {'U': U, 'V': V}; Pi = {g: inv(p) for g, p in P.items()}; gi = {'U': 0, 'V': 1}
    rels = [[('U', 1)]*d + [('V', -1)]*(d+1), [('U', 1), ('V', -1)]*2]; rows = []
    for r in rels:
        for x in range(k):
            row = [0]*(2*k); c = x
            for g, e in r:
                if e > 0: row[gi[g]*k + c] += 1; c = P[g][c]
                else: c = Pi[g][c]; row[gi[g]*k + c] -= 1
            assert c == x; rows.append(row)
    return 2*k - (k - 1) - flint.fmpz_mat(rows).rank()
for d in range(2, int(sys.argv[1]) + 1):
    for u in range(0, d):
        k = d + 1 - u
        if 2*(d - u) - (d + 2) < 0: continue            # C126: n_node = 2|R|-mu >= 0
        m = tuple([1, 0] + list(range(2, k))); sols = {}
        for V in itertools.permutations(range(k)):
            U = mul(m, V)
            if pw(U, d) != pw(V, d+1) or len(orbits([U, V], range(k))) != 1: continue
            if sign(U) != (-1)**(d+1) or sign(V) != (-1)**d: continue
            key = (ctype(U), ctype(V), b1_branched(U, V, d, k)); sols[key] = sols.get(key, 0) + 1
        print(f'd={d} u={u} k={k}:', sols if sols else 'none')

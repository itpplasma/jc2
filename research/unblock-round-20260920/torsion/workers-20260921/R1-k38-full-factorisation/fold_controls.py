#!/usr/bin/env python3
# fold_controls.py -- fibre-level (F_n) certificates by Stallings folding, run in data/: the (1.1) words with trivial
# base loops for every sheet common to all bad clusters, and the mutations (far basing, single groups, wrong frames).
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artin import *
def words(pcs, j0, vmode='tube'):
    gens = []
    for pc in pcs:
        v = pc['v'][pc['S'].index(j0)] if vmode == 'tube' else []
        gens += [conj(inv(v), x) for x in pc['X']]
    return gens
for name in ['K38n', 'c295', 'R295']:
    d = json.load(open(f'{name}_cert.json')); n = d['n']
    bad = [pc for pc in d['pieces'] if pc['expsum'] >= 3]
    common = [j for j in range(1, n + 1) if all(j in pc['S'] for pc in bad)]
    print(f"{name}: n={n} bad clusters {[pc['S'] for pc in bad]} sheets common to all bad clusters: {common}")
    for j0 in common:
        g = words(bad, j0); print(f"   j0={j0} (1.1) tube words, trivial base loops: index in F_{n} (Stallings): {index_in_free_group(n, g)}   words {g}")
        g = words(bad, j0, 'far'); print(f"   j0={j0} MUTATION far-based factors (v dropped): index in F_{n}: {index_in_free_group(n, g)}")
d = json.load(open('K38n_cert.json')); bad = [pc for pc in d['pieces'] if pc['expsum'] >= 3]; A8, A2 = bad
K8 = words([A8], 3); K2_3 = words([A2], 3); K2_1 = words([A2], 1)
print("K38n MUTATION mixed frames K_A8^(3) + K_A2^(1): index in F_3:", index_in_free_group(3, K8 + K2_1), " words", K8 + K2_1)
print("K38n MUTATION K_A8^(3) alone: index in F_3:", index_in_free_group(3, K8), "; K_A2^(3) alone:", index_in_free_group(3, K2_3))
for u in ([1], [1, 2], [-1, 3], [2, 1]):
    print(f"K38n MUTATION wrong frame, K_A2^(3) conjugated by u={u}: index in F_3:", index_in_free_group(3, K8 + [conj(u, x) for x in K2_3]))
json.dump(dict(K_A8_j0_3=K8, K_A2_j0_3=K2_3, K_A2_j0_1=K2_1), open('K38n_words.json', 'w'))
print("fold sanity: <g1,g2,g3> in F_3:", index_in_free_group(3, [[1], [2], [3]]), "; <g1^2,g2,g3,g1g2g1^-1,g1g3g1^-1> (expect 2):", index_in_free_group(3, [[1, 1], [2], [3], [1, 2, -1], [1, 3, -1]]),
      "; <g1,g2> in F_3 (expect infinite=None):", index_in_free_group(3, [[1], [2]]), "; <g1^3,g2,g1g2g1^-1,g1^2g2g1^-2> in F_2 (expect 3):", index_in_free_group(2, [[1, 1, 1], [2], [1, 2, -1], [1, 1, 2, -1, -1]]))

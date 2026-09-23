"""State-checkpointed per-branch cascade (no replay).  Each job < 120 s.
usage: python3 chunk2.py FAMILY LAYER I0 I1 LSTOP
  FAMILY in {cell88, cell88e2}.  Reads ck2/FAMILY_L{LAYER-1}.jsonl (branch states after
  layers 0..LAYER-1; LAYER=0 starts from the root), solves layer LAYER for parents
  I0..I1-1, appends child states to ck2/FAMILY_L{LAYER}.jsonl.
A state = closed substitution map + residual equations + inequations + recipe.
Expansion caches are rebuilt (correct: substitution is a ring homomorphism and
T_layer applies it at the end).
"""
import sys, json, time, os
import target
from solver2 import State, solve_layer
from tree import live_count

fam, L, i0, i1, Lstop = sys.argv[1], *map(int, sys.argv[2:6])
mk = {'cell88': lambda: target.mk88(Lstop=Lstop),
      'cell88e2': lambda: target.mk88_empty_lines(2, Lstop=Lstop)}[fam]()
os.makedirs('ck2', exist_ok=True)
enc = lambda h: [[[int(e) for e in m], int(c)] for m, c in h.to_dict().items()]

def load(d):
    S = State(mk())
    C = S.C
    dec = lambda x: C.ctx.from_dict({tuple(m): c for m, c in x})
    C.subs = {n: dec(v) for n, v in d['subs'].items()}
    S.resid = [dec(x) for x in d['resid']]
    S.ne = [dec(x) for x in d['ne']]
    S.recipe = [tuple(x) for x in d['recipe']]
    return S

def dump(S, parent):
    return json.dumps({'parent': parent, 'live': live_count(S, L + 1),
                       'nresid': len(S.resid), 'nne': len(S.ne),
                       'subs': {n: enc(v) for n, v in S.C.subs.items()},
                       'resid': [enc(f) for f in S.resid],
                       'ne': [enc(h) for h in S.ne], 'recipe': S.recipe})

if L == 0:
    parents = [None]
else:
    parents = [json.loads(l) for l in open('ck2/%s_L%d.jsonl' % (fam, L - 1))]
out = open('ck2/%s_L%d.jsonl' % (fam, L), 'a')
t0 = time.time()
for bi in range(i0, min(i1, len(parents))):
    S = State(mk()) if parents[bi] is None else load(parents[bi])
    eqs, jc = S.C.constraints(L)
    kids = solve_layer(S, eqs)
    for K in kids:
        out.write(dump(K, bi) + "\n")
    out.flush()
    print('L', L, 'branch', bi, 'children', len(kids), 'live',
          [live_count(K, L + 1) for K in kids], 'resid', [len(K.resid) for K in kids],
          round(time.time() - t0, 1), flush=True)

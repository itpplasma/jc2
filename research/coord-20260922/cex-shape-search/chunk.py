"""Resumable per-branch cascade for cell88 (chunks < 120 s).
usage: python3 chunk.py LAYER I0 I1 LSTOP
  reads  ck/cell88_L{LAYER-1}.jsonl (branch recipes surviving layers 0..LAYER-1;
         LAYER=0 starts from the root), replays branches I0..I1-1 (no branching
         on replay: recipe equations/inequations are loaded first), solves
         layer LAYER, appends children to ck/cell88_L{LAYER}.jsonl.
"""
import sys, json, time, os
import target
from solver2 import State, solve_layer
from tree import live_count

L, i0, i1, Lstop = map(int, sys.argv[1:5])
os.makedirs('ck', exist_ok=True)
mk = target.mk88(Lstop=Lstop)
if L == 0:
    recipes = [[]]
else:
    recipes = [json.loads(l)['recipe'] for l in open('ck/cell88_L%d.jsonl' % (L - 1))]
out = open('ck/cell88_L%d.jsonl' % L, 'a')
t0 = time.time()
for bi in range(i0, min(i1, len(recipes))):
    rec = recipes[bi]
    S = State(mk())
    C = S.C
    dec = lambda d: C.ctx.from_dict({tuple(m): c for m, c in d})
    S.ne = [dec(d) for k, d in rec if k == 'ne']
    S.recipe = [tuple(x) for x in rec]
    first = [dec(d) for k, d in rec if k == 'eq']
    ok = True
    for LL in range(L):
        eqs, jc = C.constraints(LL)
        kids = solve_layer(S, (first if LL == 0 else []) + eqs)
        if len(kids) != 1:
            print('REPLAY-SPLIT', bi, LL, len(kids)); ok = False; break
        S = kids[0]
    if not ok:
        continue
    eqs, jc = C.constraints(L) if L > 0 else (first + C.constraints(0)[0], None)
    kids = solve_layer(S, eqs)
    for K in kids:
        out.write(json.dumps({'parent': bi, 'live': live_count(K, L + 1),
                              'resid': len(K.resid), 'nne': len(K.ne),
                              'recipe': K.recipe}) + "\n")
    out.flush()
    print('branch', bi, 'children', len(kids), 'live', [live_count(K, L + 1) for K in kids],
          round(time.time() - t0, 1), flush=True)

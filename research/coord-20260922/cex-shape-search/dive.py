"""Greedy dive: follow one factor choice at every split; report depth/time."""
import sys, time, json
from target import mk88
from solver import Branch
pick = int(sys.argv[1]) if len(sys.argv) > 1 else 0
tl = float(sys.argv[2]) if len(sys.argv) > 2 else 100
t = time.time()
choices = []
mk = mk88()
while time.time() - t < tl:
    B = Branch(mk, eqs0=choices); C = B.C
    if B.init_status[0] == 'dead':
        print('dead at init', len(choices)); break
    if B.init_status[0] == 'branch':
        g = B.init_status[1][min(pick, len(B.init_status[1]) - 1)]
        choices.append(sorted((list(m), int(c)) for m, c in g.to_dict().items())); continue
    done = True
    for L in range(C.last_layer() + 1):
        if time.time() - t > tl: done = None; break
        eqs, jc = C.constraints(L)
        st = B.reduce_all(eqs)
        print(L, len(choices), 'neq', len(eqs), 'subs', len(C.subs), 'resid', len(B.resid),
              'live', len(B.live_vars(L + 1)), st[0], round(time.time() - t, 1), flush=True)
        if st[0] == 'dead':
            print('DEAD', L); done = False; break
        if st[0] == 'branch':
            g = st[1][min(pick, len(st[1]) - 1)]
            print('  split', [str(h)[:70] for h in st[1]], '-> pick', str(g)[:70])
            choices.append(sorted((list(m), int(c)) for m, c in g.to_dict().items()))
            done = False; break
    if done is None or done: break

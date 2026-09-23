"""Run the layer solver on the control shapes; print verdict per shape."""
import sys, time
from controls import SHAPES, full_supp, P_MOD
from lcascade import Cascade
from run_cascade import dfs

def mk_for(name):
    al, be, r, s, rho, fz = SHAPES[name]
    top = (r * al, r * be)
    return lambda: Cascade(al, be, r, s, full_supp(r * (al + be), top), rho,
                           p=P_MOD, fixed_zero=fz)

for name in sys.argv[1:]:
    t = time.time()
    mk = mk_for(name)
    Lmax = mk().last_layer()
    out, stack = dfs(mk, Lmax, "logs/controls_%s.jsonl" % name, tlimit=100)
    verdicts = {}
    for ch, st, info in out:
        verdicts[st if not st.startswith('split') else 'split'] = \
            verdicts.get(st if not st.startswith('split') else 'split', 0) + 1
    cons = [o for o in out if o[1] == 'CONSISTENT']
    print("%s: branches=%d %s open=%d  (%.1fs)%s" % (name, len(out), verdicts,
          len(stack), time.time() - t,
          ("  e.g. " + str(cons[0][2])[:150]) if cons else ""))

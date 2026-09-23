"""Layer-synchronous branching cascade: layer table + verdict.
usage: python3 tree.py SHAPE [Lstop] [tlimit]   SHAPE in controls.SHAPES or cell88/cell36
"""
import sys, time, json
from lcascade import Cascade
from solver2 import State, solve_layer, solve_layer_gb
from singular_io import poly_str, run_singular
import controls, target, os
USE_GB = os.environ.get("CASCADE_GB", "0") == "1"

def factory(name, Lstop=None):
    if name == 'cell88':
        return target.mk88(Lstop=Lstop)
    if name == 'cell88e2':
        return target.mk88_empty_lines(2, Lstop=Lstop)
    if name == 'cell36':
        return target.mk36()
    al, be, r, s, rho, fz = controls.SHAPES[name]
    top = (r * al, r * be)
    return lambda: Cascade(al, be, r, s, controls.full_supp(r * (al + be), top),
                           rho, p=controls.P_MOD, fixed_zero=fz)

def live_count(S, L):
    C = S.C
    n = sum(1 for (a, b), i in C.pv.items()
            if C.vtop - (C.rho[0] * a + C.rho[1] * b) < L and C.names[i] not in C.subs)
    n += sum(1 for t, i in C.cv.items()
             if (C.s - t) * C.vM < L and C.names[i] not in C.subs)
    return n

def final_verdict(S, J):
    """J != 0 locus of the branch: 'EMPTY' / 'NONEMPTY' / 'UNKNOWN'."""
    C = S.C
    if J is None:
        return 'EMPTY'
    J = C.apply_subs(J)
    if J.is_zero():
        return 'EMPTY'
    for h in S.ne:
        pass
    if not S.resid and not S.ne:
        return 'NONEMPTY'
    nv = len(C.names)
    ne = [poly_str(C.apply_subs(h), nv) for h in S.ne]
    prod = "*".join("(%s)" % x for x in [poly_str(J, nv)] + ne)
    I = ",".join(poly_str(f, nv) for f in S.resid) or "0"
    s = ("ring R = %d, (v(1..%d), w), dp;\nideal K = %s, (%s)*w - 1;\n" % (C.p, nv, I, prod) +
         "K = std(K); print(\"EMPTY \" + string((size(K) == 1) and (K[1] == 1)));\n")
    out = run_singular(s, timeout=60)
    if "EMPTY 1" in out:
        return 'EMPTY'
    if "EMPTY 0" in out:
        return 'NONEMPTY'
    return 'UNKNOWN'

def run(name, Lstop=None, tlimit=110, log=None):
    t0 = time.time()
    mk = factory(name, Lstop)
    C0 = mk()
    Lmax = C0.last_layer()
    Lstop = Lmax if Lstop is None else min(Lstop, Lmax)
    states = [State(C0)]
    J = {}
    rows = []
    for L in range(0, Lstop + 1):
        new = []
        for S in states:
            eqs, jc = S.C.constraints(L)
            if jc is not None:
                J[id(S)] = jc
            kids = (solve_layer_gb if USE_GB else solve_layer)(S, eqs)
            for K in kids:
                if jc is not None:
                    J[id(K)] = jc
            new += kids
        states = new
        lv = [live_count(S, L + 1) for S in states]
        rs = [len(S.resid) for S in states]
        row = {'L': L, 'branches': len(states), 'live_min': min(lv) if lv else None,
               'live_max': max(lv) if lv else None, 'resid_max': max(rs) if rs else None,
               't': round(time.time() - t0, 1)}
        rows.append(row)
        if log:
            log.write(json.dumps(row) + "\n"); log.flush()
        if not states or time.time() - t0 > tlimit:
            break
    verdict = None
    if rows and rows[-1]['L'] == Lmax:
        vs = [final_verdict(S, J.get(id(S))) for S in states]
        verdict = {v: vs.count(v) for v in set(vs)}
    return rows, verdict, states

if __name__ == "__main__":
    name = sys.argv[1]
    Lstop = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != '-' else None
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 100
    with open("logs/tree_%s.jsonl" % name, "w") as log:
        rows, verdict, states = run(name, Lstop, tl, log)
    last = rows[-1]
    print(name, "reached layer", last['L'], "branches", last['branches'],
          "live", last['live_min'], "-", last['live_max'], "t", last['t'], "verdict", verdict)

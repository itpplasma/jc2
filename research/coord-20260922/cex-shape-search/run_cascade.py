"""DFS driver: layer table + verdict for one shape.

A branch is replayed from scratch with its branching choices (all exact), so
no state copying is needed.  Output: one line per (branch, layer) to the log
file, and a summary.  Checkpoints: the list of open branch choice-sets is
written to CKPT after each finished branch (resumable).
"""
import sys, time, json, os
from solver import Branch, dim_singular, classify
from singular_io import poly_str, run_singular

def rabinowitsch(resid, J, names, p, timeout=100):
    nv = len(names)
    I = ",".join(poly_str(f, nv) for f in resid) or "0"
    s = ("ring R = %d, (v(1..%d), w), dp;\nideal I = %s;\n" % (p, nv, I) +
         "ideal K = I, (%s)*w - 1; K = std(K);\n" % poly_str(J, nv) +
         "print(\"EMPTY \" + string((size(K) == 1) and (K[1] == 1)));\n"
         "print(\"KDIM \" + string(dim(K)));\n")
    out = run_singular(s, timeout=timeout)
    r = {}
    for line in out.splitlines():
        for k in ("EMPTY", "KDIM"):
            if line.startswith(k + " "):
                r[k] = line.split()[1]
    return r

def run_branch(mk, choices, Lmax, log, want_dim=True, tlimit=100, t0=None):
    """Replay branch `choices` (dict var->0).  Returns (status, info)."""
    B = Branch(mk, eqs0=choices)
    C = B.C
    Jfinal = None
    if B.init_status[0] != 'ok':
        return ('dead' if B.init_status[0] == 'dead' else 'rebranch',
                {'layer': -1, 'facs': B.init_status[1] if len(B.init_status) > 1 else None})
    for L in range(0, Lmax + 1):
        if t0 is not None and time.time() - t0 > tlimit:
            return ('timeout', {'layer': L})
        eqs, jc = C.constraints(L)
        st = B.reduce_all(eqs)
        if jc is not None:
            Jfinal = C.apply_subs(jc)
        live = B.live_vars(L + 1)
        dim = None
        if want_dim and st[0] == 'ok':
            dim = dim_singular(B.resid, C.names, live, C.p, timeout=30) \
                if B.resid else len(live)
        log.write(json.dumps({'nb': len(choices), 'L': L, 'neq': len(eqs),
                              'live': len(live), 'resid': len(B.resid),
                              'dim': dim, 'status': st[0]}) + "\n")
        if st[0] == 'dead':
            return ('dead', {'layer': L})
        if st[0] == 'branch':
            return ('branch', {'layer': L, 'facs': st[1]})
    if Jfinal is None or Jfinal.is_zero():
        return ('J=0', {'layer': Lmax})
    Jr = C.apply_subs(Jfinal)
    if not B.resid:
        return ('CONSISTENT', {'J': str(Jr)[:200], 'live': len(B.live_vars(Lmax + 1))})
    r = rabinowitsch(B.resid, Jr, C.names, C.p)
    if r.get('EMPTY') == '1':
        return ('J-empty', {'layer': Lmax})
    if r.get('EMPTY') == '0':
        return ('CONSISTENT', {'kdim': r.get('KDIM')})
    return ('unknown', {'singular': r})

def dfs(mk, Lmax, logpath, base=None, tlimit=110, max_branches=10**6, want_dim=False):
    t0 = time.time()
    stack = [list(base or [])]
    out = []
    with open(logpath, 'a') as log:
        while stack and len(out) < max_branches:
            ch = stack.pop()
            st, info = run_branch(mk, ch, Lmax, log, t0=t0, tlimit=tlimit, want_dim=want_dim)
            if st in ('branch', 'rebranch'):
                for g in info['facs']:
                    stack.append(ch + [sorted((list(m), int(c)) for m, c in g.to_dict().items())])
                out.append((ch, 'split@%d' % info['layer'], [str(g)[:60] for g in info['facs']]))
                continue
            out.append((ch, st, info))
            if st == 'timeout':
                stack.append(ch)
                break
    return out, stack

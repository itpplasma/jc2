"""One cascade layer for one branch state, with msolve refinement, the
perfect-power (J=0) split and the J != 0 inequation.

step(S, L, fam, opts) -> list of child HStates (disjoint cover of the branch's
layer-L variety, minus parts proven empty or J=0).
  * sq split (opts['sq']): with q = smallest prime | r, P = F^q iff every
    negative-exponent coefficient of S^(r/q) = P^(1/q) of dw-degree >= -deg P/q*(q-1)
    ... equivalently relative dw-degree >= -deg P ... vanishes (then P - F^q is a
    polynomial of negative degree, so 0), and then [P,Q] vanishes on F=0: no
    Keller mate.  A branch in state 'open' imposes, at layer L, the defects of
    rho-deficiency L-1 in a fixed order: child i has D_1..D_(i-1)=0, D_i != 0
    ('found'); the last child has all = 0 ('open').  'open' dies once every
    defect deficiency (<= deg P / kappa) has been imposed.
  * J: at the J layer the J coefficient is added to the inequations (the branch
    dies when J is forced to 0).  Final verdict = J != 0 locus nonempty (msolve).
  * msolve: every child with residual equations gets a Rabinowitsch GB
    (inequations of its connected variable component); GB = 1 kills it, low-degree
    / factorable GB elements are fed back to the exact rule solver.
"""
import time, hashlib
from solver2 import State, solve_layer
from tree import live_count
import msolve_io


class HState(State):
    def clone(self):
        S = State.clone(self)
        S.__class__ = HState
        S.meta = dict(self.meta)
        S.recipe = []
        return S


def fresh(C, sq):
    S = HState(C)
    S.meta = {'sq': 'open' if sq else 'off', 'jdone': False, 'gbto': 0,
              'path': ''}
    return S


def _vars(f):
    return {i for i, d in enumerate(f.degrees()) if d}


# ---------------------------------------------------------------- serialise
def dump(S, L):
    C = S.C
    polys = list(C.subs.values()) + S.resid + S.ne
    used = set()
    for f in polys:
        used |= _vars(f)
    used |= {C.names.index(n) for n in C.subs}
    vn = sorted(used)
    loc = {i: k for k, i in enumerate(vn)}

    def enc(f):
        out = []
        for mon, c in f.to_dict().items():
            sp = []
            for i, e in enumerate(mon):
                if e:
                    sp += [loc[i], int(e)]
            out.append([sp, int(c)])
        return out
    return {'vn': [C.names[i] for i in vn],
            'subs': {n: enc(v) for n, v in C.subs.items()},
            'resid': [enc(f) for f in S.resid], 'ne': [enc(h) for h in S.ne],
            'meta': S.meta, 'live': live_count(S, L + 1), 'nres': len(S.resid)}


def load(d, C):
    pos = {n: i for i, n in enumerate(C.names)}
    idx = [pos[n] for n in d['vn']]
    nv = len(C.names)

    def dec(x):
        dd = {}
        for sp, c in x:
            e = [0] * nv
            for k in range(0, len(sp), 2):
                e[idx[sp[k]]] = sp[k + 1]
            dd[tuple(e)] = c
        return C.ctx.from_dict(dd)
    S = HState(C)
    C.subs = {n: dec(v) for n, v in d['subs'].items()}
    S.resid = [dec(x) for x in d['resid']]
    S.ne = [dec(x) for x in d['ne']]
    S.meta = dict(d['meta'])
    S.recipe = []
    return S


# ---------------------------------------------------------------- sq split
def sq_info(C, q):
    """(t, jmax): S^t = P^(1/q); defects live at rho-deficiency <= jmax.
    C must be the UNSUBSTITUTED full-support cascade (mk(None))."""
    t = C.r // q
    kap = None
    for j, Wj in C.W.items():
        for e in Wj:
            wd = C.wdeg(e) if hasattr(C, 'wdeg') else e[0] + e[1]
            v = -wd / j
            kap = v if kap is None or v < kap else kap
    dP = C.dP
    jmax = int(dP / kap) + 1 if kap else 10**9
    return t, jmax


def defects(S, t, j):
    C = S.C
    wd = C.wdeg if hasattr(C, 'wdeg') else (lambda e: e[0] + e[1])
    out = []
    for rel, v in sorted(C.comp(t, j).items()):
        a = (t * C.al + rel[0], t * C.be + rel[1])
        if min(a) >= 0 or wd(rel) < -C.dP:
            continue
        v = C.apply_subs(v)
        if not v.is_zero():
            out.append(v)
    return out


# ---------------------------------------------------------------- msolve
def refine(K, opts, stats):
    if not K.resid:
        return [K]
    C = K.C
    comp = set()
    for f in K.resid:
        comp |= _vars(f)
    ne_all = []
    for h in K.ne:
        h = C.apply_subs(h)
        if h.is_zero():
            return []
        if not h.is_constant():
            ne_all.append(h)
    ne, changed = [], True
    rest = list(ne_all)
    while changed:
        changed = False
        for h in list(rest):
            if _vars(h) & comp:
                comp |= _vars(h)
                ne.append(h)
                rest.remove(h)
                changed = True
    key = hashlib.md5('|'.join(sorted(str(f) for f in K.resid) + ['#'] +
                              sorted(str(h) for h in ne)).encode()).hexdigest()[:16]
    if K.meta.get('msh') == key:
        return [K]                     # same system already tried (timed out): skip
    K.meta['msh'] = key
    t0 = time.time()
    r = msolve_io.gb(K.resid, ne, C.ctx, C.p, timeout=opts.get('ms_timeout', 120))
    stats['ms_calls'] += 1
    stats['ms_time'] += time.time() - t0
    if r[0] == 'one':
        stats['ms_kill'] += 1
        return []
    if r[0] != 'gb':
        K.meta['gbto'] = K.meta.get('gbto', 0) + 1
        stats['ms_fail'] += 1
        return [K]
    useful = []
    old = {str(f) for f in K.resid}
    for g in r[1]:
        if str(g) in old:
            continue
        td = g.total_degree()
        if td <= 1 or (td <= 2 and len(g.to_dict()) <= 40):
            useful.append(g)
    if not useful:
        return [K]
    base = K.resid
    K.resid = []
    return solve_layer(K, base + useful)


# ---------------------------------------------------------------- one layer
def step(S, L, opts, stats):
    C = S.C
    eqs, jc = C.constraints(L)
    work = [(S, [])]
    q = opts.get('sq_q')
    if q and S.meta.get('sq') == 'open' and L >= 1:
        t, jmax = C.r // q, opts['sq_jmax']      # jmax from the FULL support
        if L - 1 > jmax:
            stats['sq_dead'] += 1
            return []
        D = defects(S, t, L - 1)
        if D:
            work = []
            for i, Di in enumerate(D):
                K = S.clone()
                K.meta['sq'] = 'found'
                K.meta['path'] = (K.meta.get('path', '') + ' sq%d.%d' % (L - 1, i))[-400:]
                if not Di.is_constant():
                    K.ne = K.ne + [Di]
                work.append((K, D[:i]))
            work.append((S, list(D)))
    kids = []
    for K, extra in work:
        for K2 in solve_layer(K, eqs + extra):
            if jc is not None:
                J = K2.C.apply_subs(jc)
                if J.is_zero():
                    stats['j_dead'] += 1
                    continue
                if not J.is_constant():
                    K2.ne = K2.ne + [J]
                K2.meta['jdone'] = True
            kids.append(K2)
    out = []
    for K in kids:
        if opts.get('msolve', True) and K.resid:
            out += refine(K, opts, stats)
        else:
            out.append(K)
    for K in out:
        K.recipe = []
    return out


def verdict(S, opts):
    """'EMPTY' | 'NONEMPTY' | 'UNKNOWN' for the J != 0 locus of a final branch."""
    if not S.meta.get('jdone'):
        return 'EMPTY'
    if not S.resid:
        for h in S.ne:
            if S.C.apply_subs(h).is_zero():
                return 'EMPTY'
        return 'NONEMPTY'
    ne = [S.C.apply_subs(h) for h in S.ne]
    ne = [h for h in ne if not h.is_constant()]
    r = msolve_io.gb(S.resid, ne, S.C.ctx, S.C.p,
                     timeout=opts.get('ms_timeout', 600), want_gb=False)
    return {'one': 'EMPTY', 'gb': 'NONEMPTY'}.get(r[0], 'UNKNOWN')


def new_stats():
    return {'ms_calls': 0, 'ms_time': 0.0, 'ms_kill': 0, 'ms_fail': 0,
            'sq_dead': 0, 'j_dead': 0}

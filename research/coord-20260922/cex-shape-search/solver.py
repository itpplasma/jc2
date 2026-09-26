"""Layer-by-layer solver on top of lcascade.Cascade with branching.

At each layer L the new constraint polynomials are reduced by the current
substitutions and simplified by exact, variety-preserving rules:
  (Z) c*v^k = 0            ->  v = 0
  (B) c*v1^k1*...*vm^km = 0 ->  branch on v_i = 0          (m >= 2)
  (E) c*v + R, v not in R   ->  v = -R/c                     (elimination)
Anything else is kept as a residual equation.  A branch dies when a nonzero
constant appears, or when J reduces to 0.  The dimension of the current
variety (per branch, entered variables only) is computed by Singular when the
residual system is non-empty and small enough, else reported as a bound.
"""
import time, json
from lcascade import Cascade
from singular_io import poly_str, run_singular

def classify(f, names):
    """Return ('zero',) | ('const',) | ('mono', [vars]) | ('lin', var) | ('other',)."""
    if f.is_zero():
        return ('zero',)
    if f.is_constant():
        return ('const',)
    d = f.to_dict()
    if len(d) == 1:
        mon = next(iter(d))
        return ('mono', [names[i] for i, e in enumerate(mon) if e])
    degs = f.degrees()
    best = None
    for i, dg in enumerate(degs):
        if dg != 1:
            continue
        # v_i appears only in the monomial v_i^1 (constant coefficient)?
        hits = [m for m in d if m[i] > 0]
        if len(hits) == 1 and sum(hits[0]) == 1:
            if best is None:
                best = names[i]
    if best:
        return ('lin', best)
    return ('other',)

class Branch:
    def __init__(self, mk, eqs0=(), tag="root"):
        self.mk = mk                # factory: () -> Cascade
        self.C = mk()
        self.tag = tag
        self.resid = []
        self.init_status = ('ok',)
        if eqs0:
            ctx = self.C.ctx
            fs = [ctx.from_dict({tuple(m): c for m, c in d}) for d in eqs0]
            self.init_status = self.reduce_all(fs)

    def reduce_all(self, eqs):
        """Apply rules until stable.  Returns ('dead',) | ('branch', vars) | ('ok',)."""
        C = self.C
        work = [C.apply_subs(f) for f in eqs] + self.resid
        while True:
            changed = False
            keep = []
            for f in work:
                f = C.apply_subs(f)
                k = classify(f, C.names)
                if k[0] == 'zero':
                    continue
                if k[0] == 'const':
                    return ('dead',)
                if k[0] == 'mono' and len(k[1]) == 1:
                    C.subs[k[1][0]] = C.ctx.from_dict({})
                    changed = True
                    continue
                if k[0] == 'lin':
                    v = k[1]
                    i = C.names.index(v)
                    g = C.gens[i]
                    d = f.to_dict()
                    mon = tuple(1 if j == i else 0 for j in range(len(C.names)))
                    c = int(d[mon])
                    rest = f - g * c
                    val = rest * (-pow(c, C.p - 2, C.p))
                    C.subs[v] = C.apply_subs(val)
                    self._close_subs(v)
                    changed = True
                    continue
                if k[0] in ('other', 'mono'):
                    c0, facs = f.factor()
                    facs = [g for g, e in facs if not g.is_constant()]
                    if len(facs) > 1:
                        self._pending = facs
                        return ('branch', facs)
                    if facs and len(facs[0].to_dict()) < len(f.to_dict()) or \
                            (facs and facs[0].total_degree() < f.total_degree()):
                        f = facs[0]
                        k = classify(f, C.names)
                        if k[0] == 'mono':
                            C.subs[k[1][0]] = C.ctx.from_dict({})
                            changed = True
                            continue
                        if k[0] == 'lin':
                            keep.append(f)
                            changed = True
                            continue
                keep.append(f)
            work = keep
            if changed:
                C.refresh()
                continue
            break
        self.resid = work
        return ('ok',)

    def _close_subs(self, v):
        """Make the substitution map idempotent after adding v."""
        C = self.C
        val = C.subs[v]
        for n in list(C.subs):
            if n != v:
                C.subs[n] = C.subs[n].compose(*[val if m == v else g
                                                for m, g in zip(C.names, C.gens)])

    def live_vars(self, L):
        """Entered (deficiency < L) P-variables and entered c_t, minus substituted."""
        C = self.C
        out = []
        for (a, b), i in C.pv.items():
            j = C.vtop - (C.rho[0] * a + C.rho[1] * b)
            if j < L and C.names[i] not in C.subs:
                out.append(C.names[i])
        for t, i in C.cv.items():
            Lt = (C.s - t) * C.vM
            if Lt < L and C.names[i] not in C.subs:
                out.append(C.names[i])
        return out

def dim_singular(resid, names, live, p, timeout=100):
    """Krull dim of V(resid) in the affine space of the `live` variables."""
    if not resid:
        return len(live)
    idx = {n: k for k, n in enumerate(live)}
    used = set()
    for f in resid:
        for i, dg in enumerate(f.degrees()):
            if dg:
                used.add(names[i])
    if not used <= set(live):
        return None
    nv = len(names)
    s = ("ring R = %d, (v(1..%d)), dp;\nideal I = %s;\n" % (p, nv,
         ",".join(poly_str(f, nv) for f in resid)) +
         "ideal G = std(I); print(\"DIM \" + string(dim(G)));\n")
    out = run_singular(s, timeout=timeout)
    for line in out.splitlines():
        if line.startswith("DIM "):
            d = int(line.split()[1])
            return d - (nv - len(live))
    return None

"""Branching layer solver (clone-based, disjoint branches).

State = Cascade (substitutions + cached expansions) + residual equations +
inequations (polys known nonzero on the branch).  Rules (all exact, preserve
the variety of the branch):
  zero / nonzero constant (dead) / c*v^k -> v=0 / c*v+R -> v=-R/c /
  factor f: drop repeated factors (radical) and factors known nonzero;
  a product of >=2 remaining factors g1..gm splits the branch DISJOINTLY:
  child i gets g_i = 0 and g_1..g_{i-1} != 0.
A branch dies on a nonzero constant equation or a nonzero-known poly that
reduces to 0.
"""
import copy
from solver import classify

def monic(f, p):
    if f.is_zero() or f.is_constant():
        return f
    return f * pow(int(f.leading_coefficient()), p - 2, p)

class State:
    def __init__(self, C):
        self.C = C
        self.resid = []
        self.ne = []          # polys known nonzero
        self.path = []        # human-readable choice log
        self.recipe = []      # [('eq'|'ne', [[mon, coeff], ...]), ...] for replay

    def clone(self):
        C = self.C
        C2 = copy.copy(C)
        C2.subs = dict(C.subs)
        C2.G = {t: [dict(c) for c in lst] for t, lst in C.G.items()}
        C2.W = {j: dict(w) for j, w in C.W.items()}
        S = State(C2)
        S.resid = list(self.resid)
        S.ne = list(self.ne)
        S.path = list(self.path)
        S.recipe = list(self.recipe)
        return S

    def _mk_zero(self, v):
        C = self.C
        C.subs[v] = C.ctx.from_dict({})
        self._close(v)

    def _close(self, v):
        C = self.C
        val = C.subs[v]
        for n in list(C.subs):
            if n != v and not C.subs[n].is_constant():
                C.subs[n] = C.subs[n].compose(*[val if m == v else g
                                                for m, g in zip(C.names, C.gens)])

    def _is_ne(self, g):
        p = self.C.p
        gm = monic(g, p)
        for h in self.ne:
            if monic(self.C.apply_subs(h), p) == gm:
                return True
        return False

    def reduce(self, eqs):
        """Returns ('dead',) | ('ok',) | ('branch', facs, pending_eqs)."""
        C = self.C
        work = list(eqs) + self.resid
        self.resid = []
        while True:
            changed = False
            keep = []
            for idx, f in enumerate(work):
                f = C.apply_subs(f)
                k = classify(f, C.names)
                if k[0] == 'zero':
                    continue
                if k[0] == 'const':
                    return ('dead',)
                if k[0] == 'mono' and len(k[1]) == 1:
                    v = k[1][0]
                    if self._is_ne(C.gens[C.names.index(v)]):
                        return ('dead',)
                    self._mk_zero(v)
                    changed = True
                    continue
                if k[0] == 'lin':
                    v = k[1]
                    i = C.names.index(v)
                    d = f.to_dict()
                    mon = tuple(1 if j == i else 0 for j in range(len(C.names)))
                    c = int(d[mon])
                    rest = f - C.gens[i] * c
                    C.subs[v] = C.apply_subs(rest * (-pow(c, C.p - 2, C.p)))
                    self._close(v)
                    changed = True
                    continue
                c0, facs = f.factor()
                facs = [g for g, e in facs if not g.is_constant()]
                p = C.p
                known0 = []
                for h in keep + work[idx + 1:] + self.resid:
                    hh = C.apply_subs(h)
                    if not hh.is_zero():
                        known0.append(monic(hh, p))
                if len(facs) > 1 and any(monic(g, p) == k for g in facs for k in known0):
                    continue          # f vanishes because a factor is already 0
                facs = [g for g in facs if not self._is_ne(g)]
                if not facs:
                    return ('dead',)
                if len(facs) > 1:
                    pending = keep + [f] + work[idx + 1:]
                    return ('branch', facs, pending)
                g = facs[0]
                if g.total_degree() < f.total_degree() or len(g.to_dict()) < len(f.to_dict()):
                    keep.append(g)
                    changed = True
                    continue
                keep.append(f)
            work = keep
            if changed:
                for h in self.ne:
                    if C.apply_subs(h).is_zero():
                        return ('dead',)
                continue
            break
        self.resid = work
        return ('ok',)

def solve_layer(state, eqs, max_children=10**6):
    """Fully process one layer's equations; returns list of surviving states."""
    out, stack = [], [(state, eqs)]
    while stack:
        S, E = stack.pop()
        r = S.reduce(E)
        if r[0] == 'dead':
            continue
        if r[0] == 'ok':
            pass  # lazy: T_layer applies subs (homomorphism)
            out.append(S)
            continue
        facs, pending = r[1], r[2]
        for i, g in enumerate(facs):
            if any(monic(S.C.apply_subs(h), S.C.p) == monic(g, S.C.p) for h in S.ne):
                continue
            S2 = S.clone() if i < len(facs) - 1 else S
            S2.ne = S2.ne + facs[:i]
            S2.path = S2.path + [str(g)[:40]]
            enc = lambda h: [[[int(e) for e in m], int(c)] for m, c in h.to_dict().items()]
            S2.recipe = S2.recipe + [('eq', enc(g))] + [('ne', enc(h)) for h in facs[:i]]
            stack.append((S2, [g] + pending))
    return out

# ---- Singular-based radical component splitting -------------------------
import re
from singular_io import run_singular

def _sing_poly(f, names):
    parts = []
    for mon, c in f.to_dict().items():
        fac = [str(int(c))] + ["%s^%d" % (names[i], e) for i, e in enumerate(mon) if e]
        parts.append("*".join(fac))
    return "+".join(parts) or "0"

def _parse(s, C):
    env = {n: g for n, g in zip(C.names, C.gens)}
    s = s.strip().rstrip(',').replace('^', '**')
    return eval(s, {"__builtins__": {}}, env) * C.one if s else None

def components(S, timeout=20):
    """Minimal associated primes of (resid) avoiding S.ne; None on timeout."""
    C = S.C
    used = sorted({C.names[i] for f in S.resid for i, d in enumerate(f.degrees()) if d} |
                  {C.names[i] for h in S.ne for i, d in enumerate(C.apply_subs(h).degrees()) if d})
    if not used:
        return [[]]
    ne = [C.apply_subs(h) for h in S.ne]
    scr = ['LIB "primdec.lib";', 'ring R = %d, (%s), dp;' % (C.p, ",".join(used)),
           'ideal I = %s;' % ",".join(_sing_poly(f, C.names) for f in S.resid),
           'ideal N = %s;' % (",".join(_sing_poly(h, C.names) for h in ne) or "1"),
           'list L = facstd(I); int i; int j; int ok; ideal G;',
           'for(i=1;i<=size(L);i++){ G = std(L[i]); ok = 1;',
           '  for(j=1;j<=ncols(N);j++){ if (reduce(N[j], G) == 0) { ok = 0; } }',
           '  if (ok) { print("COMP"); for(j=1;j<=ncols(G);j++){ print(string(G[j])); } } }',
           'print("END");']
    out = run_singular("\n".join(scr), timeout=timeout)
    if "END" not in out:
        return None
    comps, cur = [], None
    for line in out.splitlines():
        line = line.strip()
        if line == "COMP":
            cur = []; comps.append(cur)
        elif line == "END":
            break
        elif line and cur is not None:
            g = _parse(line, C)
            if g is not None and not g.is_zero():
                cur.append(g)
    return comps

def solve_layer_gb(state, eqs, gb_timeout=20):
    """solve_layer, then split every residual system into prime components."""
    out = []
    for S in solve_layer(state, eqs):
        if not S.resid:
            out.append(S); continue
        comps = components(S, timeout=gb_timeout)
        if comps is None:
            S.gb_unknown = True
            out.append(S); continue
        for k, comp in enumerate(comps):
            S2 = S.clone() if k < len(comps) - 1 else S
            S2.resid = []
            for T in solve_layer(S2, comp):
                out.append(T)
    return out

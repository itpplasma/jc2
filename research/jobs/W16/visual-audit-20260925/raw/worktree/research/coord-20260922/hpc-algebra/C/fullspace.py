"""Campaign C: FULL completion space of the (2k,3k) cascade over GF(p).

Question (cas-2k3k-cascade/proof.md s.4, canonical completion only there):
do A = S^2 + sum_{d=1}^{2k-1} A_d, B = S^3 + sum_{d=1}^{3k-1} B_d (A_d, B_d homogeneous
of degree d with ALL coefficients unknown) exist with J(A,B) = c*x, c != 0?
Over GF(p)-bar, c = 1 is WLOG (x,y -> mu x, mu y and A,B rescaled keeps the tops and
multiplies c by mu^(3-5k)).  Constant terms are invisible to J and are omitted.
Gauge (exact, optional): y -> y+b kills one coefficient of A_(2k-1) where d/dy S^2 has a
nonzero coefficient; B -> B + lam*A kills one coefficient of B_(2k) on the support of S^2.

Method: depth l = 1..5k-2 handles the J-degree D = 5k-2-l.  The new unknowns
A_(2k-l), B_(3k-l) enter linearly with constant coefficients (they pair only with the
tops), so each depth is a constant-matrix row reduction with polynomial right-hand
sides in the earlier free parameters: pivot unknowns are substituted, the other new
unknowns become free parameters, zero rows give polynomial constraints.  Constraints
are simplified exactly (zero / constant -> EMPTY / a parameter occurring only in one
linear monomial is eliminated); the rest stay as residual equations.  msolve (GF(p),
grevlex) is run on the residual system at every depth with new constraints (linear GB
elements are eliminated) and decides the final depth: GB = <1>  <=>  no completion.

usage: python3 fullspace.py SHAPE K P OUTDIR [--nogauge] [--target-c C] [--plug-xk]
SHAPE in g44 (S=y^3 (y-x)^(k-3)), xk, yk, ymxk, yk1ymx (y^(k-1)(y-x)), yymxk1, xyk1.
Checkpoint OUTDIR/state.json.gz after every depth that took > 60 s (and every 10 depths);
rerun = resume.  Result OUTDIR/result.json.
"""
import sys, os, json, gzip, time, argparse
from math import comb
import flint
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib'))
import msolve_io


def shape_S(name, k, p):
    """coefficients c[i] of x^i y^(k-i)"""
    def mul(u, v):
        out = [0] * (len(u) + len(v) - 1)
        for i, a in enumerate(u):
            for j, b in enumerate(v):
                out[i + j] = (out[i + j] + a * b) % p
        return out
    X, Y, YmX = [0, 1], [1, 0], [1, p - 1]       # index = x-exponent
    def pw(f, n):
        out = [1]
        for _ in range(n):
            out = mul(out, f)
        return out
    parts = {'g44': (pw(Y, 3), pw(YmX, k - 3)), 'xk': (pw(X, k), [1]),
             'yk': (pw(Y, k), [1]), 'ymxk': (pw(YmX, k), [1]),
             'yk1ymx': (pw(Y, k - 1), YmX), 'yymxk1': (Y, pw(YmX, k - 1)),
             'xyk1': (X, pw(Y, k - 1))}[name]
    if name == 'g44' and k < 3:
        raise ValueError('g44 needs k>=3')
    return mul(*parts)


def hmul(u, v, p):
    out = [0] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            out[i + j] = (out[i + j] + a * b) % p
    return out


def dx(f, d):
    return [f[i] * i for i in range(1, d + 1)] if d > 0 else []


def dy(f, d):
    return [f[i] * (d - i) for i in range(0, d)] if d > 0 else []


def pconv(u, v, zero):
    if not u or not v:
        return []
    out = [zero] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        if a == 0:
            continue
        for j, b in enumerate(v):
            if b == 0:
                continue
            out[i + j] = out[i + j] + a * b
    return out


def jac(P, d1, Q, d2, zero):
    """J(P,Q) of homogeneous pieces given as coefficient lists (index = x-exponent)."""
    if d1 == 0 or d2 == 0:
        return [zero] * max(d1 + d2 - 1, 0)
    t1 = pconv(dx(P, d1), dy(Q, d2), zero)
    t2 = pconv(dy(P, d1), dx(Q, d2), zero)
    return [a - b for a, b in zip(t1, t2)]


class Run:
    def __init__(self, shape, k, p, gauge=True, c=1):
        self.shape, self.k, self.p, self.c = shape, k, p, c
        S = shape_S(shape, k, p)
        self.dA, self.dB = 2 * k, 3 * k
        names = ['a_%d_%d' % (d, i) for d in range(1, 2 * k) for i in range(d + 1)]
        names += ['b_%d_%d' % (d, i) for d in range(1, 3 * k) for i in range(d + 1)]
        self.names = names
        self.ctx = flint.nmod_mpoly_ctx.get(tuple(names), modulus=p)
        self.gens = dict(zip(names, self.ctx.gens()))
        self.zero = self.ctx.from_dict({})
        self.one = self.ctx.from_dict({(0,) * len(names): 1})
        S2, S3 = hmul(S, S, p), hmul(hmul(S, S, p), S, p)
        self.A = {self.dA: [self.one * c_ for c_ in S2]}
        self.B = {self.dB: [self.one * c_ for c_ in S3]}
        self.fixed0 = set()
        if gauge:
            dS2 = dy(S2, self.dA)
            m = next((i for i, v in enumerate(dS2) if v % p), None)
            if m is not None:
                self.fixed0.add('a_%d_%d' % (self.dA - 1, m))
            m2 = next((i for i, v in enumerate(S2) if v % p), None)
            if m2 is not None and self.dA <= self.dB - 1:
                self.fixed0.add('b_%d_%d' % (self.dA, m2))
        self.resid = []
        self.depth = 0
        self.nfree = 0
        self.log = []

    # -- substitution of eliminated free parameters everywhere
    def subst(self, sub):
        gens = [sub.get(n, g) for n, g in zip(self.names, self.ctx.gens())]
        for D in (self.A, self.B):
            for d in D:
                D[d] = [v.compose(*gens) if not v.is_constant() else v for v in D[d]]
        self.resid = [f.compose(*gens) for f in self.resid]

    def simplify(self):
        """exact: drop zeros, constant -> EMPTY, eliminate lone linear variables."""
        while True:
            sub = None
            keep = []
            for f in self.resid:
                if f.is_zero():
                    continue
                if f.is_constant():
                    return 'EMPTY'
                if sub is None:
                    d = f.to_dict()
                    for i, dg in enumerate(f.degrees()):
                        if dg != 1:
                            continue
                        hits = [m for m in d if m[i] > 0]
                        if len(hits) == 1 and sum(hits[0]) == 1:
                            c_ = int(d[hits[0]])
                            g = self.ctx.gens()[i]
                            sub = {self.names[i]: (f - g * c_) * (-pow(c_, self.p - 2, self.p))}
                            break
                    if sub is not None:
                        continue
                keep.append(f)
            self.resid = keep
            if sub is None:
                return 'OK'
            self.subst(sub)
            self.nfree -= 1

    def depth_step(self, l):
        k, p = self.k, self.p
        D = 5 * k - 2 - l
        newA = self.dA - l if self.dA - l >= 1 else None
        newB = self.dB - l if self.dB - l >= 1 else None
        newvars = []
        for (dd, tag, store) in ((newA, 'a', self.A), (newB, 'b', self.B)):
            if dd is None:
                continue
            row = []
            for i in range(dd + 1):
                n = '%s_%d_%d' % (tag, dd, i)
                if n in self.fixed0:
                    row.append(self.zero)
                else:
                    row.append(self.gens[n]); newvars.append(n)
            store[dd] = row
        E = [self.zero] * (D + 1)
        for d1, Pv in self.A.items():
            d2 = D + 2 - d1
            if d2 in self.B:
                for i, v in enumerate(jac(Pv, d1, self.B[d2], d2, self.zero)):
                    E[i] = E[i] + v
        if D == 1:
            E[1] = E[1] - self.one * self.c
        # split E = M * new + R
        idx = {self.names.index(n): j for j, n in enumerate(newvars)}
        M = [[0] * len(newvars) for _ in E]
        R = []
        for r, f in enumerate(E):
            rest = {}
            for mon, c_ in f.to_dict().items():
                nz = [i for i, e in enumerate(mon) if e]
                if len(nz) == 1 and mon[nz[0]] == 1 and nz[0] in idx:
                    M[r][idx[nz[0]]] = int(c_)
                else:
                    assert not any(mon[i] for i in idx), 'new unknown in nonlinear term'
                    rest[mon] = c_
            R.append(self.ctx.from_dict(rest))
        # row reduction of [M | R] over GF(p)
        nr, nc = len(M), len(newvars)
        piv, r = [], 0
        for col in range(nc):
            pr = next((i for i in range(r, nr) if M[i][col] % p), None)
            if pr is None:
                continue
            M[r], M[pr] = M[pr], M[r]; R[r], R[pr] = R[pr], R[r]
            inv = pow(M[r][col], p - 2, p)
            M[r] = [x * inv % p for x in M[r]]; R[r] = R[r] * inv
            for i in range(nr):
                if i != r and M[i][col] % p:
                    f = M[i][col]
                    M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
                    R[i] = R[i] - R[r] * f
            piv.append(col); r += 1
            if r == nr:
                break
        sub = {}
        pivset = set(piv)
        for i, col in enumerate(piv):
            val = -R[i]
            for j in range(nc):
                if j not in pivset and M[i][j] % p:
                    val = val - self.gens[newvars[j]] * M[i][j]
            sub[newvars[col]] = val
        self.nfree += nc - len(piv)
        cons = [R[i] for i in range(len(piv), nr) if not R[i].is_zero()]
        if sub:
            gens = [sub.get(n, g) for n, g in zip(self.names, self.ctx.gens())]
            for dd, store in ((newA, self.A), (newB, self.B)):
                if dd is not None:
                    store[dd] = [v.compose(*gens) for v in store[dd]]
        self.resid += cons
        return len(cons), nc, len(piv)

    def use_msolve(self, timeout, final=False):
        if not self.resid:
            return 'OK'
        r = msolve_io.gb(self.resid, [], self.ctx, self.p, timeout=timeout,
                         want_gb=not final)
        if r[0] == 'one':
            return 'EMPTY'
        if r[0] != 'gb':
            return r[0].upper()
        if final:
            return 'NONEMPTY'
        lin = [g for g in r[1] if g.total_degree() == 1]
        if lin:
            self.resid = lin + self.resid
            st = self.simplify()
            if st == 'EMPTY':
                return 'EMPTY'
        return 'OK'

    def special_search(self, tries, timeout, seed=0, budget=None):
        """NONEMPTY certificate: give random GF(p) values (0 with prob. 1/4) to j of the n
        residual variables, j = n-1, n-2, ..., 1 (tries random subsets per j); if a
        specialised system has GB != <1> it has a point over GF(p)-bar, hence so has the
        full system.  <1> results are inconclusive.  Stops at the first certificate or
        when the time budget is used."""
        import random
        rnd = random.Random(seed)
        vs = sorted(msolve_io.used_vars(self.resid, len(self.names)))
        n = len(vs)
        t0 = time.time()
        budget = budget or tries * timeout * max(n, 1)
        for j in range(n - 1, 0, -1):
            for t in range(tries):
                if time.time() - t0 > budget:
                    return None
                spec = set(rnd.sample(vs, j))
                vals = {self.names[i]: self.one * (0 if rnd.random() < 0.25 else rnd.randrange(1, self.p))
                        for i in spec}
                gens = [vals.get(nm, g) for nm, g in zip(self.names, self.ctx.gens())]
                sysp = [f.compose(*gens) for f in self.resid]
                if any(f.is_constant() and not f.is_zero() for f in sysp):
                    continue
                r = msolve_io.gb(sysp, [], self.ctx, self.p, timeout=timeout, want_gb=False)
                print('special j=%d/%d try %d -> %s' % (j, n, t, r[0]), flush=True)
                if r[0] == 'gb':
                    return {'j': j, 'n': n, 'try': t, 'seed': seed,
                            'values': {k: int(v.leading_coefficient()) if not v.is_zero() else 0
                                       for k, v in vals.items()}}
        return None

    # -- checkpoint
    def enc(self, f):
        return [[[x for i, e in enumerate(m) if e for x in (i, int(e))], int(c_)]
                for m, c_ in f.to_dict().items()]

    def dec(self, x):
        nv = len(self.names)
        d = {}
        for sp, c_ in x:
            e = [0] * nv
            for j in range(0, len(sp), 2):
                e[sp[j]] = sp[j + 1]
            d[tuple(e)] = c_
        return self.ctx.from_dict(d)

    def save(self, path):
        st = {'depth': self.depth, 'nfree': self.nfree, 'log': self.log,
              'A': {d: [self.enc(v) for v in L] for d, L in self.A.items()},
              'B': {d: [self.enc(v) for v in L] for d, L in self.B.items()},
              'resid': [self.enc(f) for f in self.resid]}
        with gzip.open(path + '.tmp', 'wt') as fh:
            json.dump(st, fh)
        os.replace(path + '.tmp', path)

    def restore(self, path):
        st = json.load(gzip.open(path, 'rt'))
        self.depth, self.nfree, self.log = st['depth'], st['nfree'], st['log']
        self.A = {int(d): [self.dec(v) for v in L] for d, L in st['A'].items()}
        self.B = {int(d): [self.dec(v) for v in L] for d, L in st['B'].items()}
        self.resid = [self.dec(f) for f in st['resid']]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('shape'); ap.add_argument('k', type=int); ap.add_argument('p', type=int)
    ap.add_argument('outdir')
    ap.add_argument('--nogauge', action='store_true')
    ap.add_argument('--ms-timeout', type=float, default=120)
    ap.add_argument('--tries', type=int, default=2)
    ap.add_argument('--search-budget', type=float, default=None)
    ap.add_argument('--try-timeout', type=float, default=900)
    ap.add_argument('--final-timeout', type=float, default=7 * 86400)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    R = Run(a.shape, a.k, a.p, gauge=not a.nogauge)
    ck = os.path.join(a.outdir, 'state.json.gz')
    if os.path.exists(ck):
        R.restore(ck)
        print('resumed at depth', R.depth, flush=True)
    t0 = time.time()
    status = 'OK'
    last = R.depth
    mto = 0
    for l in range(R.depth + 1, 5 * a.k - 1):
        tl = time.time()
        nc, nnew, npiv = R.depth_step(l)
        status = R.simplify()
        if status == 'OK' and nc and l < 5 * a.k - 2 and len(R.resid) <= 60 and mto < 2:
            status = R.use_msolve(a.ms_timeout)
            if status not in ('OK', 'EMPTY'):
                mto += 1
                status = 'OK'                      # msolve timeout: keep going
        R.depth = l
        row = {'l': l, 'D': 5 * a.k - 2 - l, 'new': nnew, 'piv': npiv, 'cons': nc,
               'nfree': R.nfree, 'resid': len(R.resid),
               'rdeg': max([int(f.total_degree()) for f in R.resid], default=0),
               'sec': round(time.time() - tl, 1)}
        R.log.append(row)
        print(json.dumps(row), flush=True)
        if status == 'EMPTY':
            break
        if time.time() - tl > 60 or l - last >= 10:
            R.save(ck); last = l
    R.save(ck)
    cert = None
    if status == 'EMPTY':
        verdict = 'EMPTY'
    elif not R.resid:
        verdict = 'NONEMPTY'                       # no constraint left: affine space
    else:
        cert = R.special_search(a.tries, a.try_timeout, budget=a.search_budget)
        verdict = 'NONEMPTY' if cert else R.use_msolve(a.final_timeout, final=True)
        if verdict not in ('EMPTY', 'NONEMPTY'):
            verdict = 'UNKNOWN(' + verdict + ')'
    res = {'shape': a.shape, 'k': a.k, 'p': a.p, 'gauge': not a.nogauge,
           'verdict': verdict, 'depth': R.depth, 'nfree': R.nfree,
           'resid': len(R.resid), 'sec': round(time.time() - t0, 1),
           'fail_depth': R.depth if verdict == 'EMPTY' else None, 'cert': cert}
    R.save(ck)
    json.dump(res, open(os.path.join(a.outdir, 'result.json'), 'w'))
    print('RESULT', json.dumps(res), flush=True)


if __name__ == '__main__':
    main()

# arr.py -- scalable chamber enumeration: numpy/bit-packed re-implementation of Chambers.samples/near_samples/faces
# (R1-straight-arm/chambers.py) with identical sampling rules, in normalized coordinates (x -> (x - cen)/diam, a
# similarity: chambers, argument orders and wall blocks are invariant).  Transport and wall blocks are the reviewed
# Chambers.transport / Chambers.align / Chambers.wall_blocks.  Faces are keyed by packed sign bits; bases are
# dropped once a chamber is processed (memory ~ BFS frontier).
import time, cmath, math, sys
from fractions import Fraction as Fr
import numpy as np
import paths  # noqa: F401
import chambers as CH
import chain
from chamb import labels_from_pieces

TOLN = 1e-10


class Arr:
    def __init__(self, seed, compat=False):
        """compat=True: original coordinates, TOL 1e-7 and the published far radius R = 3 max|c| + 3 (reproduces the
        published chambers.py counts exactly); default: normalized coordinates, TOL 1e-10 and R beyond every
        intersection of the line (every edge of the arrangement, including all end rays, is sampled)."""
        global TOLN
        self.compat = compat
        TOLN = 1e-7 if compat else 1e-10
        CH.TOL = TOLN
        cv = np.array([complex(a, b) for a, b in seed["critical_values"]])
        if compat:
            self.cen, self.diam = 0j, 1.0
        else:
            self.cen = cv.mean(); self.diam = max(float(np.max(np.abs(cv[:, None] - cv[None, :]))), 1e-300)
        C = CH.Chambers.__new__(CH.Chambers)
        lab = labels_from_pieces(seed, len(cv))
        C.cv = [complex(z) for z in (cv - self.cen) / self.diam]
        C.d = {"crit": [[z.real, z.imag, l] for z, l in zip(C.cv, lab)]}
        C.n = seed["n"]; C.seed = seed
        x0 = complex(float(Fr(seed["x0re"])), float(Fr(seed["x0im"])))
        C.seed_x0 = (x0 - self.cen) / self.diam
        C.perm = list(range(len(C.cv)))
        assert C.perm == CH.arg_order(C.cv, C.seed_x0), "seed order mismatch"
        C.lines()
        self.C = C; self.lab = lab
        self.P = np.array([p for p, u, idx in C.L]); self.U = np.array([u for p, u, idx in C.L])
        self.cvn = np.array(C.cv)

    def signs(self, X):
        v = ((X[:, None] - self.P[None, :]) * np.conj(self.U)[None, :]).imag
        s = np.where(np.abs(v) < TOLN, 0, np.where(v > 0, 1, -1)).astype(np.int8)
        return s

    def samples(self):
        C = self.C; L = C.L; nL = len(L); P, U = self.P, self.U
        R = 3 * max(abs(c) for c in C.cv) + 3
        xs, li, ms, unb, tm = [], [], [], [], []
        for i, (p, u, idx) in enumerate(L):
            ts = [((C.cv[k] - p) * u.conjugate()).real for k in idx]
            den = (u * np.conj(U)).imag
            ok = np.abs(den) >= TOLN; ok[i] = False
            tj = ((P - p) * np.conj(U)).imag[ok] / den[ok]
            raw = np.sort(np.concatenate([np.array(ts), tj])); dr = np.diff(raw)
            self.short_edges = getattr(self, "short_edges", 0) + int(((dr > 1e-12) & (dr < 1e-6)).sum())
            allt = np.unique(np.round(np.concatenate([np.array(ts), tj]), 9))
            if not self.compat:
                R = max(3 * max(abs(c) for c in C.cv) + 3, 1.5 * float(np.max(np.abs(allt))) + 3)
            tt = np.concatenate([[-R], allt, [R]])
            t1, t2 = tt[:-1], tt[1:]
            keep = (t2 - t1) >= 1e-6
            t1, t2 = t1[keep], t2[keep]
            if len(t1) == 0: continue
            mid = 0.5 * (t1 + t2); m = p + mid * u
            others = np.ones(nL, bool); others[i] = False
            dl = np.abs(((m[:, None] - P[None, others]) * np.conj(U[others])[None, :]).imag)
            dl = np.where(dl > TOLN, dl, np.inf)
            eps = 0.25 * np.minimum(0.5 * (t2 - t1), dl.min(axis=1) if dl.shape[1] else np.inf)
            fl = (t1 == -R) | (t2 == R)
            for sg in (1, -1):
                xs.append(m + sg * eps * 1j * u); li.append(np.full(len(m), i)); ms.append(m); unb.append(fl); tm.append(mid)
        return (np.concatenate(xs), np.concatenate(li), np.concatenate(ms), np.concatenate(unb), np.concatenate(tm))

    def near_samples(self):
        C = self.C; pts = []
        for k, ck in enumerate(C.cv):
            dl = [abs(((ck - p) * u.conjugate()).imag) for (p, u, idx) in C.L if k not in idx]
            rho = 0.2 * min([min(abs(ck - c) for c in C.cv if c != ck)] + [d_ for d_ in dl if d_ > TOLN])
            dirs = sorted(set(round(cmath.phase(ck - c), 9) for c in C.cv if c != ck))
            mids = [dirs[0] + math.pi / 2, dirs[0] - math.pi / 2] if len(dirs) == 1 else \
                [0.5 * (d1 + d2) for d1, d2 in zip(dirs, dirs[1:] + [dirs[0] + 2 * math.pi]) if d2 - d1 > 1e-6]
            for mid in mids: pts.append((ck + rho * cmath.exp(1j * mid), self.lab[k]))
        return pts

    def build(self):
        C = self.C; nL = len(C.L)
        key = {}; rep = []; near = {}; unbf = set()
        def add(k, x):
            f = key.get(k)
            if f is None:
                f = key[k] = len(rep); rep.append(x)
            return f
        ns = self.near_samples()
        if ns:
            S = self.signs(np.array([x for x, l in ns]))
            for (x, l), row in zip(ns, S):
                if (row == 0).any(): continue
                f = add(np.packbits(row > 0).tobytes(), x); near.setdefault(f, set()).add(l)
        xs, li, ms, unb, tm = self.samples()
        fid = np.full(len(xs), -1, dtype=np.int64); flipf = np.full(len(xs), -1, dtype=np.int64)
        B = 20000
        packed = []
        for a in range(0, len(xs), B):
            S = self.signs(xs[a:a + B])
            good = ~(S == 0).any(axis=1)
            bits = (S > 0)
            for r in range(S.shape[0]):
                if not good[r]: packed.append(None); continue
                kb = np.packbits(bits[r]).tobytes(); packed.append(kb)
                f = add(kb, xs[a + r]); fid[a + r] = f
                if unb[a + r]: unbf.add(f)
        for r, kb in enumerate(packed):
            if kb is None: continue
            i = int(li[r]); arr = bytearray(kb); arr[i >> 3] ^= (0x80 >> (i & 7))
            f2 = key.get(bytes(arr))
            if f2 is not None: flipf[r] = f2
        self.key = key; self.rep = rep; self.near = near; self.unbf = unbf
        self.edges = (fid, flipf, li, ms, tm)
        # wall test per edge: >= 2 critical values strictly on one side of the crossing point along the line
        par = []
        for p, u, idx in C.L:
            par.append(np.sort(np.array([((C.cv[k] - p) * u.conjugate()).real for k in idx])))
        valid = (fid >= 0) & (flipf >= 0)
        wall = np.zeros(len(fid), bool)
        for r in np.nonzero(valid)[0]:
            pr = par[li[r]]; t = tm[r]
            if (pr > t + TOLN).sum() >= 2 or (pr < t - TOLN).sum() >= 2: wall[r] = True
        parent = np.arange(len(rep))
        def find(s):
            while parent[s] != s:
                parent[s] = parent[parent[s]]; s = parent[s]
            return s
        for r in np.nonzero(valid & ~wall)[0]:
            a, b = find(fid[r]), find(flipf[r])
            if a != b: parent[a] = b
        self.find = find
        root = np.array([find(s) for s in range(len(rep))])
        self.root = root
        self.walls = np.nonzero(valid & wall)[0]
        self.nchambers = len(set(root.tolist()))
        self.unb_ch = set(int(root[f]) for f in unbf)
        self.nearcusp_ch = set(int(root[f]) for f, ls in near.items() if "cusp" in ls)

    def walk(self, verdict, budget, max_checks=300, keep_points=20, keep_clean=2):
        C = self.C; t0 = time.time()
        fid, flipf, li, ms, tm = self.edges
        root = self.root; rep = self.rep
        s0 = self.key.get(np.packbits(self.signs(np.array([C.seed_x0]))[0] > 0).tobytes())
        assert s0 is not None and not (self.signs(np.array([C.seed_x0])) == 0).any(), "seed not in a face"
        c0 = int(root[s0])
        adj = {}
        for r in self.walls:
            adj.setdefault(int(root[fid[r]]), []).append(r)
        allp = [(pc["braid"], chain.factor_gens(C.n, pc), (pc["expsum"], pc["badB"])) for pc in C.seed["pieces"]]
        state = {c0: (chain.Basis(C.n, C.seed["words"], allp), list(C.perm))}
        res = {}; checks = incons = 0; status = "complete"
        queue = [c0]; head = 0; where = {c0: C.seed_x0}
        while head < len(queue):
            if time.time() - t0 > budget: status = "partial"; break
            c = queue[head]; head += 1
            b, order = state[c]
            if head % 5000 == 0:
                wl = sum(len(w) for w in b.words); xl = sum(len(x) for t_ in b.bad for x in t_[1])
                print(f"    walk {head}/{self.nchambers} {time.time() - t0:.0f}s braidlen {wl} Xlen {xl}", file=sys.stderr, flush=True)
            res[c] = verdict(b)
            for r in adj.get(c, []):
                c2 = int(root[flipf[r]]); xs_, xt_ = rep[fid[r]], rep[flipf[r]]
                if c2 in state:
                    if checks < max_checks and c2 in res:
                        bh, oa = C.align(b, order, _argo(C, xs_)); b2, _ = C.transport(bh, oa, xs_, xt_, int(li[r]), ms[r])
                        if verdict(b2)[2] != res[c2][2]: incons += 1
                        checks += 1
                    continue
                bh, oa = C.align(b, order, _argo(C, xs_))
                b2, o2 = C.transport(bh, oa, xs_, xt_, int(li[r]), ms[r])
                b2, o2 = C.align(b2, o2, _argo(C, xt_))
                state[c2] = (b2, o2); queue.append(c2); where[c2] = xt_
            state[c] = (None, None)
        back = lambda z: [round((self.cen + self.diam * z).real, 9), round((self.cen + self.diam * z).imag, 9)]
        cA = [c for c in res if res[c][0]]; cB = [c for c in res if res[c][1]]
        dA = [c for c in res if not res[c][0]]
        return dict(status=status, lines=len(C.L), chambers=self.nchambers, reached=len(res), faces=len(rep),
                    short_edges=getattr(self, 'short_edges', 0),
                    unbounded=len(self.unb_ch), nearcusp=len(self.nearcusp_ch),
                    cleanA=len(cA), cleanB=len(cB), checks=checks, inconsistent=incons,
                    dirtyA=len(dA), dirtyA_unbounded=sum(1 for c in dA if c in self.unb_ch),
                    dirtyA_nearcusp=sum(1 for c in dA if c in self.nearcusp_ch),
                    nearcusp_cleanB=sum(1 for c in cB if c in self.nearcusp_ch),
                    dirtyA_x0=[back(where[c]) for c in dA[:keep_points]],
                    cleanA_x0=[back(where[c]) for c in cA[:keep_clean]], cleanB_x0=[back(where[c]) for c in cB[:2]],
                    walk_s=round(time.time() - t0, 1))


def _argo(C, x):
    return sorted(range(len(C.cv)), key=lambda i: cmath.phase(C.cv[i] - x))

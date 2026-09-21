# chambers.py CRIT_TAG SEED_TAG -- complete chamber enumeration of the straight-arm bases of one curve.
# Chambers = connected components of the base-value plane minus the wall rays R_{a,b} = {c_a + l (c_a - c_b), l > 0}
# (c_a on the segment [x0, c_b]).  They are enumerated through the arrangement of the LINES through pairs of critical
# values (faces = sign vectors, sample points = offset edge midpoints), merging faces across the open segments
# (c_a, c_b) (no wall there).  The seed straight-arm basis (data/SEED_TAG_words.py, sirocco) is transported to every
# chamber by the geometric Hurwitz moves of Theorem C (02-result.md): crossing a wall reverses the block of critical
# values collinear behind the crossing point, each farther factor being conjugated by the nearer ones.  In every
# chamber the chain index (W2 chain.py) is computed for every base sheet; chambers that contain another sirocco sample
# point (data/<crit_tag>_<kind>_words.py) are cross-validated: the transported factorization must equal the
# independently computed one (Artin images of the generators, up to a cyclic rotation of the list).
import sys, os, json, math, cmath, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "R1-clean-chain"))
import chain, freegrp as F
from sa_chain import load
TOL = 1e-7

def sign(x):
    return 0 if abs(x) < TOL else (1 if x > 0 else -1)

def arg_order(cv, x0):
    return sorted(range(len(cv)), key=lambda i: cmath.phase(cv[i] - x0))

class Chambers:
    def __init__(self, crit_tag, seed_tag):
        self.d = json.load(open(os.path.join(HERE, "data", f"{crit_tag}_crit.json")))
        self.cv = [complex(a, b) for a, b, l in self.d["crit"]]
        self.seed = load(seed_tag)
        self.n = self.seed["n"]
        # match the seed's argument-ordered critical values with the crit list
        sc = [complex(a, b) for a, b in self.seed["critical_values"]]
        self.seed_x0 = complex(float(eval(self.seed["x0re"])), float(eval(self.seed["x0im"])))
        self.perm = []  # perm[k] = index in self.cv of the k-th factor of the seed
        for z in sc:
            k = min(range(len(self.cv)), key=lambda i: abs(self.cv[i] - z)); assert abs(self.cv[k] - z) < 1e-6
            self.perm.append(k)
        assert self.perm == arg_order(self.cv, self.seed_x0), "seed order mismatch"
        self.lines()

    def lines(self):
        """distinct lines through pairs of critical values; each line: (point, unit direction, cv indices on it)"""
        L = []
        for a, b in itertools.combinations(range(len(self.cv)), 2):
            d = (self.cv[b] - self.cv[a]); d /= abs(d)
            for ln in L:
                p, u, idx = ln
                if abs(((self.cv[a] - p) * u.conjugate()).imag) < TOL and abs(((self.cv[b] - p) * u.conjugate()).imag) < TOL:
                    idx.update([a, b]); break
            else:
                L.append((self.cv[a], d, {a, b}))
        self.L = [(p, u, sorted(idx)) for p, u, idx in L]

    def sig(self, x):
        return tuple(sign(((x - p) * u.conjugate()).imag) for p, u, _ in self.L)

    def samples(self):
        """sample points of the line-arrangement faces: offset midpoints of every edge of every line (edges are cut at
        the intersections with the other lines AND at the critical values on the line), plus far points"""
        pts = []
        R = 3 * max(abs(c) for c in self.cv) + 3
        for i, (p, u, idx) in enumerate(self.L):
            ts = [((self.cv[k] - p) * u.conjugate()).real for k in idx]
            for j, (p2, u2, _) in enumerate(self.L):
                if j == i: continue
                den = (u * u2.conjugate()).imag
                if abs(den) < TOL: continue
                t = ((p2 - p) * u2.conjugate()).imag / den
                ts.append(t)
            ts = sorted(set(round(t, 9) for t in ts))
            ts = [-R] + ts + [R]
            for t1, t2 in zip(ts, ts[1:]):
                if t2 - t1 < 1e-6: continue
                m = p + 0.5 * (t1 + t2) * u
                dl = [abs(((m - p2) * u2.conjugate()).imag) for j, (p2, u2, _) in enumerate(self.L) if j != i]
                eps = 0.25 * min([0.5 * (t2 - t1)] + [d_ for d_ in dl if d_ > TOL])
                for s_ in (+1, -1):
                    pts.append((m + s_ * eps * 1j * u, i, m, (t1 == -R or t2 == R)))
        return pts

    def near_samples(self):
        """sample points in every sector at every critical value: c_k + rho e^{i phi}, phi between consecutive ray
        directions at c_k, rho below the distance from c_k to every line not through c_k"""
        pts = []
        lab = [l for a, b, l in self.d["crit"]]
        for k, ck in enumerate(self.cv):
            dl = [abs(((ck - p) * u.conjugate()).imag) for (p, u, idx) in self.L if k not in idx]
            rho = 0.2 * min([min(abs(ck - c) for c in self.cv if c != ck)] + [d_ for d_ in dl if d_ > TOL])
            dirs = sorted(set(round(cmath.phase(ck - c), 9) for c in self.cv if c != ck))
            mids = [dirs[0] + math.pi / 2, dirs[0] - math.pi / 2] if len(dirs) == 1 else \
                   [0.5 * (d1 + d2) for d1, d2 in zip(dirs, dirs[1:] + [dirs[0] + 2 * math.pi]) if d2 - d1 > 1e-6]
            for mid in mids:
                pts.append((ck + rho * cmath.exp(1j * mid), lab[k]))
        return pts

    def faces(self):
        """group sample points by sign vector (line faces); return dict sig -> representative point, and edges
        (sigF, sigF', line index, crossing point m)"""
        rep, edges = {}, []
        self.unb = set(); self.near = {}
        for x, l in self.near_samples():
            s = self.sig(x)
            if 0 in s: continue
            rep.setdefault(s, x); self.near.setdefault(s, set()).add(l)
        for x, i, m, unb in self.samples():
            s = self.sig(x)
            if 0 in s: continue
            rep.setdefault(s, x)
            if unb: self.unb.add(s)
        for x, i, m, unb in self.samples():
            s = self.sig(x)
            if 0 in s: continue
            s2 = list(s); s2[i] = -s2[i]; s2 = tuple(s2)
            if s2 in rep:
                edges.append((s, s2, i, m))
        return rep, edges

    def wall_blocks(self, i, m):
        """at crossing point m on line i: the blocks (lists of cv indices, nearest first) of critical values lying on the
        line on each side of m; a block with >= 2 elements is a wall; a side with one element or with m between is not"""
        p, u, idx = self.L[i]
        blocks = []
        for sgn in (+1, -1):
            side = [k for k in idx if sgn * ((self.cv[k] - m) * u.conjugate()).real > TOL]
            side.sort(key=lambda k: abs(self.cv[k] - m))
            if len(side) >= 2: blocks.append(side)
        return blocks

    def transport(self, basis, order, x_from, x_to, i, m):
        """apply the geometric Hurwitz moves for crossing line i at m from x_from to x_to. basis: chain.Basis whose
        factor k corresponds to critical value order[k] (argument order at x_from). Returns (basis, order) at x_to."""
        self.moves = []
        blocks = self.wall_blocks(i, m)
        for blk in blocks:
            # in the argument order at x_from the block appears contiguously (cyclically); rotate so it is inside
            pos = [order.index(k) for k in blk]
            r = len(order)
            # find a rotation making the block contiguous and away from the ends
            for shift in range(r):
                o2 = order[shift:] + order[:shift]
                pos = sorted(o2.index(k) for k in blk)
                if pos == list(range(pos[0], pos[0] + len(blk))):
                    break
            else:
                raise RuntimeError(f"block {blk} not contiguous in order {order}")
            if shift:
                basis = chain.Basis(basis.n, basis.words[shift:] + basis.words[:shift],
                                    [((i_ - shift) % r, X, e) for (i_, X, e) in basis.bad])
                order = o2
            # bubble-reverse the block: repeatedly swap adjacent factors, conjugating the farther one
            lo, hi = pos[0], pos[-1]
            dist = {k: abs(self.cv[k] - m) for k in blk}
            changed = True
            target = sorted(blk, key=lambda k: dist[k])
            cur = order[lo:hi + 1]
            # the order at x_to is the reverse of the order at x_from within the block
            want = list(reversed(cur))
            while cur != want:
                for q in range(len(cur) - 1):
                    a, b = cur[q], cur[q + 1]
                    # swap if in `want` b comes before a
                    if want.index(b) < want.index(a):
                        posq = lo + q
                        if dist[a] < dist[b]:   # b farther: b sweeps over a: move changing the second factor
                            basis = basis.move(posq, -1); self.moves.append((posq, -1))
                        else:                   # a farther: a sweeps over b: move changing the first factor
                            basis = basis.move(posq, +1); self.moves.append((posq, +1))
                        cur[q], cur[q + 1] = b, a
                        order = order[:lo] + cur + order[hi + 1:]
                        break
        return basis, order

    def run(self, validate_tags=()):
        rep, edges = self.faces()
        # merge faces across non-wall edges (segments): union-find
        parent = {s: s for s in rep}
        def find(s):
            while parent[s] != s:
                parent[s] = parent[parent[s]]; s = parent[s]
            return s
        walls = []
        for s, s2, i, m in edges:
            if not self.wall_blocks(i, m):
                parent[find(s)] = find(s2)
            else:
                walls.append((s, s2, i, m))
        chambers = {}
        for s in rep:
            chambers.setdefault(find(s), []).append(s)
        print(f"lines {len(self.L)}, line-faces {len(rep)}, chambers {len(chambers)}, wall edges {len(walls)}")
        # seed chamber
        s0 = self.sig(self.seed_x0); assert 0 not in s0 and s0 in rep, "seed not in a face"
        c0 = find(s0)
        basis0 = chain.Basis(self.n, self.seed["words"], chain.bad_pieces(self.seed))
        state = {c0: (basis0, list(self.perm), self.seed_x0)}
        self.parent = {c0: None}
        # BFS over chambers through wall edges
        adj = {}
        for s, s2, i, m in walls:
            adj.setdefault(find(s), []).append((find(s2), s, s2, i, m))
        queue = [c0]; results = {}
        while queue:
            c = queue.pop(0)
            basis, order, x = state[c]
            idx = [chain.chain_config(self.n, basis.bad, j0)["index"] for j0 in range(1, self.n + 1)]
            results[c] = idx
            for c2, s, s2, i, m in adj.get(c, []):
                if c2 in state:
                    # consistency (up to the simultaneous conjugation induced by the loop of base values): crossing into
                    # an already-known chamber through another wall edge must reproduce its chain-index profile
                    o_here = arg_order(self.cv, rep[s]); b_here, o_al = self.align(basis, order, o_here)
                    b2, o2 = self.transport(b_here, o_al, rep[s], rep[s2], i, m)
                    bk, ok, xk = state[c2]
                    p2 = sorted(chain.chain_config(self.n, b2.bad, j0)["index"] or 0 for j0 in range(1, self.n + 1))
                    pk = sorted(chain.chain_config(self.n, bk.bad, j0)["index"] or 0 for j0 in range(1, self.n + 1))
                    if p2 != pk:
                        print(f"   INCONSISTENT chain profile into chamber at {xk} via line {i} at {m}: {p2} vs {pk}")
                    self.checks = getattr(self, "checks", 0) + 1
                    continue
                # transport from a point of face s (in chamber c) to a point of face s2 (chamber c2): the argument order
                # at rep[s] may differ from `order` by segment crossings inside chamber c (cyclic rotations only)
                o_here = arg_order(self.cv, rep[s])
                b_here, o_al = self.align(basis, order, o_here)
                b2, o2 = self.transport(b_here, o_al, rep[s], rep[s2], i, m)
                # re-align to the argument order at rep[s2]
                o_there = arg_order(self.cv, rep[s2])
                b2, o2 = self.align(b2, o2, o_there)
                state[c2] = (b2, o2, rep[s2]); queue.append(c2)
                self.parent[c2] = (c, i, m, list(self.moves))
        unreached = [c for c in chambers if c not in results]
        print(f"redundant wall crossings checked for consistency: {getattr(self, 'checks', 0)}")
        unbounded = {c for c in chambers if any(s in self.unb for s in chambers[c])}
        nearcusp = {c for c in chambers if any("cusp" in self.near.get(s, ()) for s in chambers[c])}
        nearnode = {c for c in chambers if any("node" in self.near.get(s, ()) for s in chambers[c])}
        clean = sum(1 for c in results if all(i == 1 for i in results[c]))
        dirty = [(state[c][2], results[c], c in unbounded) for c in results if not all(i == 1 for i in results[c])]
        cu = sum(1 for c in results if c in unbounded and all(i == 1 for i in results[c]))
        print(f"chambers reached {len(results)}/{len(chambers)} (unbounded {len(unbounded)}); clean {clean}; dirty {len(dirty)}; "
              f"unbounded clean {cu}/{len(unbounded)}; bounded clean {clean - cu}/{len(chambers) - len(unbounded)}")
        cc = sum(1 for c in results if c in nearcusp and all(i == 1 for i in results[c]))
        cn = sum(1 for c in results if c in nearnode and all(i == 1 for i in results[c]))
        print(f"cusp-adjacent chambers clean {cc}/{len(nearcusp)}; node-adjacent chambers clean {cn}/{len(nearnode)}")
        for x, idx, unb in dirty[:20]:
            c = [c for c in results if state[c][2] == x][0]
            print("   DIRTY chamber at x0 =", x, "index per j0:", idx, "UNBOUNDED" if unb else "bounded",
                  "cusp-adjacent" if c in nearcusp else "", "node-adjacent" if c in nearnode else "")
        self.state = state; self.results = results
        if self.n == 3 and dirty and getattr(self, "trace", False):
            import psl3
            c = [c for c in results if not all(i == 1 for i in results[c])][0]
            path = []
            while c is not None:
                path.append(c); c = self.parent[c][0] if self.parent[c] else None
            path.reverse()
            print("   BFS path from the seed chamber to the first dirty chamber (n = 3 slopes: (v, k), k = 3 cusp, 2 node):")
            for c in path:
                b, o, x = state[c]
                sl = [psl3.slope_of(psl3.braid_mat(w)) for w in b.words]
                cusps = [v for v, k in sl if k == 3]
                det = psl3.det(cusps[0], cusps[1]) if len(cusps) == 2 else None
                par = self.parent[c]
                via = f"via line {par[1]} at {par[2]:.4f}, blocks {self.wall_blocks(par[1], par[2])}, moves {par[3]}" if par else "seed"
                print(f"      chamber at x0 = {x:.4f}: index {results[c]}, slopes {sl}, det(cusps) = {det}   [{via}]")
        # validation against independent sirocco bases: same chamber => same chain-index profile (the factorizations
        # agree up to simultaneous conjugation by a transport braid; exact braid validation: validate_transport.sage)
        for tag in validate_tags:
            try:
                d = load(tag)
            except FileNotFoundError:
                continue
            x = complex(float(eval(d["x0re"])), float(eval(d["x0im"])))
            s = self.sig(x)
            if 0 in s or s not in rep:
                print(f"   validate {tag}: base point on a line, skipped"); continue
            c = find(s)
            if c not in state:
                print(f"   validate {tag}: chamber unreached"); continue
            bd = chain.Basis(self.n, d["words"], chain.bad_pieces(d))
            pd = [chain.chain_config(self.n, bd.bad, j0)["index"] for j0 in range(1, self.n + 1)]
            def degs(b):
                from collections import Counter
                cnt = Counter(j for S in chain.clusters(self.n, b.bad) for j in S); return sorted(cnt.values())
            print(f"   validate {tag} (x0={x}): sirocco chain index {pd} vs walk {results[c]}; tree degree sequences {degs(bd)} vs {degs(state[c][0])}")
        return results

    def align(self, basis, order, target_order):
        """cyclically rotate (basis, order) so that order == target_order (must be a rotation)."""
        r = len(order)
        for shift in range(r):
            if order[shift:] + order[:shift] == target_order:
                if shift == 0: return basis, order
                return chain.Basis(basis.n, basis.words[shift:] + basis.words[:shift],
                                   [((i_ - shift) % r, X, e) for (i_, X, e) in basis.bad]), target_order
        raise RuntimeError(f"orders differ by more than a rotation: {order} vs {target_order}")

if __name__ == "__main__":
    crit_tag, seed_tag = sys.argv[1], sys.argv[2]
    C = Chambers(crit_tag, seed_tag)
    if "--trace" in sys.argv:
        C.trace = True; sys.argv.remove("--trace")
    if len(sys.argv) > 3 and sys.argv[3] == "--wall":
        # the seed base point is at x0 = X + i*delta next to the wall line through the real critical values (or any
        # line): find the nearest line, its foot point m, and print the Hurwitz moves of the crossing seed -> conjugate side
        x = C.seed_x0
        i = min(range(len(C.L)), key=lambda i: abs(((x - C.L[i][0]) * C.L[i][1].conjugate()).imag))
        p, u, idx = C.L[i]; m = p + ((x - p) * u.conjugate()).real * u
        basis0 = chain.Basis(C.n, C.seed["words"], chain.bad_pieces(C.seed))
        b2, o2 = C.transport(basis0, list(C.perm), x, 2 * m - x, i, m)
        print("wall line", i, "foot", m, "blocks", C.wall_blocks(i, m), "moves:", ",".join(f"{p_}:{s_}" for p_, s_ in C.moves))
        sys.exit(0)
    kinds = ["far", "in", "nearc", "nearn", "colA", "colB"]
    C.run(validate_tags=[f"{crit_tag}_{k}" for k in kinds if f"{crit_tag}_{k}" != seed_tag] + sys.argv[3:])

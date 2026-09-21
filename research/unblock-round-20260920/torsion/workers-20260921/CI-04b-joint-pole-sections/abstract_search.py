#!/usr/bin/env python3
"""Abstract search for joint pole-section configurations (CI-04b, phase 3).

Skeleton (Theorem S of 02-result.md, VP/VQ clusters contracted, VF optional):
  corner tree C (phi = psi = oo), P-sections E_i (n_i, sum = mu) attached to
  corners with m = 1, Q-sections E'_k (n'_k, sum = mu) attached to corners with
  n = 1, D-type dicriticals E_j (lambda = e_j in [1, mu-1]) attached to corners,
  optional VF clusters (negative definite trees) hanging on D-types.
Equations (all derived in 02-result.md, section 2):
  (F_A) m_E w_E + sum_{Lambda_oo nbrs} m = 0     (E in C; w = self-intersection)
  (F_B) n_E w_E + sum_{Lambda'_oo nbrs} n = 0    (E in C)
  Ps:  w_i = -n_c/n_i ; Qs: w'_k = -m_c'/n'_k
  (Adj) (r_E + 1) w_E + sum_nbrs r = -2 + 2(A.E + B.E) for every E, with
        r = n_i - 1 (Ps), n'_k - 1 (Qs), e_j - 1 (Dd); A.E + B.E = 1 (Ps,Qs),
        m_c + n_c (Dd), 0 otherwise.
  bounds: r_E >= m_E + n_E - 1 on C (resonance), r_V >= 1 on VF, w <= -1 on
        C, Ps, Qs, VF; global: det = +-1, signature (1, r-1), K^2 = 10 - r,
        K.A = 2g - 2, K.B_Q = 2g' - 2 with g, g' >= 0; Chau: (m_c : n_c) equal
        for all Dd attachment corners.
Caps (reported): corner weights in [-W, -1], VF weights in [-W, -1],
components <= NMAX.  Evidence only.
"""
import sys
import itertools
from fractions import Fraction
import sympy as sp

W = int(sys.argv[1]) if len(sys.argv) > 1 else 6
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
MUS = [int(a) for a in sys.argv[3].split(',')] if len(sys.argv) > 3 else [2, 3, 4, 5, 6]
MAXVF = int(sys.argv[4]) if len(sys.argv) > 4 else 0     # max VF components in total
BP_MIN = int(sys.argv[5]) if len(sys.argv) > 5 else 2    # CHAU99-THMA + Theorem E: >= 2
JMIN = int(sys.argv[6]) if len(sys.argv) > 6 else 1      # D nonempty for mu > 1
ESLACK = int(sys.argv[7]) if len(sys.argv) > 7 else 0    # e_j <= mu - 1 + ESLACK (0 = strict budget)


def unlabeled_trees(c):
    """all trees on c vertices up to isomorphism, as edge lists."""
    if c == 1:
        return [[]]
    if c == 2:
        return [[(0, 1)]]
    seen, out = set(), []
    for seq in itertools.product(range(c), repeat=c - 2):
        deg = [1] * c
        for s in seq:
            deg[s] += 1
        edges = []
        seq = list(seq)
        for s in seq:
            leaf = min(i for i in range(c) if deg[i] == 1)
            edges.append((leaf, s))
            deg[leaf] -= 1
            deg[s] -= 1
        u, v = [i for i in range(c) if deg[i] == 1]
        edges.append((u, v))
        key = canon(c, edges)
        if key not in seen:
            seen.add(key)
            out.append(edges)
    return out


def canon(c, edges):
    adj = {i: set() for i in range(c)}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)

    def ahu(v, parent):
        return '(' + ''.join(sorted(ahu(w, v) for w in adj[v] if w != parent)) + ')'
    return min(ahu(v, -1) for v in range(c))


def solve_frac(M, b):
    """solve M x = b over Q (M nonsingular square, lists of Fractions)."""
    n = len(M)
    A = [row[:] + [b[i]] for i, row in enumerate(M)]
    for i in range(n):
        p = next((k for k in range(i, n) if A[k][i] != 0), None)
        if p is None:
            return None
        A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i and A[k][i] != 0:
                f = A[k][i] / A[i][i]
                A[k] = [x - f * y for x, y in zip(A[k], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


def det_int(M):
    """Bareiss determinant of an integer matrix."""
    n = len(M)
    A = [row[:] for row in M]
    sign, prev = 1, 1
    for i in range(n - 1):
        if A[i][i] == 0:
            p = next((k for k in range(i + 1, n) if A[k][i] != 0), None)
            if p is None:
                return 0
            A[i], A[p] = A[p], A[i]
            sign = -sign
        for k in range(i + 1, n):
            for j in range(i + 1, n):
                A[k][j] = (A[k][j] * A[i][i] - A[k][i] * A[i][j]) // prev
        prev = A[i][i]
    return sign * A[n - 1][n - 1]


def signature(M):
    """(positive, negative) inertia of a nonsingular symmetric integer matrix via
    Descartes' rule on the characteristic polynomial (all roots real)."""
    x = sp.symbols('x')
    cp = sp.Poly(sp.Matrix(M).charpoly(x).as_expr(), x)
    co = [c for c in cp.all_coeffs() if c != 0]
    pos = sum(1 for a, b in zip(co, co[1:]) if a * b < 0)
    cm = sp.Poly(cp.as_expr().subs(x, -x), x)
    com = [c for c in cm.all_coeffs() if c != 0]
    neg = sum(1 for a, b in zip(com, com[1:]) if a * b < 0)
    return (pos, neg)


def neg_def(M):
    """negative definite test for a small symmetric integer matrix."""
    n = len(M)
    for k in range(1, n + 1):
        d = det_int([row[:k] for row in M[:k]])
        if (-1) ** k * d <= 0:
            return False
    return True


def compositions(total, parts, lo=1):
    if parts == 0:
        if total == 0:
            yield ()
        return
    for a in range(lo, total - lo * (parts - 1) + 1):
        for rest in compositions(total - a, parts - 1, lo):
            yield (a,) + rest


def vf_clusters(size):
    """negative definite weighted trees on `size` vertices with weights in
    [-W,-1], together with an attachment vertex; returned as (edges, weights, att)."""
    out = []
    for edges in unlabeled_trees(size):
        for wts in itertools.product(range(-W, 0), repeat=size):
            M = [[0] * size for _ in range(size)]
            for i in range(size):
                M[i][i] = wts[i]
            for a, b in edges:
                M[a][b] = M[b][a] = 1
            if not neg_def(M):
                continue
            for att in range(size):
                out.append((edges, wts, att))
    return out


def search(mu, log):
    found = []
    stats = {'weight_vectors': 0, 'mult_ok': 0, 'r_ok': 0, 'dd_ok': 0, 'global': 0}
    for c in range(1, NMAX - 2 * BP_MIN + 1 - JMIN):
        for cedges in unlabeled_trees(c):
            cadj = {i: set() for i in range(c)}
            for a, b in cedges:
                cadj[a].add(b)
                cadj[b].add(a)
            for cw in itertools.product(range(-W, 0), repeat=c):
                WC = [[0] * c for _ in range(c)]
                for i in range(c):
                    WC[i][i] = cw[i]
                for a, b in cedges:
                    WC[a][b] = WC[b][a] = 1
                if not neg_def(WC):
                    continue
                stats['weight_vectors'] += 1
                WCf = [[Fraction(x) for x in row] for row in WC]
                for bq in range(BP_MIN, mu + 1):
                    for bp in range(BP_MIN, mu + 1):
                        budget = NMAX - c - bp - bq
                        if budget < JMIN:
                            continue
                        _inner(mu, c, cedges, cadj, cw, WC, WCf, bp, bq, budget, found, stats, log)
    return found, stats


def _inner(mu, c, cedges, cadj, cw, WC, WCf, bp, bq, budget, found, stats, log):
    # Q-sections: multiset of (corner, n'_k); m_C from (F_A)
    qdata = set()
    for ncomp in compositions(mu, bq):
        for att in itertools.product(range(c), repeat=bq):
            qdata.add(tuple(sorted(zip(att, ncomp))))
    pdata = set()
    for ncomp in compositions(mu, bp):
        for att in itertools.product(range(c), repeat=bp):
            pdata.add(tuple(sorted(zip(att, ncomp))))
    mC_cache = {}
    for qd in qdata:
        rhs = [Fraction(0)] * c
        for corner, nk in qd:
            rhs[corner] -= nk
        mC = solve_frac(WCf, rhs)
        if mC is None or any(x <= 0 or x.denominator != 1 for x in mC):
            continue
        mC_cache[qd] = [int(x) for x in mC]
    for pd in pdata:
        rhs = [Fraction(0)] * c
        for corner, ni in pd:
            rhs[corner] -= ni
        nC = solve_frac(WCf, rhs)
        if nC is None or any(x <= 0 or x.denominator != 1 for x in nC):
            continue
        nC = [int(x) for x in nC]
        for qd, mC in mC_cache.items():
            if any(mC[corner] != 1 for corner, ni in pd):
                continue
            if any(nC[corner] != 1 for corner, nk in qd):
                continue
            stats['mult_ok'] += 1
            _with_sections(mu, c, cedges, cadj, cw, WC, mC, nC, pd, qd, budget, found, stats, log)


CLUSTER_TABLE = {}


def cluster_table(mu, smax):
    """VF clusters: negative definite weighted trees (weights in [-W,-1]) of size
    s <= smax hanging on a D-type dicritical E_j (lambda = e) at one vertex.
    Their r-vector solves (r_V+1) w_V + sum_nbrs r = -2 (nbr E_j has r = e-1);
    we keep one representative per key (s, D, D', r_att, q) with D = det W_S,
    D' = det(W_S minus attachment row/col), q = r_S^T W_S r_S (Schur data)."""
    key = (mu, smax)
    if key in CLUSTER_TABLE:
        return CLUSTER_TABLE[key]
    table = {e: {} for e in range(1, mu + ESLACK)}
    for s in range(1, smax + 1):
        for edges in unlabeled_trees(s):
            for wts in itertools.product(range(-W, 0), repeat=s):
                WS = [[0] * s for _ in range(s)]
                for i in range(s):
                    WS[i][i] = wts[i]
                for a, b in edges:
                    WS[a][b] = WS[b][a] = 1
                if not neg_def(WS):
                    continue
                D = det_int(WS)
                WSf = [[Fraction(x) for x in row] for row in WS]
                for att in range(s):
                    minor = [[WS[i][j] for j in range(s) if j != att] for i in range(s) if i != att]
                    Dp = det_int(minor) if s > 1 else 1
                    for e in range(1, mu + ESLACK):
                        b = [Fraction(-2 - wts[v] - ((e - 1) if v == att else 0)) for v in range(s)]
                        rS = solve_frac(WSf, b)
                        if rS is None or any(x.denominator != 1 or x < 1 for x in rS):
                            continue
                        rS = [int(x) for x in rS]
                        q = sum(rS[i] * WS[i][j] * rS[j] for i in range(s) for j in range(s))
                        k = (s, D, Dp, rS[att], q)
                        table[e].setdefault(k, (edges, wts, att, rS))
    CLUSTER_TABLE[key] = table
    return table


NOCLUSTER = (0, 1, 0, 0, 0)


def _with_sections(mu, c, cedges, cadj, cw, WC, mC, nC, pd, qd, budget, found, stats, log):
    table = cluster_table(mu, MAXVF) if MAXVF else None
    WCf = [[Fraction(x) for x in row] for row in WC]
    for j in range(JMIN, budget + 1):
        for datt in itertools.combinations_with_replacement(range(c), j):
            slopes = {(Fraction(mC[a], nC[a])) for a in datt}
            if len(slopes) > 1:
                continue
            for es in itertools.product(range(1, mu + ESLACK), repeat=j):
                dd = sorted(zip(datt, es))
                if list(zip(datt, es)) != dd:
                    continue
                S = [0] * c
                for a, e in dd:
                    S[a] += e - 1
                for a, ni in pd:
                    S[a] += ni - 1
                for a, nk in qd:
                    S[a] += nk - 1
                rhs = [Fraction(-2 - S[i] - cw[i]) for i in range(c)]
                rC = solve_frac(WCf, rhs)
                if rC is None or any(x.denominator != 1 for x in rC):
                    continue
                rC = [int(x) for x in rC]
                if any(rC[i] < mC[i] + nC[i] - 1 for i in range(c)):
                    continue
                if any(rC[a] != nC[a] for a, ni in pd) or any(rC[a] != mC[a] for a, nk in qd):
                    continue
                stats['r_ok'] += 1
                # cluster choices per D-type (key or NOCLUSTER), total size <= budget - j
                options = []
                for a, e in dd:
                    opts = [NOCLUSTER] + (list(table[e].keys()) if table else [])
                    options.append(opts)
                for choice in itertools.product(*options):
                    if sum(k[0] for k in choice) > budget - j:
                        continue
                    wD, ok = [], True
                    for (a, e), k in zip(dd, choice):
                        num = 2 * (mC[a] + nC[a]) - 2 - rC[a] - k[3]
                        if num % e:
                            ok = False
                            break
                        wD.append(num // e)
                    if not ok:
                        continue
                    stats['dd_ok'] += 1
                    _global(mu, c, cedges, cw, mC, nC, rC, pd, qd, dd, wD, choice, table, found, stats, log)


def _global(mu, c, cedges, cw, mC, nC, rC, pd, qd, dd, wD, choice, table, found, stats, log):
    names, wts, lam, mm, nn, edges, dd_idx = [], [], [], [], [], [], []
    for i in range(c):
        names.append('C%d' % i)
        wts.append(cw[i])
        lam.append(rC[i] + 1 - 2 * mC[i] - 2 * nC[i])
        mm.append(mC[i])
        nn.append(nC[i])
    edges += list(cedges)
    for a, ni in pd:
        if nC[a] % ni:
            return
        idx = len(names)
        names.append('P%d@C%d' % (ni, a))
        wts.append(-nC[a] // ni)
        lam.append(-ni)
        mm.append(0)
        nn.append(ni)
        edges.append((a, idx))
    for a, nk in qd:
        if mC[a] % nk:
            return
        idx = len(names)
        names.append('Q%d@C%d' % (nk, a))
        wts.append(-mC[a] // nk)
        lam.append(-nk)
        mm.append(nk)
        nn.append(0)
        edges.append((a, idx))
    for (a, e), w in zip(dd, wD):
        idx = len(names)
        dd_idx.append(idx)
        names.append('D%d@C%d' % (e, a))
        wts.append(w)
        lam.append(e)
        mm.append(0)
        nn.append(0)
        edges.append((a, idx))
    r0 = len(names)
    M = [[0] * r0 for _ in range(r0)]
    for i in range(r0):
        M[i][i] = wts[i]
    for a, b in edges:
        M[a][b] = M[b][a] = 1
    k = [l - 1 for l in lam]
    # cluster corrections (Schur complement): diagonal w_j -> w_j - D'_j/D_j
    Mf = [[Fraction(x) for x in row] for row in M]
    Dprod, K2extra, s_tot = 1, 0, 0
    for idx, (a, e), key in zip(dd_idx, dd, choice):
        s, D, Dp, ratt, q = key
        if s == 0:
            continue
        Mf[idx][idx] -= Fraction(Dp, D)
        Dprod *= D
        K2extra += q + 2 * ratt * (e - 1)
        s_tot += s
    r = r0 + s_tot
    # determinant of Mf (rational Gaussian elimination)
    A = [row[:] for row in Mf]
    detf = Fraction(1)
    for i in range(r0):
        p = next((t for t in range(i, r0) if A[t][i] != 0), None)
        if p is None:
            return
        if p != i:
            A[i], A[p] = A[p], A[i]
            detf = -detf
        detf *= A[i][i]
        for t in range(i + 1, r0):
            if A[t][i] != 0:
                f = A[t][i] / A[i][i]
                A[t] = [x - f * y for x, y in zip(A[t], A[i])]
    KA = sum(k[i] * M[i][j] * mm[j] for i in range(r0) for j in range(r0))
    KB = sum(k[i] * M[i][j] * nn[j] for i in range(r0) for j in range(r0))
    if KA % 2 or KB % 2 or KA < -2 or KB < -2:
        stats['fail_genus'] = stats.get('fail_genus', 0) + 1
        return
    if Dprod * detf not in (1, -1):
        stats['fail_det'] = stats.get('fail_det', 0) + 1
        dv = int(Dprod * detf)
        if stats['fail_det'] <= 3:
            log('  LATTICE-STAGE (det=%d) mu=%d: %s clusters=%s' % (dv, mu, ' '.join(
                '%s[w=%d,lam=%d,m=%d,n=%d]' % (names[i], wts[i], lam[i], mm[i], nn[i]) for i in range(r0)), choice))
        stats.setdefault('det_mod_mu', {})
        stats['det_mod_mu'][dv % mu] = stats['det_mod_mu'].get(dv % mu, 0) + 1
        stats.setdefault('det_values', {})
        stats['det_values'][dv] = stats['det_values'].get(dv, 0) + 1
        return
    K2 = sum(k[i] * M[i][j] * k[j] for i in range(r0) for j in range(r0)) + K2extra
    if K2 != 10 - r:
        stats['fail_K2'] = stats.get('fail_K2', 0) + 1
        return
    sig = signature([[sp.Rational(x.numerator, x.denominator) for x in row] for row in Mf])
    if sig != (1, r0 - 1):
        stats['fail_sig'] = stats.get('fail_sig', 0) + 1
        return
    stats['global'] += 1
    rec = dict(mu=mu, names=names, wts=wts, lam=lam, m=mm, n=nn, edges=edges,
               g=(KA + 2) // 2, gq=(KB + 2) // 2, clusters=choice)
    found.append(rec)
    cl = []
    for (a, e), key in zip(dd, choice):
        if key[0]:
            ed, wv, att, rS = table[e][key]
            cl.append('VF on D%d@C%d: edges=%s w=%s att=%d r=%s' % (e, a, ed, wv, att, rS))
    log('  FOUND mu=%d r=%d g=%d g\'=%d: %s%s' % (mu, r, rec['g'], rec['gq'],
        ' '.join('%s[w=%d,lam=%d,m=%d,n=%d]' % (names[i], wts[i], lam[i], mm[i], nn[i])
                 for i in range(r0)), (' | ' + '; '.join(cl)) if cl else ''))


if __name__ == '__main__':
    print('abstract_search: W=%d NMAX=%d mus=%s MAXVF=%d BP_MIN=%d JMIN=%d ESLACK=%d' % (W, NMAX, MUS, MAXVF, BP_MIN, JMIN, ESLACK))
    total = 0
    for mu in MUS:
        found, stats = search(mu, print)
        print('mu=%d: %d configurations; stats %s' % (mu, len(found), stats))
        total += len(found)
    print('TOTAL configurations found:', total)

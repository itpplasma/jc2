# basis.py -- straight-arm geometric basis from a Gaussian-rational base value (Sage-free port of sa_basis.sage):
# arm_i = segment x0 -> nearest vertex of the square of half-side eps around (the 1e-8 Gaussian rounding of) c_i,
# square counterclockwise, back; factors in increasing argument of c_i - x0.  Local pieces (the conjugate positive
# form of sa_basis) are computed geometrically: the strands at the square vertex v are grouped by the singular
# points of the fibre over c_i, each group is shrunk homothetically (a certified linear motion) until the groups
# are consecutive in the real order, and the factorization  beta = gather^-1 b_sq gather = prod_k alpha_k  (alpha_k
# = the PL braid of the group's strands alone, shifted to its block) is VERIFIED exactly by the faithful Artin
# action.  Then factor = gamma beta gamma^-1 with gamma = arm . gather, X_k = <g_a : a in block_k> . gamma^-1.
import os, sys, math, cmath
from fractions import Fraction as Fr
import numpy as np
import mono
from mono import Curve, CertFail, pl_word, winv, gauss
import paths  # noqa: F401  (puts R1-clean-chain on sys.path)
import freegrp as F


def artin_equal(n, w1, w2):
    return all(F.act(n, [j], w1) == F.act(n, [j], w2) for j in range(1, n + 1))


def seg_dist(P, A, B):
    AB = B - A; t0 = ((P - A) * AB.conjugate()).real / abs(AB) ** 2
    t0 = min(max(t0, 0), 1); return abs(P - (A + t0 * AB))


def singular_fibre(C, c, tol=1e-9):
    """singular points over x = c: multiple roots of p - c are the roots r of p' with p(r) = c (multiplicity 1 + that
    of r in p'); simple roots are Newton-polished; points (t-groups) are merged when their y agree to relative 1e-9.
    Returns (list of groups = lists of t-roots with multiplicity, all t-roots)."""
    ts = np.roots(np.concatenate([C.pn[:-1], [C.pn[-1] - c]]))
    rs = np.roots(C.dpn) if len(C.dpn) > 1 else np.array([])
    mult = []
    for r in rs:
        if abs(np.polyval(C.pn, r) - c) < 1e-7 * (1 + abs(c)):
            for m in mult:
                if abs(m[0] - r) < 1e-6 * (1 + abs(r)): m[1] += 1; break
            else: mult.append([r, 2])
    pts = [(m[0], m[1]) for m in mult]
    used = np.zeros(len(ts), bool)
    for r, k in pts:
        idx = np.argsort(np.abs(ts - r))[:k]; used[idx] = True
    for i, t_ in enumerate(ts):
        if not used[i]: pts.append((C.newton([t_], c)[0], 1))
    ys = [complex(np.polyval(C.qn, t_)) for t_, k in pts]
    groups = []
    for (t_, k), yv in zip(pts, ys):
        for g in groups:
            if abs(g[0] - yv) < tol * (1 + abs(g[0]) + abs(yv)):
                g[1] += [t_] * k; break
        else:
            groups.append([yv, [t_] * k])
    return [g[1] for g in groups if len(g[1]) >= 2], ts


def local_pieces(C, c, Pv, tv, sq_cfg, arm_word, n):
    sing, ts = singular_fibre(C, c)
    if not sing: raise CertFail("no singular point in fibre")
    near = [int(np.argmin(np.abs(ts - tv[j]))) for j in range(n)]      # strand j -> nearest root over c
    blocks = []
    for g in sing:
        gi = set()
        for t_ in set(g):
            gi.update(int(i) for i in np.argsort(np.abs(ts - t_))[:g.count(t_)])
        S = [j for j in range(n) if near[j] in gi]
        if len(S) != len(g): raise CertFail(f"cluster size {len(S)} != multiplicity {len(g)}")
        blocks.append(S)
    # gather: homothety of every group towards its centroid
    Pg = np.array(Pv, dtype=complex)
    others_all = set(range(n)) - set(j for S in blocks for j in S)
    cents = [sum(Pv[j] for j in S) / len(S) for S in blocks]
    R = [max(abs(Pv[j] - g) for j in S) for S, g in zip(blocks, cents)]
    for k, (S, g) in enumerate(zip(blocks, cents)):
        for j in range(n):
            if j not in S and abs(Pv[j] - g) <= 1.01 * R[k]: raise CertFail("gather disc not empty")
        for l in range(len(blocks)):
            if l != k and abs(cents[l] - g) <= 1.01 * (R[k] + R[l]): raise CertFail("gather discs meet")
    for k, (S, g) in enumerate(zip(blocks, cents)):
        rr = lambda z: (z * mono.ROT).real
        dre = [abs(rr(Pv[j]) - rr(g)) for j in others_all] + \
              [abs(rr(cents[l]) - rr(g)) for l in range(len(blocks)) if l != k]
        gap = min(dre) if dre else float("inf")
        lam = min(1.0, 0.2 * gap / R[k])
        if lam * R[k] < 1e-9 * (1 + abs(g)): raise CertFail(f"gather gap (real-part tie) R={R[k]:.2e} gap={gap:.2e} g={abs(g):.2e} m={len(S)}")
        for j in S: Pg[j] = g + lam * (Pv[j] - g)
    gather = pl_word([Pv, Pg])
    def G(cfg):
        out = np.array(cfg, dtype=complex)
        for i in range(n):
            k = int(np.argmin(np.abs(Pv - cfg[i]))); assert abs(Pv[k] - cfg[i]) == 0
            out[i] = Pg[k]
        return out
    path = [Pg, Pv] + list(sq_cfg[1:]) + [G(sq_cfg[-1])]
    beta = pl_word(path)
    posg = sorted(range(n), key=lambda j: (Pg[j] * mono.ROT).real)
    prod = []; pieces = []
    for S in blocks:
        pp = sorted(posg.index(j) for j in S)
        if pp != list(range(pp[0], pp[0] + len(S))): raise CertFail("gathered block not consecutive")
        a = pl_word(path, strands=S)
        sh = [(abs(x) + pp[0]) * (1 if x > 0 else -1) for x in a]
        prod += sh
        if sh:
            pieces.append(dict(strands=[pp[0] + 1 + i for i in range(len(S))], expsum=sum(1 if x > 0 else -1 for x in sh),
                               alpha=sh, gamma=arm_word + gather))
    if not artin_equal(n, beta, prod): raise CertFail("local factorization not verified")
    return pieces


def straight_arm_basis(C, cv, x0, epsdiv=6, den=10 ** 8, name="curve"):
    """C: Curve; cv: list of certified critical values (complex); x0: (Fraction re, Fraction im)."""
    n = C.n
    x0c = complex(float(x0[0]), float(x0[1]))
    pts = list(cv)
    approx = [complex(*map(float, gauss(c, den))) for c in pts]
    spacing = min(abs(a - b) for i, a in enumerate(pts) for b in pts[i + 1:]) if len(pts) > 1 else 1.0
    margin = min([seg_dist(c, x0c, cj) for i, c in enumerate(pts) for j, cj in enumerate(pts) if i != j] + [1e9])
    dmin = min([spacing, margin] + [abs(x0c - a) for a in pts])
    eps = round(dmin / epsdiv * 10 ** 7) / 10 ** 7 if den <= 10 ** 8 else dmin / epsdiv
    if not (eps > 0 and all(abs(approx[i] - pts[i]) < eps / 10 for i in range(len(pts)))):
        raise CertFail("eps too small for the rounding")
    t0 = C.fibre_roots(x0c)
    bx = C._boxes(x0c, 0.0, t0)
    if bx is None: raise CertFail("base fibre not certified")
    T0, Y0 = bx
    y0 = C.ypts(t0)
    re = sorted((float(Y.real.mid()) - float(Y.real.rad()), float(Y.real.mid()) + float(Y.real.rad())) for Y in Y0)
    if any(a[1] >= b[0] for a, b in zip(re, re[1:])): raise CertFail("base fibre real parts not separated")
    order = sorted(range(len(pts)), key=lambda i: cmath.phase(pts[i] - x0c))
    words, pieces = [], []
    for bi, i in enumerate(order):
        c = approx[i]
        sq = [c + eps * (1 + 1j), c + eps * (-1 + 1j), c + eps * (-1 - 1j), c + eps * (1 - 1j)]
        k = min(range(4), key=lambda k: abs(sq[k] - x0c))
        ring = sq[k:] + sq[:k]
        arm_cfg, tv, Tv = C.track([x0c, ring[0]], t0, y0, T0)
        Pv = arm_cfg[-1]
        sq_cfg, _, _ = C.track(ring + [ring[0]], tv, Pv, Tv, snap=Pv)
        arm = pl_word(arm_cfg); bsq = pl_word(sq_cfg)
        words.append(arm + bsq + winv(arm))
        for pc in local_pieces(C, pts[i], Pv, tv, sq_cfg, arm, n):
            pc["braid"] = bi
            pc["X"] = [F.act(n, [a], winv(pc["gamma"])) for a in pc["strands"]]
            pieces.append(pc)
    expsum = sum(1 if a > 0 else -1 for w in words for a in w)
    return dict(name=name, n=n, s=C.s, pc=C.pc, qc=C.qc, x0re=str(x0[0]), x0im=str(x0[1]),
                spacing=spacing, margin=margin, eps=eps,
                critical_values=[[pts[i].real, pts[i].imag] for i in order], expsum=expsum,
                single=len(pieces) == len(words), words=words, pieces=pieces)

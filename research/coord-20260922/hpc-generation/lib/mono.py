# mono.py -- certified braid monodromy of the x-projection of t -> (p(t), q(t)), p, q in Z[t], with python-flint
# ball arithmetic; Sage-free replacement for sa_basis.sage / crit_values.sage (R1-straight-arm).
# Certification of a path piece [xa, xb]: for the ball X containing the piece, every t-root of p(t) - x (x in X) is
# isolated in a box T_j by the Krawczyk test (K(T_j) inside T_j and |1 - Y p'(T_j)| < 1), so each strand y_j(x) =
# q(t_j(x)) is analytic on the piece; its deviation from the chord between the representatives is bounded by the
# curvature bound plus the certified representative errors, and the chords are kept farther apart than the sum of
# the deviations: the straight homotopy true path -> PL path stays in the configuration space (legs at the shared
# representatives cancel).  The Artin word of the PL path is read off exactly (real-part crossings, sign from the
# imaginary parts; Fraction fallback).
import math, cmath
from fractions import Fraction as Fr
import numpy as np
from flint import acb, arb, acb_poly, fmpz_poly
import flint

ROT = 1.0 + 0.0j    # y-plane rotation used by pl_word (1: sirocco frame; another unit on a real-part tie)
SIGN = -1         # crossing sign convention; fixed by the sirocco replay (smoke test)


def _ctx(names):
    try:
        return flint.fmpz_mpoly_ctx.get(names, 'lex')
    except Exception:
        return flint.fmpz_mpoly_ctx.get_context(len(names), flint.Ordering.lex, names=names)


def gauss(z, den):
    return (Fr(round(z.real * den), den), Fr(round(z.imag * den), den))


class CertFail(Exception):
    pass


class Curve:
    def __init__(self, pc, qc):
        """pc, qc: integer coefficient lists, lowest degree first."""
        self.pc = [int(c) for c in pc]; self.qc = [int(c) for c in qc]
        while self.pc[-1] == 0: self.pc.pop()
        while self.qc[-1] == 0: self.qc.pop()
        self.n = len(self.pc) - 1; self.s = len(self.qc) - 1
        self.P = acb_poly(self.pc); self.dP = self.P.derivative()
        self.Q = acb_poly(self.qc); self.dQ = self.Q.derivative()
        self.pn = np.array(self.pc[::-1], dtype=complex); self.dpn = np.polyder(self.pn)
        self.qn = np.array(self.qc[::-1], dtype=complex)

    # ------------------------------------------------------------------ critical values
    def critical_values(self):
        """certified critical values of the x-projection: roots of sqf(Disc_y Res_t(p - x, q - y)); label = branch
        (root of Res_t(p', p - x)) or node. Returns list of (complex midpoint, label, radius)."""
        ctx = _ctx(('t', 'x', 'y')); t, x, y = ctx.gens()
        p = sum(c * t ** i for i, c in enumerate(self.pc)); q = sum(c * t ** i for i, c in enumerate(self.qc))
        F = (p - x).resultant(q - y, 't'); D = F.discriminant('y')
        Br = (p - x).resultant(p.derivative('t'), 't')
        def uni(G):
            dd = G.to_dict(); deg = max(k[1] for k in dd)
            c = [0] * (deg + 1)
            for k, v in dd.items(): c[k[1]] += int(v)
            return fmpz_poly(c)
        Dp = uni(D); Bp = uni(Br)
        sq = Dp // Dp.gcd(Dp.derivative())
        bb = sq.gcd(Bp)
        roots = [r for r, m in sq.complex_roots()]
        broots = [r for r, m in bb.complex_roots()] if bb.degree() > 0 else []
        out = []
        for r in roots:
            z = complex(float(r.real.mid()), float(r.imag.mid()))
            rad = float(r.real.rad()) + float(r.imag.rad())
            lab = "branch" if any(r.overlaps(b) for b in broots) else "node"
            out.append((z, lab, rad))
        self.D = Dp; self.sqf = sq
        return out

    # ------------------------------------------------------------------ fibre tracking
    def newton(self, t, x, it=40):
        t = np.array(t, dtype=complex)
        for _ in range(it):
            f = np.polyval(self.pn, t) - x; d = np.polyval(self.dpn, t)
            st = f / d; t = t - st
            if np.max(np.abs(st)) < 1e-15 * (1 + np.max(np.abs(t))): break
        return t

    def fibre_roots(self, x):
        c = self.pn.copy(); c[-1] -= x
        return self.newton(np.roots(c), x)

    def ypts(self, t):
        return np.polyval(self.qn, t)

    def _kraw(self, x_mid, hx, cm):
        """Krawczyk boxes T_j (one root of p(t) - x in T_j for every x in the box (x_mid, hx)), pairwise disjoint;
        None if not certified."""
        n = len(cm)
        X = acb(arb(x_mid.real, hx), arb(x_mid.imag, hx))
        dmin = [min(abs(cm[j] - cm[k]) for k in range(n) if k != j) for j in range(n)]
        T = []
        for j in range(n):
            c = complex(cm[j]); ca = acb(c.real, c.imag)
            d = complex(np.polyval(self.dpn, c))
            rho = max(6.0 * hx / abs(d), 1e-13 * (1 + abs(c)))
            if rho > 0.3 * dmin[j]: return None
            Tj = acb(arb(c.real, rho), arb(c.imag, rho))
            yinv = 1.0 / d; Yi = acb(yinv.real, yinv.imag)
            K = ca - Yi * (self.P(ca) - X) + (1 - Yi * self.dP(Tj)) * (Tj - ca)
            lim = 0.999 * rho
            if abs(float(K.real.mid()) - c.real) + float(K.real.rad()) >= lim: return None
            if abs(float(K.imag.mid()) - c.imag) + float(K.imag.rad()) >= lim: return None
            M = abs(1 - Yi * self.dP(Tj))
            if float(M.mid()) + float(M.rad()) >= 1: return None
            T.append(Tj)
        for j in range(n):
            for k in range(j):
                if T[j].overlaps(T[k]): return None
        return T

    def _boxes(self, x_mid, hx, cm):
        """T boxes and the enclosures Y_j = q(c_j) + q'(T_j)(T_j - c_j) of the fibre points (used at single points)."""
        T = self._kraw(x_mid, hx, cm)
        if T is None: return None
        Y = []
        for j, Tj in enumerate(T):
            c = complex(cm[j]); ca = acb(c.real, c.imag)
            Y.append(self.Q(ca) + self.dQ(Tj) * (Tj - ca))
        return T, Y

    def _rep_err(self, x, tb, yb, T):
        """certified bound |rep_j - y_j(x)| for representatives yb at the point x; also checks that the certified
        root at x lies in T_j (strand identity). None if not certified."""
        bx = self._boxes(x, 0.0, tb)
        if bx is None: return None
        Tb, Yb = bx
        e = []
        for j in range(len(tb)):
            if not T[j].contains(Tb[j]): return None
            dr = abs(yb[j].real - float(Yb[j].real.mid())) + float(Yb[j].real.rad())
            di = abs(yb[j].imag - float(Yb[j].imag.mid())) + float(Yb[j].imag.rad())
            e.append(math.hypot(dr, di) * (1 + 1e-12) + 1e-300)
        return e

    def _curv(self, T):
        """sup over T_j of |d^2 y / d x^2| = |(q'' p' - q' p'') / p'^3| (upper bound)."""
        if not hasattr(self, "d2P"):
            self.d2P = self.dP.derivative(); self.d2Q = self.dQ.derivative()
        out = []
        for Tj in T:
            dp = self.dP(Tj)
            g = (self.d2Q(Tj) * dp - self.dQ(Tj) * self.d2P(Tj)) / (dp * dp * dp)
            a = abs(g); out.append(float(a.mid()) + float(a.rad()))
        return out

    def track(self, pts, t0, y0, T0, snap=None, maxpieces=400000):
        """certified tracking along the polyline pts (complex) from roots t0 / representatives y0 at pts[0] (T0: the
        certified root boxes there). Piece [xa, xb]: Krawczyk boxes T_j over the piece; the true strand deviates from
        the chord between the representatives by at most delta_j = sqrt2 |xb - xa|^2 sup|y''| / 8 + max(rep errors);
        the chords must keep |L_j - L_k| > delta_j + delta_k, so the straight homotopy true -> PL stays in the
        configuration space. snap: representatives to end on. Returns (configs, t_end, T_last)."""
        configs = [np.array(y0)]; t = np.array(t0); ycur = np.array(y0)
        ea = self._rep_err(pts[0], t, ycur, T0)
        if ea is None: raise CertFail("start not certified")
        Tprev = T0; npieces = 0; nseg = len(pts) - 1; n = len(t)
        for iseg, (xa0, xb0) in enumerate(zip(pts, pts[1:])):
            L = abs(xb0 - xa0); tau = 0.0; h = 0.05
            while tau < 1.0:
                h = min(h, 1.0 - tau)
                while True:
                    npieces += 1
                    if npieces > maxpieces or h < 1e-14: raise CertFail("tracking stalled")
                    last = h >= 1.0 - tau - 1e-15
                    xa = xa0 + tau * (xb0 - xa0); xb = xb0 if last else xa0 + (tau + h) * (xb0 - xa0)
                    xm = 0.5 * (xa + xb); hx = 0.5 * abs(xb - xa) * (1 + 1e-9) + 1e-300
                    cm = self.newton(t, xm)
                    if np.max(np.abs(cm - t)) > 0.25 * min(abs(t[j] - t[k]) for j in range(n) for k in range(j)):
                        h *= 0.5; continue
                    T = self._kraw(xm, hx, cm)
                    if T is None: h *= 0.5; continue
                    if any(Tprev[j].overlaps(T[k]) for j in range(n) for k in range(n) if j != k):
                        h *= 0.5; continue
                    tb = self.newton(cm, xb); yb = self.ypts(tb)
                    if snap is not None and iseg == nseg - 1 and last:
                        idx = [int(np.argmin(np.abs(snap - yb[j]))) for j in range(n)]
                        if len(set(idx)) != n: raise CertFail("snap mismatch")
                        yb = np.array([snap[k] for k in idx])
                    eb = self._rep_err(xb, tb, yb, T)
                    if eb is None: h *= 0.5; continue
                    Mc = self._curv(T); ch = math.sqrt(2) * (2 * hx) ** 2 / 8
                    dl = [ch * Mc[j] + max(ea[j], eb[j]) for j in range(n)]
                    ok = True
                    for j in range(n):
                        for k in range(j):
                            if _segdist0(ycur[j] - ycur[k], yb[j] - yb[k]) <= dl[j] + dl[k]:
                                ok = False; break
                        if not ok: break
                    if not ok: h *= 0.5; continue
                    break
                tau = 1.0 if last else tau + h; h *= 1.6; Tprev = T; t = tb; ycur = yb; ea = eb; configs.append(yb)
        self.npieces = getattr(self, "npieces", 0) + npieces
        return configs, t, Tprev


def _segdist0(a, b):
    """distance from 0 to the segment [a, b] in C (with a relative safety factor)."""
    d = b - a; L2 = d.real * d.real + d.imag * d.imag
    s = 0.0 if L2 == 0 else min(1.0, max(0.0, -(a.real * d.real + a.imag * d.imag) / L2))
    return abs(a + s * d) * (1 - 1e-12)


# ---------------------------------------------------------------------- PL braid words
def _events(A, B, num):
    m = len(A); ev = []
    for a in range(m):
        for b in range(a + 1, m):
            da = num(A[a].real) - num(A[b].real); db = num(B[a].real) - num(B[b].real)
            if da == 0 or db == 0: raise CertFail("real-part tie at a representative")
            if (da > 0) != (db > 0):
                tau = da / (da - db)
                im = (num(A[a].imag) + tau * (num(B[a].imag) - num(A[a].imag))) - \
                     (num(A[b].imag) + tau * (num(B[b].imag) - num(A[b].imag)))
                ev.append((tau, a, b, im))
    ev.sort(key=lambda e: e[0])
    return ev


def _step(A, B, pos, word, exact):
    num = (lambda v: Fr(v)) if exact else float
    ev = _events(A, B, num)
    if not exact:
        for e in ev:
            if abs(e[3]) < 1e-9: return False
        for e1, e2 in zip(ev, ev[1:]):
            if abs(e1[0] - e2[0]) < 1e-9: return False
    else:
        for e in ev:
            if e[3] == 0: raise CertFail("PL strands meet")
    pos = list(pos); w = []
    k = 0
    while k < len(ev):
        grp = [e for e in ev[k:] if e[0] == ev[k][0]]; k += len(grp)
        pend = grp
        while pend:
            for e in pend:
                pa, pb = pos.index(e[1]), pos.index(e[2])
                if abs(pa - pb) == 1: break
            else:
                if exact: raise CertFail("non-adjacent simultaneous crossing")
                return False
            pend.remove(e)
            lo = min(pa, pb); left = pos[lo]
            imleft = e[3] if left == e[1] else -e[3]
            w.append(SIGN * (1 if imleft > 0 else -1) * (lo + 1))
            pos[pa], pos[pb] = pos[pb], pos[pa]
    word.extend(w)
    return pos


def pl_word(configs, strands=None):
    """Artin word (Tietze) of the PL path through configs (arrays of complex), optionally restricted to strands."""
    if strands is not None:
        configs = [np.array([c[j] for j in strands]) for c in configs]
    if ROT != 1:
        configs = [np.asarray(c) * ROT for c in configs]
    m = len(configs[0])
    pos = sorted(range(m), key=lambda j: configs[0][j].real)
    word = []
    for A, B in zip(configs, configs[1:]):
        r = _step(A, B, pos, word, False)
        if r is False:
            r = _step(A, B, pos, word, True)
        pos = r
    return word


def winv(w):
    return [-a for a in reversed(w)]

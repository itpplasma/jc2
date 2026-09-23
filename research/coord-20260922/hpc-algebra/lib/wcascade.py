"""Weighted-degree Lemma-S cascade (subclass of cex-shape-search/lcascade.Cascade).

Identical to Cascade when dw = (1,1).  For a positive weight dw = (d1,d2) the
Lemma-S cut 'degree > 2 - deg P' becomes 'dw-degree > d1 + d2 - dw(P_top)'
(the dw-degree of the J monomial x^(1-r al) y^(1-r be)); P's dw-top must be the
single monomial M^r (asserted).  Use: chart cells whose (1,1)-top form is not
monomial but whose (2,1)-top is (C42, C45 of the d=24 list).
"""
from lcascade import Cascade
import flint


class WCascade(Cascade):
    def __init__(self, al, be, r, s, supp, rho, p=1000003, fixed_zero=(),
                 drop_t=None, extra_names=(), dw=(1, 1)):
        self.al, self.be, self.r, self.s, self.p = al, be, r, s, p
        self.rho = rho
        self.dw = dw
        d1, d2 = dw
        gw = d1 * al + d2 * be                      # dw-degree of M
        self.dP, self.dQ = r * gw, s * gw
        self.Dstar = d1 + d2 - self.dP              # dw-degree of the J monomial
        top = (r * al, r * be)
        self.top = top
        vtop = rho[0] * top[0] + rho[1] * top[1]
        self.pv = {}
        names = []
        for (a, b) in sorted(supp):
            if (a, b) == top or (a, b) in fixed_zero:
                continue
            dfc = vtop - (rho[0] * a + rho[1] * b)
            assert dfc > 0, ("top not unique rho-max", (a, b))
            assert d1 * (a - top[0]) + d2 * (b - top[1]) < 0, ("top not dw-max", (a, b))
            self.pv[(a, b)] = len(names)
            names.append("p_%d_%d" % (a, b))
        self.tset = [t for t in range(s, -10**6, -1) if t * gw > self.Dstar]
        self.cv = {}
        for t in self.tset:
            if t == s or (t >= 0 and t % r == 0):
                continue
            if drop_t is not None and t in drop_t:
                continue
            self.cv[t] = len(names)
            names.append("c_%s" % (t if t >= 0 else "m%d" % -t))
        for n in extra_names:
            names.append(n)
        self.names = names
        self.ctx = flint.nmod_mpoly_ctx.get(tuple(names), modulus=p)
        gens = self.ctx.gens()
        self.gens = gens
        self.one = self.ctx.from_dict({(0,) * len(names): 1})
        self.W = {}
        for (a, b), i in self.pv.items():
            j = vtop - (rho[0] * a + rho[1] * b)
            self.W.setdefault(j, {})[(a - top[0], b - top[1])] = gens[i]
        self.vtop = vtop
        self.vM = rho[0] * al + rho[1] * be
        self.G = {}
        self.subs = {}
        self.inv = {}

    def wdeg(self, e):
        return self.dw[0] * e[0] + self.dw[1] * e[1]

    def keep(self, t, rel):
        return self.wdeg((t * self.al + rel[0], t * self.be + rel[1])) >= self.Dstar

    def constraints(self, L):
        eqs, jc = [], None
        jm = (1 - self.r * self.al, 1 - self.r * self.be)
        for e, v in self.T_layer(L).items():
            if e == jm:
                jc = v * self.fr(-self.r * (self.al - self.be))
                continue
            if min(e) < 0 and self.wdeg(e) > self.Dstar and not v.is_zero():
                eqs.append(v)
        return eqs, jc

    def last_layer(self):
        """Largest rho-deficiency (below rho(M^s)) of an exponent e with
        e1 <= s al, e2 <= s be, dw(e) >= Dstar (a finite polygon; scan it)."""
        w1, w2 = self.rho
        d1, d2 = self.dw
        sa, sb, D = self.s * self.al, self.s * self.be, self.Dstar
        e1min = -((sb * d2 - D) // d1) - 1
        best = None
        for e1 in range(e1min, sa + 1):
            # smallest e2 with d1 e1 + d2 e2 >= D
            lo = -((d1 * e1 - D) // d2)
            for e2 in (lo, sb):
                if e2 > sb or d1 * e1 + d2 * e2 < D:
                    continue
                v = w1 * e1 + w2 * e2
                best = v if best is None or v < best else best
        return w1 * sa + w2 * sb - best

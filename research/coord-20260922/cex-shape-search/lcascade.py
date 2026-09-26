"""Laurent S-cascade engine (GF(p)) for a Keller pair with monomial top forms.

Setting (see proof.md s.1).  P has top monomial M^r, M = x^al y^be primitive,
Q has top M^s, gcd(r,s)=1.  S = P^(1/r) = M (1+W)^(1/r) in the cone-series
ring.  S-lemma: [P,Q] in K^x  <=>  there are c_t (t in Tset) with c_s = 1 such
that T = sum_t c_t S^t has zero coefficient at every monomial x^i y^j with
min(i,j) < 0 and (1,1)-degree i+j > Dstar := 2 - deg P, and then
[P,Q] = -r(al-be) * [x^(1-r al) y^(1-r be)] T  (Q := nonneg part of T).

Engine: generic weight RHO = (w1,w2) on x,y used ONLY to order the cascade
(layer = rho-deficiency below the top).  Monomials are handled in absolute
(x,y) exponents; W's support must lie in a strictly convex cone on which both
RHO and (1,1) are negative (checked).  Layers L = 0,1,2,...: at layer L we
compute the T coefficients of rho-degree  rho(M^s) - L  and return the
constraint polynomials (in variables of P of rho-deficiency < L and c_t).
"""
import flint
from fractions import Fraction as Fr

class Cascade:
    def __init__(self, al, be, r, s, supp, rho, p=1000003, fixed_zero=(),
                 drop_t=None, extra_names=()):
        self.al, self.be, self.r, self.s, self.p = al, be, r, s, p
        self.rho = rho
        g = al + be
        self.dP, self.dQ = r * g, s * g
        self.Dstar = 2 - self.dP                    # (1,1)-degree of J layer
        top = (r * al, r * be)
        self.top = top
        vtop = rho[0] * top[0] + rho[1] * top[1]
        # P variables: monomial (a,b) != top, not fixed to zero
        self.pv = {}
        names = []
        for (a, b) in sorted(supp):
            if (a, b) == top or (a, b) in fixed_zero:
                continue
            dfc = vtop - (rho[0] * a + rho[1] * b)
            assert dfc > 0, ("top not unique rho-max", (a, b))
            assert (a - top[0]) + (b - top[1]) < 0
            self.pv[(a, b)] = len(names)
            names.append("p_%d_%d" % (a, b))
        # t-set: t*g > Dstar, t != s, t not a nonneg multiple of r
        self.tset = [t for t in range(s, -10**6, -1) if t * g > self.Dstar]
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
        # W components by rho-deficiency j: dict (e1,e2) -> poly (relative exps)
        self.W = {}
        for (a, b), i in self.pv.items():
            j = vtop - (rho[0] * a + rho[1] * b)
            self.W.setdefault(j, {})[(a - top[0], b - top[1])] = gens[i]
        self.vtop = vtop
        self.vM = rho[0] * al + rho[1] * be
        self.G = {}           # alpha -> list of components (dict rel-exp -> poly)
        self.subs = {}        # name -> value (poly); applied lazily
        self.inv = {}

    def modinv(self, k):
        k %= self.p
        if k not in self.inv:
            self.inv[k] = pow(k, self.p - 2, self.p)
        return self.inv[k]

    def fr(self, q):
        q = Fr(q)
        return (q.numerator % self.p) * self.modinv(q.denominator) % self.p

    def keep(self, t, rel):
        """True if relative exponent rel of G^(t/r) can still feed a T
        coefficient of (1,1)-degree >= Dstar."""
        tt = t * self.al + rel[0] + t * self.be + rel[1]
        return tt >= self.Dstar

    def comp(self, t, L):
        """Component of (1+W)^(t/r) of rho-deficiency L (dict rel-exp->poly)."""
        lst = self.G.setdefault(t, [{(0, 0): self.one}])
        alpha = Fr(t, self.r)
        while len(lst) <= L:
            k = len(lst)
            acc = {}
            for j in range(1, k + 1):
                Wj = self.W.get(j)
                if not Wj or not lst[k - j]:
                    continue
                coef = alpha * j - (k - j)
                if coef == 0:
                    continue
                cf = self.fr(coef)
                for e, w in Wj.items():
                    for f, g in lst[k - j].items():
                        rel = (e[0] + f[0], e[1] + f[1])
                        if not self.keep(t, rel):
                            continue
                        term = w * g * cf
                        if rel in acc:
                            acc[rel] = acc[rel] + term
                        else:
                            acc[rel] = term
            ik = self.modinv(k)
            new = {}
            for e, v in acc.items():
                v = self.apply_subs(v * ik)
                if not v.is_zero():
                    new[e] = v
            lst.append(new)
        return lst[L]

    def apply_subs(self, v):
        if not self.subs or v.is_zero():
            return v
        degs = v.degrees()
        used = [self.names[i] for i, dg in enumerate(degs)
                if dg > 0 and self.names[i] in self.subs]
        if not used:
            return v
        if all(self.subs[n].is_constant() for n in used):
            d = {n: (0 if self.subs[n].is_zero()
                     else int(self.subs[n].leading_coefficient())) for n in used}
            return v.subs(d)
        return v.compose(*[self.subs.get(n, g) for n, g in zip(self.names, self.gens)])

    def T_layer(self, L):
        """Dict absolute exponent -> coefficient poly of T at rho-deficiency L
        below rho(M^s)."""
        out = {}
        for t in self.tset:
            if t == self.s:
                c = self.one
            elif t in self.cv:
                c = self.gens[self.cv[t]]
            else:
                continue
            Lt = L - (self.s - t) * self.vM
            if Lt < 0:
                continue
            for rel, v in self.comp(t, Lt).items():
                e = (t * self.al + rel[0], t * self.be + rel[1])
                term = c * v
                out[e] = out[e] + term if e in out else term
        return {e: self.apply_subs(v) for e, v in out.items()}

    def constraints(self, L):
        """(eqs, jcoef): eqs = list of polys that must vanish at layer L;
        jcoef = J coefficient if its monomial lies in this layer."""
        eqs, jc = [], None
        jm = (1 - self.r * self.al, 1 - self.r * self.be)
        for e, v in self.T_layer(L).items():
            if e == jm:
                jc = v * self.fr(-self.r * (self.al - self.be))
                continue
            if min(e) < 0 and e[0] + e[1] > self.Dstar and not v.is_zero():
                eqs.append(v)
        return eqs, jc

    def set_zero(self, names):
        for n in names:
            self.subs[n] = self.ctx.from_dict({})
        self.refresh()

    def set_subs(self, d):
        self.subs.update(d)
        self.refresh()

    def refresh(self):
        for t, lst in self.G.items():
            for k in range(1, len(lst)):
                new = {}
                for e, v in lst[k].items():
                    v = self.apply_subs(v)
                    if not v.is_zero():
                        new[e] = v
                lst[k] = new
        for j in list(self.W):
            new = {}
            for e, v in self.W[j].items():
                v = self.apply_subs(v)
                if not v.is_zero():
                    new[e] = v
            self.W[j] = new

    def jlayer(self):
        jm = (1 - self.r * self.al, 1 - self.r * self.be)
        return self.rho[0] * (self.s * self.al - jm[0]) + \
            self.rho[1] * (self.s * self.be - jm[1])

    def last_layer(self):
        """Largest rho-deficiency of a T monomial with (1,1)-degree >= Dstar
        (T exponents lie in the box e1<=s al, e2<=s be, e1+e2>=Dstar)."""
        w1, w2 = self.rho
        sa, sb, D = self.s * self.al, self.s * self.be, self.Dstar
        best = None
        for e1 in range(D - sb, sa + 1):
            for e2 in (max(D - e1, D - sa), sb):
                v = w1 * e1 + w2 * e2
                best = v if best is None or v < best else best
        return w1 * sa + w2 * sb - best

#!/usr/bin/env python3
"""Chart-level blow-up engine for joint resolutions of a polynomial pair
(P,Q) at infinity.  Start: P^2 with the line at infinity L (or P^1 x P^1 with
its three boundary lines for the localized control).  Repeatedly blow up the
indeterminacy points of phi = P and psi = Q on the boundary until both are
morphisms.  Every chart is an affine plane A^2_(u,v) with explicit rational
expressions x(u,v), y(u,v) and their inverses u(x,y), v(x,y); points are
identified across charts through the transition maps.  Boundary components
are tracked with their equations in every chart, self-intersections and
adjacency combinatorially (SNC is preserved by blowing up boundary points).
Author: Fable/Claude worker CI-04b, 21 Sep 2026.  Evidence only.
"""
import sympy as sp

X, Y = sp.symbols('x y')


class Chart:
    def __init__(self, name, u, v, xe, ye, ux, vx):
        self.name, self.u, self.v = name, u, v
        self.x, self.y = sp.cancel(xe), sp.cancel(ye)      # x,y in terms of u,v
        self.ux, self.vx = sp.cancel(ux), sp.cancel(vx)    # u,v in terms of x,y
        self.comps = {}          # comp name -> polynomial equation in u,v
        self.removed = []        # points (u0,v0) blown up (no longer on surface)
        self.jac = None

    def jacobian(self):
        if self.jac is None:
            self.jac = sp.cancel(sp.diff(self.x, self.u) * sp.diff(self.y, self.v)
                                 - sp.diff(self.x, self.v) * sp.diff(self.y, self.u))
        return self.jac

    def transition_to(self, other):
        """(u',v') of `other` as rational functions of (u,v) of self."""
        sub = {X: self.x, Y: self.y}
        return (sp.cancel(other.ux.subs(sub)), sp.cancel(other.vx.subs(sub)))

    def same_point(self, p, other, q):
        """Is the point p of self the point q of other?"""
        tu, tv = self.transition_to(other)
        sub = {self.u: p[0], self.v: p[1]}
        for t in (tu, tv):
            num, den = sp.fraction(t)
            if den.subs(sub) == 0:
                return False
        return (sp.simplify(tu.subs(sub) - q[0]) == 0
                and sp.simplify(tv.subs(sub) - q[1]) == 0)


class Surface:
    def __init__(self):
        self.charts = []
        self.selfint = {}
        self.nbrs = {}
        self.ncount = 0

    # ---- constructors -------------------------------------------------
    @staticmethod
    def P2():
        S = Surface()
        z, u = sp.symbols('z u')
        c0 = Chart('c0', X, Y, X, Y, X, Y)                       # affine plane
        c1 = Chart('c1', z, u, 1 / z, u / z, 1 / X, Y / X)         # x=1/z, y=u/z
        c2 = Chart('c2', z, u, u / z, 1 / z, 1 / Y, X / Y)         # x=u/z, y=1/z
        c1.comps['L'] = z
        c2.comps['L'] = z
        S.charts = [c0, c1, c2]
        S.selfint['L'] = 1
        S.nbrs['L'] = set()
        return S

    @staticmethod
    def P1xP1_Gm():
        """P^1 x P^1 containing G_m x A^1 = {x != 0, oo; y != oo}; boundary
        X0 = {x=0}, Xinf = {x=oo}, Yinf = {y=oo} (a chain X0 - Yinf - Xinf)."""
        S = Surface()
        s, t = sp.symbols('s t')
        c00 = Chart('c00', X, Y, X, Y, X, Y)            # x,y finite
        c01 = Chart('c01', X, t, X, 1 / t, X, 1 / Y)    # y = 1/t
        c10 = Chart('c10', s, Y, 1 / s, Y, 1 / X, Y)    # x = 1/s
        c11 = Chart('c11', s, t, 1 / s, 1 / t, 1 / X, 1 / Y)
        c00.comps['X0'] = X
        c01.comps['X0'] = X
        c01.comps['Yinf'] = t
        c11.comps['Yinf'] = t
        c10.comps['Xinf'] = s
        c11.comps['Xinf'] = s
        S.charts = [c00, c01, c10, c11]
        S.selfint = {'X0': 0, 'Xinf': 0, 'Yinf': 0}
        S.nbrs = {'X0': {'Yinf'}, 'Xinf': {'Yinf'}, 'Yinf': {'X0', 'Xinf'}}
        return S

    # ---- blow-up -------------------------------------------------------
    def comps_through(self, chart, p):
        sub = {chart.u: p[0], chart.v: p[1]}
        return [c for c, g in chart.comps.items() if sp.simplify(g.subs(sub)) == 0]

    def blow_up(self, chart, p):
        u0, v0 = p
        self.ncount += 1
        E = 'E%d' % self.ncount
        through = self.comps_through(chart, p)
        assert through, 'blow-up point must lie on the boundary'
        u1, v1 = sp.symbols('u%d v%d' % (self.ncount, self.ncount))
        u2, v2 = sp.symbols('s%d t%d' % (self.ncount, self.ncount))
        # chart A: u = u0 + u1, v = v0 + u1 v1 ; E = {u1 = 0}
        subA = {chart.u: u0 + u1, chart.v: v0 + u1 * v1}
        cA = Chart(chart.name + 'a', u1, v1, chart.x.subs(subA), chart.y.subs(subA),
                   chart.ux - u0, sp.cancel((chart.vx - v0) / (chart.ux - u0)))
        # chart B: u = u0 + u2 v2, v = v0 + v2 ; E = {v2 = 0}
        subB = {chart.u: u0 + u2 * v2, chart.v: v0 + v2}
        cB = Chart(chart.name + 'b', u2, v2, chart.x.subs(subB), chart.y.subs(subB),
                   sp.cancel((chart.ux - u0) / (chart.vx - v0)), chart.vx - v0)
        for c, g in chart.comps.items():
            for cc, sub, exc in ((cA, subA, u1), (cB, subB, v2)):
                h = sp.expand(g.subs(sub))
                while h != 0 and sp.rem(sp.Poly(h, exc), sp.Poly(exc, exc)).is_zero:
                    h = sp.expand(sp.quo(sp.Poly(h, exc), sp.Poly(exc, exc)).as_expr())
                h = sp.factor(h)
                if not h.is_number:
                    cc.comps[c] = h
        cA.comps[E] = u1
        cB.comps[E] = v2
        # removed points in other charts (the point p no longer exists)
        for other in self.charts:
            if other is chart:
                continue
            tu, tv = chart.transition_to(other)
            sub = {chart.u: u0, chart.v: v0}
            ok = all(sp.fraction(t)[1].subs(sub) != 0 for t in (tu, tv))
            if ok:
                other.removed.append((sp.nsimplify(tu.subs(sub)), sp.nsimplify(tv.subs(sub))))
        self.charts = [c for c in self.charts if c is not chart] + [cA, cB]
        # combinatorics
        self.selfint[E] = -1
        self.nbrs[E] = set(through)
        for c in through:
            self.selfint[c] -= 1
            self.nbrs[c].add(E)
        if len(through) == 2:
            a, b = through
            self.nbrs[a].discard(b)
            self.nbrs[b].discard(a)
        return E

    # ---- indeterminacy --------------------------------------------------
    def base_points(self, chart, f):
        """rational points of the boundary in `chart` where f = N/D has N = D = 0."""
        g = sp.cancel(f.subs({X: chart.x, Y: chart.y}))
        N, D = sp.fraction(g)
        if sp.Poly(D, chart.u, chart.v).total_degree() == 0:
            return []
        pts = []
        for c, geq in chart.comps.items():
            sols = sp.solve([sp.expand(N), sp.expand(D), geq], [chart.u, chart.v], dict=True)
            for s in sols:
                if set(s) != {chart.u, chart.v}:
                    continue
                p = (s[chart.u], s[chart.v])
                if not (p[0].is_rational and p[1].is_rational):
                    raise ValueError('irrational base point %s in %s' % (p, chart.name))
                if p in chart.removed or p in pts:
                    continue
                pts.append(p)
        return pts

    def resolve(self, P, Q, max_steps=60, log=print):
        step = 0
        while True:
            found = None
            for chart in self.charts:
                for f in (P, Q):
                    pts = self.base_points(chart, f)
                    if pts:
                        found = (chart, pts[0])
                        break
                if found:
                    break
            if not found:
                return step
            chart, p = found
            E = self.blow_up(chart, p)
            step += 1
            log('  step %d: blow up %s at %s on %s -> %s' %
                (step, chart.name, p, sorted(self.nbrs[E]), E))
            if step >= max_steps:
                raise RuntimeError('too many blow-ups')

    # ---- valuations along components ------------------------------------
    def axis_chart(self, comp):
        """a chart where comp is {u = a} or {v = b}; returns (chart, var, value, other)."""
        for ch in self.charts:
            g = ch.comps.get(comp)
            if g is None:
                continue
            for var, oth in ((ch.u, ch.v), (ch.v, ch.u)):
                pg = sp.Poly(g, var, oth)
                if pg.degree(var) == 1 and pg.degree(oth) == 0:
                    a = sp.solve(g, var)[0]
                    return ch, var, a, oth
        raise RuntimeError('no axis chart for ' + comp)

    @staticmethod
    def ord_and_restriction(f, var, a, oth):
        """order of f along {var = a} and the restriction (leading coefficient)."""
        t = sp.symbols('tt')
        g = sp.cancel(f.subs(var, a + t))
        N, D = sp.fraction(g)
        pn, pd = sp.Poly(sp.expand(N), t), sp.Poly(sp.expand(D), t)
        on, od = min(m[0] for m in pn.monoms()), min(m[0] for m in pd.monoms())
        lead = sp.cancel(pn.coeff_monomial(t ** on) / pd.coeff_monomial(t ** od))
        return on - od, sp.cancel(lead)

    def component_data(self, comp, P, Q):
        ch, var, a, oth = self.axis_chart(comp)
        sub = {X: ch.x, Y: ch.y}
        out = {'chart': ch.name}
        for key, f in (('P', P), ('Q', Q)):
            o, lead = self.ord_and_restriction(sp.cancel(f.subs(sub)), var, a, oth)
            out['ord' + key] = o
            if o < 0:
                out['deg' + key] = 0
                out['val' + key] = sp.oo
            elif o > 0:
                out['deg' + key] = 0
                out['val' + key] = 0
            else:
                N, D = sp.fraction(sp.cancel(lead))
                d = max(sp.Poly(N, oth).degree(), sp.Poly(D, oth).degree())
                out['deg' + key] = d
                out['val' + key] = lead if d == 0 else None
            # alpha/beta: order of f - (constant value) when f is a finite constant on E
            if o == 0 and d == 0:
                oo_, _ = self.ord_and_restriction(sp.cancel(f.subs(sub) - lead), var, a, oth)
                out['shift' + key] = oo_
            elif o == 0:
                out['shift' + key] = 0
            else:
                out['shift' + key] = o
        oj, _ = self.ord_and_restriction(ch.jacobian(), var, a, oth)
        out['lambda'] = oj + 1
        return out

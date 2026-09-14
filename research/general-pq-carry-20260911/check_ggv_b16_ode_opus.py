#!/usr/bin/env python3
"""Checker for ggv-b16-ode-opus-20260914.md (GGV arXiv:1310.8249 equation (3.8), B=16).

Independent oracle: every object is computed from GGV's printed definitions
(P,Q brackets, the four ODEs of Section 3, the definition A = y p1 - q1 p2 + 3q1^2/4),
never from the note's formulas. Predictions, stated before running:
  C1  (3.8) residual equals -(A*M - V) with M = 4yA'-6A+L, L = 3q1^2-3mu3 q1+2mu2 y,
      V = 3/8 q1^4 - 3/4 mu3 q1^3 + 3/2 mu2 y q1^2 - 3 mu1 y^2 q1 + 6 mu0 y^3.
  C2  The Section 3.1 pair has [P,Q] = x^4 y + 2x^3 + 2 (mu0 = 2, the paper prints 1)
      and then satisfies (3.8) exactly; the Section 3.5 pair is a clean control;
      the four ODEs reproduce (3.8) (fourth-ODE numerator times -y); polynomiality of
      q0', p0' gives A'(0)=mu2 and mu3 A''(0) = -6 mu1 (NOT the printed -6mu1-2mu3 q1''(0)).
  C3  On the branch q1(0)=mu3, q1'(0)=0, A(0)=-mu3^2/4: degree-0 eq factors as
      (3/8)(q0-mu3)^2(q0^2+mu3^2); degree 1 forces A'(0)=mu2; degree 2 forces
      mu3 A''(0)=-6mu1; degree 3 is the resonance 6 mu0 = 2 mu2 a2 (a3, q3 absent);
      the a_N coefficient at degree N is (N-3) mu3^2; mu3=mu2=0 forces mu0=0.
  C4  Top coefficient a = (3 +- 2 sqrt(3d))/(12-16d); alpha_k = 12(a-1/4)-4a(4d-k)
      vanishes for 1<=k<=2d, d<=12, only at (d,a,k) = (3,-1/4,6).
  C5  d=2 (both a): only the homogeneous solution. d=3, a=-1/4: exactly the GGV family
      (mu3 free, mu0=mu1=mu2=0, q2=0); d=3, a=1/12: only homogeneous.
  C6  d=4: only the homogeneous solution (both embeddings), with the corrected IC3.
      d=5: the cases q4=0 are all inconsistent; the case q4!=0 is NOT decided exactly
      here (a modular msolve probe is printed, it is not a proof).
Runs in well under 60 s. Prints PASS/FAIL per check; exit 0 iff all PASS.
Forbidden-tool note: no Groebner basis over Q is computed anywhere in this file;
the only Groebner computation is the labelled mod-p PROBE (msolve, < 40 s).
"""
import sys, time
import sympy as sp
from sympy import Rational as Qr, QQ
import sys, time
import sympy as sp
from sympy import Rational as Qr

y = sp.symbols('y')
mu0, mu1, mu2, mu3 = sp.symbols('mu0 mu1 mu2 mu3')

def setup(d, sign):
    """Return (a, field) for the top coefficient a of A: 6(a-1/4)^2 = 8d a^2."""
    s = sp.sqrt(3*d)
    a = (3 + sign*2*s)/(12 - 16*d)
    a = sp.nsimplify(sp.radsimp(a))
    assert sp.simplify(6*(a-Qr(1,4))**2 - 8*d*a**2) == 0
    return a

def star_coeffs(d, A_coeffs, q_coeffs, mus):
    """Coefficients of (*) := 6C^2 - 4yAA' + 3mu3 q1 A - 3/4 mu3 q1^3 - 2mu2 y A
    + 3/2 mu2 y q1^2 - 3 mu1 y^2 q1 + 6 mu0 y^3 as a dict degree -> expr."""
    m0, m1, m2, m3 = mus
    A = sum(A_coeffs[i]*y**i for i in range(2*d+1))
    q1 = sum(q_coeffs[i]*y**i for i in range(d+1))
    C = A - q1**2/4
    E = sp.expand(6*C**2 - 4*y*A*sp.diff(A, y) + 3*m3*q1*A - Qr(3,4)*m3*q1**3
                  - 2*m2*y*A + Qr(3,2)*m2*y*q1**2 - 3*m1*y**2*q1 + 6*m0*y**3)
    P = sp.Poly(E, y)
    return {k: P.coeff_monomial(y**k) for k in range(4*d+1)}

def topdown(d, sign, impose_q0_q1=True, verbose=True):
    """Solve the cascade from degree 4d downward. Free: q_0..q_{d-1}, mu3, mu2 (and
    mu1, mu0 until they are determined). Returns dict of determined unknowns and the
    list of leftover constraint polynomials (weights > 2d) plus initial conditions."""
    a = setup(d, sign)
    q = list(sp.symbols('q0:%d' % (d+1)))
    q[d] = sp.Integer(1)
    if impose_q0_q1:
        q[0] = mu3
        if d >= 2:
            q[1] = sp.Integer(0)
    acoef = list(sp.symbols('a0:%d' % (2*d+1)))
    acoef[2*d] = a
    coeffs = star_coeffs(d, acoef, q, (mu0, mu1, mu2, mu3))
    assert sp.simplify(coeffs[4*d]) == 0
    sol = {}
    constraints = []
    log = []
    for k in range(1, 4*d+1):
        N = 4*d - k
        e = sp.expand(coeffs[N].subs(sol))
        if e == 0:
            log.append((k, N, 'trivial'))
            continue
        new = None
        if k <= 2*d:
            new = acoef[2*d-k]
        # mu1 enters at weight 3d-2, mu0 at weight 4d-3 (if not yet fixed)
        cands = [v for v in [new, mu1, mu0] if v is not None and v in e.free_symbols and v not in sol]
        if not cands:
            constraints.append((k, N, sp.factor(e)))
            log.append((k, N, 'constraint'))
            continue
        v = cands[0]
        pe = sp.Poly(e, v)
        if pe.degree() != 1:
            constraints.append((k, N, sp.factor(e)))
            log.append((k, N, 'nonlinear in %s' % v))
            continue
        c1, c0 = pe.all_coeffs()
        c1 = sp.simplify(c1)
        if c1 == 0:
            constraints.append((k, N, sp.factor(e)))
            log.append((k, N, 'RESONANCE in %s' % v))
            continue
        if c1.free_symbols:
            # coefficient depends on free unknowns: record as a rational step
            sol[v] = sp.simplify(-c0/c1)
            log.append((k, N, 'solved %s (coeff %s)' % (v, sp.factor(c1))))
        else:
            sol[v] = sp.expand(sp.radsimp(-c0/c1))
            log.append((k, N, 'solved %s' % v))
    # initial conditions
    ic = []
    a0 = acoef[0].subs(sol) if acoef[0] in sol else acoef[0]
    a1 = acoef[1].subs(sol) if acoef[1] in sol else acoef[1]
    a2 = acoef[2].subs(sol) if acoef[2] in sol else acoef[2]
    ic.append(('IC1', sp.expand(a0 + mu3**2/4)))
    ic.append(('IC2', sp.expand(a1 - mu2)))
    m1 = mu1.subs(sol) if mu1 in sol else mu1
    ic.append(('IC3corr', sp.expand(mu3*a2 + 3*m1)))
    ic.append(('IC3printed', sp.expand(mu3*a2 + 3*m1 + 2*mu3*q[2] if d >= 2 else mu3*a2 + 3*m1)))
    if verbose:
        for L in log:
            print('  k=%2d deg=%2d %s' % L)
    return a, sol, constraints, ic, q, acoef



def reduced(d, sign):
    a, sol, cons, ic, q, acoef = topdown(d, sign, verbose=False)
    eqs = [e for (_, _, e) in cons] + [e for (_, e) in ic[:3]]
    eqs = [sp.expand(sp.numer(sp.together(e))) for e in eqs]
    eqs = [e for e in eqs if e != 0]
    # variables with weights
    wv = [(mu3, d), (mu2, 2*d-1)] + [(q[i], d-i) for i in range(2, d)]
    if acoef[0] in set().union(*[e.free_symbols for e in eqs]):
        wv.append((acoef[0], 2*d))
    wv = [(v, w) for (v, w) in wv if any(v in e.free_symbols for e in eqs)]
    return a, sol, eqs, wv, acoef

def elim(eqs, vars_, K, depth=0, log=None):
    """Return list of solution dicts of the polynomial system eqs in vars_ (exact),
    by linear substitution and pairwise resultants; every returned solution is verified."""
    pref = '    '*depth
    eqs = [sp.expand(e) for e in eqs]
    eqs = [e for e in eqs if e != 0]
    if any(e.free_symbols.isdisjoint(vars_) for e in eqs):
        log.append(pref + 'inconsistent: nonzero constant equation')
        return []
    if not eqs:
        log.append(pref + 'no equations left: free %s' % vars_)
        return [dict()]  # positive-dimensional remainder (should not happen)
    # linear substitution with constant coefficient
    for e in eqs:
        for v in vars_:
            pe = sp.Poly(e, v)
            if pe.degree() == 1 and not pe.LC().free_symbols:
                val = sp.expand(-pe.all_coeffs()[1]/pe.LC())
                log.append(pref + 'linear: %s = %s' % (v, val if len(str(val)) < 80 else '(%d chars)' % len(str(val))))
                rest = [sp.expand(f.subs(v, val)) for f in eqs if f is not e]
                subs = elim(rest, [w for w in vars_ if w != v], K, depth, log)
                out = []
                for s in subs:
                    s2 = dict(s); s2[v] = sp.expand(val.subs(s))
                    out.append(s2)
                return out
    if len(vars_) == 1:
        v = vars_[0]
        g = sp.Poly(eqs[0], v, domain=K)
        for e in eqs[1:]:
            g = sp.gcd(g, sp.Poly(e, v, domain=K))
        log.append(pref + 'univariate gcd in %s: %s' % (v, sp.factor(g.as_expr(), extension=True) if g.degree() < 12 else 'degree %d' % g.degree()))
        if g.degree() == 0:
            return []
        out = []
        for r in sp.roots(g.as_expr(), v, multiple=False):
            out.append({v: r})
        if sum(sp.roots(g.as_expr(), v).values()) < g.degree():
            log.append(pref + 'WARNING: roots not all found explicitly; degree %d' % g.degree())
        return out
    # resultant elimination: pick variable of smallest max degree
    degs = {v: max(sp.Poly(e, v).degree() for e in eqs) for v in vars_}
    v = min(vars_, key=lambda w: degs[w])
    eqs_sorted = sorted(eqs, key=lambda e: (sp.Poly(e, v).degree(), len(str(e))))
    f0 = eqs_sorted[0]
    others = eqs_sorted[1:]
    res = []
    allv = [v] + [w for w in vars_ if w != v]
    P0 = sp.Poly(f0, *allv, domain=K)
    for f in others:
        Pf = sp.Poly(f, *allv, domain=K)
        r = P0.resultant(Pf)
        r = sp.expand(r.as_expr())
        if r != 0:
            res.append(r)
        if len(res) >= 3:
            break
    if not res:
        log.append(pref + 'all resultants vanish: common factor, giving up')
        return [dict(UNRESOLVED=True)]
    log.append(pref + 'resultants wrt %s: %d polys, degrees %s' % (v, len(res), [sp.Poly(r, *[w for w in vars_ if w != v]).total_degree() for r in res]))
    rest_vars = [w for w in vars_ if w != v]
    cands = elim(res, rest_vars, K, depth+1, log)
    out = []
    for c in cands:
        if 'UNRESOLVED' in c:
            out.append(c); continue
        # lift v
        uni = [sp.expand(e.subs(c)) for e in eqs]
        uni = [u for u in uni if u != 0]
        if any(u.free_symbols.isdisjoint({v}) for u in uni):
            continue
        sols_v = elim(uni, [v], K, depth+1, log)
        for sv in sols_v:
            s2 = dict(c); s2.update(sv); out.append(s2)
    return out

def solve_weighted(d, sign, log):
    a, sol, eqs, wv, acoef = reduced(d, sign)
    K = sp.QQ.algebraic_field(sp.sqrt(3*d)) if not sp.sqrt(3*d).is_Integer else sp.QQ
    wv_sorted = sorted(wv, key=lambda t: t[1])
    vars_ = [v for v, _ in wv_sorted]
    results = []
    for i, (v, w) in enumerate(wv_sorted):
        zero = {u: 0 for u, _ in wv_sorted[:i]}
        case = dict(zero); case[v] = 1
        log.append('CASE %s: %s = 1, %s = 0' % (chr(65+i), v, list(zero.keys())))
        e2 = [sp.expand(e.subs(case)) for e in eqs]
        rem = vars_[i+1:]
        sols = elim(e2, rem, K, 1, log)
        for s in sols:
            full = dict(case); full.update(s)
            results.append(full)
            m0 = sp.simplify(sol[mu0].subs(full)) if mu0 in sol else None
            log.append('   SOLUTION %s  mu0 = %s' % (full, m0))
    log.append('CASE zero: all free unknowns 0 (homogeneous solution A=a y^{2d}, q1=y^d, mu=0)')
    return results, a, sol



s = sp.Symbol('s')

class Ring:
    def __init__(self, d, gens):
        self.d = d; self.gens = [s] + list(gens)
        self.n3d = 3*d
    def P(self, e):
        return self.red(sp.Poly(e, *self.gens, domain=QQ))
    def red(self, P):
        # reduce powers of s
        terms = {}
        for mon, c in P.terms():
            e = mon[0]
            c2 = c * QQ.from_sympy(sp.Integer(self.n3d))**(e//2)
            m2 = (e % 2,) + tuple(mon[1:])
            terms[m2] = terms.get(m2, QQ(0)) + c2
        return sp.Poly.from_dict({m: c for m, c in terms.items() if c != 0}, *self.gens, domain=QQ) if terms else sp.Poly(0, *self.gens, domain=QQ)
    def inv_const(self, P):
        """inverse of a ground element alpha + beta s in Q(s)."""
        assert P.degree(s) <= 1 and all(m[1:] == (0,)*(len(self.gens)-1) for m, _ in P.terms()), P
        al = QQ.from_sympy(P.coeff_monomial(1)); be = QQ.from_sympy(P.coeff_monomial(s))
        nrm = al**2 - QQ.from_sympy(sp.Integer(self.n3d))*be**2
        assert nrm != 0
        return self.P((al - be*s)/nrm)
    def is_nonzero_const(self, P):
        if P.is_zero: return False
        if any(m[1:] != (0,)*(len(self.gens)-1) for m, _ in P.terms()): return False
        al = QQ.from_sympy(P.coeff_monomial(1)); be = QQ.from_sympy(P.coeff_monomial(s))
        return al**2 - QQ.from_sympy(sp.Integer(self.n3d))*be**2 != 0   # nonzero at both embeddings

def cascade_qs(d):
    qs = list(sp.symbols('q2:%d' % d)) if d > 2 else []
    R = Ring(d, [mu3, mu2, mu1, mu0] + qs)
    P = R.P
    a = P((3 + 2*s)/(12 - 16*d))
    assert (R.red(6*(a - P(Qr(1,4)))**2 - 8*d*a*a)).is_zero
    q = [P(0)]*(d+1); q[0] = P(mu3); q[d] = P(1)
    for i in range(2, d): q[i] = P(qs[i-2])
    A = [None]*(2*d+1); A[2*d] = a
    def conv(X, Y, N):
        tot = P(0)
        for i in range(N+1):
            j = N-i
            if i < len(X) and j < len(Y) and X[i] is not None and Y[j] is not None:
                tot = tot + X[i]*Y[j]
        return R.red(tot)
    q2c = [conv(q, q, N) for N in range(2*d+1)]
    q3c = [conv(q2c, q, N) for N in range(3*d+1)]
    Pmu3, Pmu2, Pmu1, Pmu0 = P(mu3), P(mu2), P(mu1), P(mu0)
    def coeff_N(N, Aloc):
        Az = [x if x is not None else P(0) for x in Aloc]
        C = [Az[i] - q2c[i]*Qr(1,4) for i in range(2*d+1)]
        e = conv(C, C, N)*6 - conv(Az, Az, N)*(2*N) + conv(q, Az, N)*Pmu3*3 \
            - (q3c[N] if N <= 3*d else P(0))*Pmu3*Qr(3,4)
        if 1 <= N <= 2*d+1:
            e = e - Az[N-1]*Pmu2*2 + q2c[N-1]*Pmu2*Qr(3,2)
        if 2 <= N <= d+2:
            e = e - q[N-2]*Pmu1*3
        if N == 3:
            e = e + Pmu0*6
        return R.red(e)
    assert coeff_N(4*d, A).is_zero
    fixed = {}; cons = []; log = []
    alphas = {}
    for k in range(1, 4*d+1):
        N = 4*d-k
        e = coeff_N(N, A)
        if fixed: e = P(e.as_expr().subs(fixed))
        if k <= 2*d:
            alpha = R.red(12*(a - P(Qr(1,4))) - 4*a*(4*d-k))
            Atest = list(A); Atest[2*d-k] = P(1)
            e1 = coeff_N(N, Atest)
            if fixed: e1 = P(e1.as_expr().subs(fixed))
            lin = R.red(e1 - e)
            assert (lin - alpha).is_zero, (k, lin, alpha)
            alphas[k] = alpha
            if not R.is_nonzero_const(alpha):
                raise RuntimeError('resonance at k=%d (d=%d): alpha=%s' % (k, d, alpha.as_expr()))
            A[2*d-k] = R.red(-e*R.inv_const(alpha)); log.append((k, N, 'a_%d' % (2*d-k))); continue
        ex = e.as_expr()
        done = False
        for v, name in [(mu1, 'mu1'), (mu0, 'mu0')]:
            if v in ex.free_symbols and v not in fixed:
                pv = sp.Poly(ex, v); cs = pv.all_coeffs()
                assert len(cs) == 2 and cs[0].free_symbols <= {s}, (k, cs[0])
                c0 = P(cs[0]); fixed[v] = R.red(-P(cs[1])*R.inv_const(c0)).as_expr()
                log.append((k, N, '%s linear, coeff %s' % (name, cs[0]))); done = True; break
        if done: continue
        cons.append((k, N, e)); log.append((k, N, 'constraint'))
    Aex = [x.as_expr().subs(fixed) for x in A]
    ics = [('IC1 A(0)=-mu3^2/4', P(Aex[0] + mu3**2/4)), ('IC2 A\'(0)=mu2', P(Aex[1] - mu2)),
           ('IC3 mu3 A\'\'(0)=-6 mu1', P(mu3*Aex[2] + 3*fixed[mu1]))]
    return dict(R=R, a=a, A=Aex, q=[x.as_expr() for x in q], mu1=fixed[mu1], mu0=fixed[mu0],
                cons=cons, ics=ics, unknowns=[mu3, mu2] + qs, log=log, alphas=alphas)

def elim_qs(R, eqs, vars_, depth, log):
    pref = '    '*depth
    eqs = [R.red(e) for e in eqs]; eqs = [e for e in eqs if not e.is_zero]
    for e in eqs:
        if all(m[1:] == (0,)*(len(R.gens)-1) for m, _ in e.terms()):
            if R.is_nonzero_const(e):
                log.append(pref + 'inconsistent: nonzero constant %s' % e.as_expr()); return []
            log.append(pref + 'constant vanishing at one embedding: %s' % e.as_expr()); return [dict(UNRESOLVED=e.as_expr())]
    if not eqs:
        log.append(pref + 'no equations left, free: %s' % vars_); return [dict(FREE=tuple(vars_))]
    for e in eqs:
        for v in vars_:
            dv = e.degree(v)
            if dv == 1:
                lc = R.red(sp.Poly(e.as_expr().coeff(v, 1), *R.gens, domain=QQ))
                if R.is_nonzero_const(lc):
                    c0 = R.red(sp.Poly(e.as_expr().coeff(v, 0), *R.gens, domain=QQ))
                    val = R.red(-c0*R.inv_const(lc))
                    log.append(pref + 'linear: %s = %s' % (v, val.as_expr() if len(str(val.as_expr())) < 70 else '(%d terms)' % len(val.terms())))
                    rest = [R.P(f.as_expr().subs(v, val.as_expr())) for f in eqs if f is not e]
                    subs = elim_qs(R, rest, [w for w in vars_ if w != v], depth, log)
                    out = []
                    for so in subs:
                        so2 = dict(so)
                        if not ('UNRESOLVED' in so or 'FREE' in so):
                            so2[v] = sp.expand(val.as_expr().subs(so))
                        out.append(so2)
                    return out
    if len(vars_) == 1:
        v = vars_[0]
        # gcd over Q(s): use resultant-free approach: gcd of univariate polys over QQ<s>
        K = QQ.algebraic_field(sp.sqrt(R.n3d))
        polys = [sp.Poly(e.as_expr().subs(s, sp.sqrt(R.n3d)), v, domain=K) for e in eqs]
        g = polys[0]
        for p_ in polys[1:]: g = sp.gcd(g, p_)
        log.append(pref + 'univariate in %s: gcd degree %d%s' % (v, g.degree(), '' if g.degree() else ' -> no common root (at s=+sqrt)'))
        # also at the conjugate embedding
        polys2 = [sp.Poly(e.as_expr().subs(s, -sp.sqrt(R.n3d)), v, domain=K) for e in eqs]
        g2 = polys2[0]
        for p_ in polys2[1:]: g2 = sp.gcd(g2, p_)
        log.append(pref + 'univariate in %s (conjugate embedding): gcd degree %d' % (v, g2.degree()))
        out = []
        for gg, emb in [(g, 1), (g2, -1)]:
            if gg.degree() > 0:
                rts = sp.roots(gg.as_expr(), v)
                if sum(rts.values()) < gg.degree():
                    out.append(dict(UNRESOLVED='univariate degree %d in %s at embedding %+d' % (gg.degree(), v, emb)))
                for r in rts: out.append({v: r, 'embedding': emb})
        return out
    degs = {v: max(e.degree(v) for e in eqs) for v in vars_}
    v = min(vars_, key=lambda w: (degs[w], str(w)))
    eqs_sorted = sorted(eqs, key=lambda e: (e.degree(v), len(e.terms())))
    f0 = eqs_sorted[0]
    gens2 = [v] + [g for g in R.gens if g != v]
    F0 = sp.Poly(f0.as_expr(), *gens2, domain=QQ)
    res = []
    for f in eqs_sorted[1:]:
        Ff = sp.Poly(f.as_expr(), *gens2, domain=QQ)
        # leading coefficients in v must stay nonzero after s-reduction (they are reduced already)
        r = R.P(F0.resultant(Ff).as_expr())
        if not r.is_zero: res.append(r)
        if len(res) >= 2: break
    if not res:
        log.append(pref + 'all resultants vanish'); return [dict(UNRESOLVED='resultants vanish')]
    log.append(pref + 'resultants wrt %s: degrees %s' % (v, [max(r.degree(w) for w in vars_ if w != v) for r in res]))
    cands = elim_qs(R, res, [w for w in vars_ if w != v], depth+1, log)
    out = []
    for c in cands:
        if 'UNRESOLVED' in c or 'FREE' in c: out.append(c); continue
        emb = c.get('embedding', 1)
        sub = {k_: v_ for k_, v_ in c.items() if k_ != 'embedding'}
        uni = [sp.expand(e.as_expr().subs(s, emb*sp.sqrt(R.n3d)).subs(sub)) for e in eqs]
        uni = [u for u in uni if u != 0]
        if any(v not in u.free_symbols for u in uni): continue
        K = QQ.algebraic_field(sp.sqrt(R.n3d))
        g = sp.Poly(uni[0], v, extension=True)
        for u in uni[1:]: g = sp.gcd(g, sp.Poly(u, v, extension=True))
        if g.degree() == 0: continue
        for r in sp.roots(g.as_expr(), v):
            c2 = dict(c); c2[v] = r; out.append(c2)
    return out

def decide_qs(d, log):
    t0 = time.time()
    C = cascade_qs(d); R = C['R']
    log.append('cascade d=%d: %.1fs; constraints at weights %s' % (d, time.time()-t0, [k for k, _, _ in C['cons']]))
    eqs = [e for _, _, e in C['cons']] + [e for _, e in C['ics']]
    wv = sorted([(mu3, d), (mu2, 2*d-1)] + [(sp.Symbol('q%d' % i), d-i) for i in range(2, d)], key=lambda t: (t[1], str(t[0])))
    vars_ = [v for v, _ in wv]
    sols = []
    for i, (v, w) in enumerate(wv):
        case = {u: 0 for u, _ in wv[:i]}; case[v] = 1
        log.append('CASE %s: %s=1 (weight %d), %s=0' % (chr(65+i), v, w, [str(u) for u in case if u != v]))
        e2 = [R.P(e.as_expr().subs(case)) for e in eqs]
        for so in elim_qs(R, e2, vars_[i+1:], 1, log):
            full = dict(case); full.update(so); sols.append(full)
            log.append('   -> %s' % full)
    log.append('CASE zero: all unknowns 0: homogeneous solution, mu = 0')
    log.append('total %.1fs' % (time.time()-t0))
    return C, sols


# ----------------------------------------------------------------------------
# Main: predictions (stated in the header) and PASS/FAIL per check.
# ----------------------------------------------------------------------------
import os, subprocess, tempfile
RESULTS = []
def report(name, ok, detail=''):
    RESULTS.append((name, ok)); print('[%s] %s %s' % ('PASS' if ok else 'FAIL', name, detail))

T0 = time.time()
x = sp.Symbol('x'); y = sp.Symbol('y')

# --- C1: (3.8) transcription, (*) form, factorised form A*M = V --------------
def res38(A, q1, m0, m1, m2, m3):
    B = m3*q1/4 - m2*y/6
    return sp.expand(6*(A - q1**2/4 + B)**2 - (4*y*A*sp.diff(A, y) + 6*B**2 - m2*y*q1**2 + 3*m1*y**2*q1 - 6*m0*y**3))
dA, dq = 6, 3
ac = sp.symbols('A0:%d' % (dA+1)); qc = sp.symbols('Q0:%d' % (dq+1))
Ag = sum(ac[i]*y**i for i in range(dA+1)); qg = sum(qc[i]*y**i for i in range(dq+1))
L = 3*qg**2 - 3*mu3*qg + 2*mu2*y
V = sp.Rational(3,8)*qg**4 - sp.Rational(3,4)*mu3*qg**3 + sp.Rational(3,2)*mu2*y*qg**2 - 3*mu1*y**2*qg + 6*mu0*y**3
M = 4*y*sp.diff(Ag, y) - 6*Ag + L
report('C1 (3.8) residual == -(A*M - V) identically, M = 4yA\'-6A+L', sp.expand(res38(Ag, qg, mu0, mu1, mu2, mu3) + Ag*M - V) == 0)

# --- C2: GGV's four ODEs => (3.8); the two printed examples -----------------
def bracket(P, Q): return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
P31 = x**3*y + 2*x**2*(y**3+1) + x*(y**5 + 2*y**2 + 2/y) + y**7/7 + y**4/2 + 1/y**2
Q31 = x**2*y + x*(y**3+2) + y**5/5 + y**2 + 2/y
J31 = bracket(P31, Q31)
report('C2a Section 3.1 pair has [P,Q] = x^4 y + 2x^3 + 2, i.e. mu0 = 2 (paper prints mu0 = 1)', J31 == sp.expand(x**4*y + 2*x**3 + 2), str(J31))
report('C2b Section 3.1 example satisfies (3.8) with mu0 = 2 (and fails it with mu0 = 1 by -6y^3)',
       res38(1 - y**3 - y**6/4, y**3 + 2, 2, 0, 0, 2) == 0 and res38(1 - y**3 - y**6/4, y**3 + 2, 1, 0, 0, 2) == -6*y**3)
t = sp.Symbol('t')
P35 = x**3*y + x**2*(2*y**3+t) + x*(y**5+t*y**2) + y**7/7 + t*y**4/4
Q35 = x**2*y + x*(y**3+t) + y**5/5 + t*y**2/2
report('C2c Section 3.5 pair: [P,Q] = x^4 y + t x^3 and (3.8) residual 0 (control)',
       sp.expand(bracket(P35, Q35) - x**4*y - t*x**3) == 0 and res38(-y**6/4 - t*y**3/2 - t**2/4, y**3 + t, 0, 0, 0, t) == 0)
# generic re-derivation from the four ODEs (GGV Section 3), F in yK[y] of degree 2, p1 of degree 7
fc = sp.symbols('f1:3'); F = fc[0]*y + fc[1]*y**2
q1g = mu3 + y**2*sp.diff(F, y); p2g = mu3 + y*F + sp.Rational(3,2)*y**2*sp.diff(F, y)
pc = sp.symbols('p0:8'); p1g = sum(pc[i]*y**i for i in range(8))
ode1 = sp.expand(3*y*sp.diff(q1g, y) - q1g + 2*p2g - 2*y*sp.diff(p2g, y) - mu3)
q0p = sp.cancel((mu2 - 2*p2g*sp.diff(q1g, y) + sp.diff(p2g, y)*q1g - p1g + 2*y*sp.diff(p1g, y))/(3*y))
p0p = sp.cancel((2*p2g*q0p + p1g*sp.diff(q1g, y) - sp.diff(p1g, y)*q1g - mu1)/(2*y))
ode4 = sp.together(p1g*q0p - p0p*q1g - mu0)
num4, den4 = sp.fraction(ode4)
Adef = sp.expand(y*p1g - q1g*p2g + sp.Rational(3,4)*q1g**2)
r38 = res38(Adef, q1g, mu0, mu1, mu2, mu3)
report('C2d first ODE solved by q1 = mu3 + y^2 F\', p2 = mu3 + yF + 3/2 y^2 F\'', ode1 == 0)
report('C2e fourth ODE numerator * (-y) == (3.8) residual with A = y p1 - q1 p2 + 3q1^2/4 (den = 6y^2)',
       sp.expand(r38 + y*sp.expand(num4)) == 0 and sp.expand(den4) == 6*y**2, 'den=%s' % den4)
# initial conditions from polynomiality of q0', p0'
nq, dq_ = sp.fraction(sp.together(q0p)); npq, dp_ = sp.fraction(sp.together(p0p))
condq = sp.expand(nq.subs(y, 0))
# p0' is examined after q0' is made polynomial (p1(0) = mu2)
npq, dp_ = sp.fraction(sp.together(sp.cancel(p0p.subs(pc[0], mu2)))); condp = sp.expand(npq.subs(y, 0))
A0, A1, A2 = [sp.expand(sp.diff(Adef, y, k).subs(y, 0)) for k in range(3)]
report('C2f q0\' polynomial <=> A\'(0) = mu2 (numerator at 0 is a nonzero multiple of A\'(0)-mu2)',
       sp.simplify(condq/(A1 - mu2)).is_number and sp.simplify(condq/(A1 - mu2)) != 0, 'ratio %s' % sp.simplify(condq/(A1-mu2)))
ratio_p = sp.simplify(condp/(mu3*A2 + 6*mu1).subs(pc[0], mu2))
report('C2g p0\' polynomial <=> mu3 A\'\'(0) = -6 mu1 (CORRECTED third condition; ratio constant)',
       ratio_p.is_number and ratio_p != 0, 'ratio %s; printed form adds -2 mu3 q1\'\'(0) = %s' % (ratio_p, sp.expand(-2*mu3*sp.diff(q1g, y, 2).subs(y, 0))))
report('C2h A(0) = -mu3^2/4 from the definition of A', sp.expand(A0 + mu3**2/4) == 0)

# --- C3: bottom structure: y^0..y^3 equations, residue identity ----------------
d0 = 4
ag = sp.symbols('a0:%d' % (2*d0+1)); qq = sp.symbols('q0:%d' % (d0+1))
Ab = sum(ag[i]*y**i for i in range(2*d0+1)); qb = sum(qq[i]*y**i for i in range(d0+1))
E = sp.Poly(res38(Ab, qb, mu0, mu1, mu2, mu3), y)
e0 = sp.factor(E.coeff_monomial(1).subs(ag[0], -mu3**2/4))
report('C3a degree-0 equation with A(0)=-mu3^2/4 factors as (3/8)(q0-mu3)^2(q0^2+mu3^2)',
       sp.expand(e0 - sp.Rational(3,8)*(qq[0]-mu3)**2*(qq[0]**2+mu3**2)) == 0, str(e0))
branch = {ag[0]: -mu3**2/4, qq[0]: mu3, qq[1]: 0}
e1 = sp.factor(E.coeff_monomial(y).subs(branch))
report('C3b degree-1 equation on the branch is -2 mu3^2 (a1 - mu2): forces A\'(0)=mu2 when mu3!=0', sp.expand(e1 + 2*mu3**2*(ag[1]-mu2)) == 0)
e2 = sp.factor(E.coeff_monomial(y**2).subs(branch).subs(ag[1], mu2))
report('C3c degree-2 equation on the branch is -mu3 (mu3 a2 + 3 mu1): forces mu3 A\'\'(0) = -6 mu1', sp.expand(e2 + mu3*(mu3*ag[2] + 3*mu1)) == 0, str(e2))
e3 = sp.expand(E.coeff_monomial(y**3).subs(branch).subs(ag[1], mu2))
report('C3d degree-3 equation on the branch is 6 mu0 - 2 mu2 a2 (a3, q3 drop out: resonance)', sp.expand(e3 - (6*mu0 - 2*mu2*ag[2])) == 0, str(e3))
for N in range(4, 2*d0+1):
    cN = sp.expand(sp.diff(E.coeff_monomial(y**N).subs(branch), ag[N]))
    report('C3e coefficient of a_%d in degree-%d equation is (N-3) mu3^2' % (N, N), sp.expand(cN - (N-3)*mu3**2) == 0)
# mu3 = mu2 = 0 => mu0 = 0
e3z = sp.expand(E.coeff_monomial(y**3).subs({ag[0]: 0, ag[1]: 0, qq[0]: 0, qq[1]: 0, mu3: 0, mu2: 0}))
report('C3f mu3 = mu2 = 0 (so a0=a1=q0=q1=0): degree-3 equation reads 6 mu0 = 0', e3z == 6*mu0)

# --- C4: top-degree equation, linear step coefficient, resonances ---------------
ok = True
for d in range(2, 13):
    for sign in (1, -1):
        sq = sp.sqrt(3*d); a = (3 + sign*2*sq)/(12 - 16*d)
        ok &= sp.simplify(6*(a - sp.Rational(1,4))**2 - 8*d*a**2) == 0
report('C4a a = (3 +- 2 sqrt(3d))/(12-16d) solves 6(a-1/4)^2 = 8d a^2, d=2..12', ok)
resonances = []
for d in range(2, 13):
    for sign in (1, -1):
        sq = sp.sqrt(3*d); a = (3 + sign*2*sq)/(12 - 16*d)
        for k in range(1, 2*d+1):
            if sp.simplify(12*(a - sp.Rational(1,4)) - 4*a*(4*d-k)) == 0:
                resonances.append((d, sign, k))
report('C4b resonances alpha_k = 12(a-1/4)-4a(4d-k) = 0 for 1<=k<=2d, d=2..12: exactly (d,sign,k)=(3,+,6)', resonances == [(3, 1, 6)], str(resonances))
# alpha_k verified inside the cascade code by direct coefficient extraction (assert), d=2..5.

# --- C5: exact decisions d = 2, 3 (cascade.py route, rational or sqrt(6)) -----
def run_wsolve(d, sign):
    log = []; results, a, sol = solve_weighted(d, sign, log); return results, sol, log
for d in (2, 3):
    for sign in (1, -1):
        results, sol, log = run_wsolve(d, sign)
        nontriv = [r for r in results if 'UNRESOLVED' not in r]
        m0s = [sp.simplify(sol[mu0].subs(r)) for r in nontriv]
        if d == 3 and sign == 1:
            exp_ok = len(nontriv) == 1 and nontriv[0].get(sp.Symbol('q2')) == 0 and nontriv[0].get(mu2) == 0 and all(m == 0 for m in m0s)
            report('C5 d=3, a=-1/4: exactly the GGV family (mu3 free, q2=mu2=mu1=mu0=0), no mu0!=0 solution', exp_ok, str(nontriv))
        else:
            report('C5 d=%d, sign %+d: only the homogeneous solution (all mu = 0)' % (d, sign), len(nontriv) == 0 and not any('UNRESOLVED' in r for r in results), str(results))

# --- C6: exact decisions d = 4 (all cases) and d = 5 (cases B..E) over Q(s) ----
log4 = []; C4, sols4 = decide_qs(4, log4)
report('C6a d=4 (both embeddings of sqrt(12)): no nontrivial solution; only the homogeneous one', len(sols4) == 0, '; '.join(L.strip() for L in log4 if 'inconsistent' in L or 'gcd' in L)[:400])
C5 = cascade_qs(5); R5 = C5['R']
eqs5 = [e for _, _, e in C5['cons']] + [e for _, e in C5['ics']]
wv5 = [(sp.Symbol('q4'), 1), (sp.Symbol('q3'), 2), (sp.Symbol('q2'), 3), (mu3, 5), (mu2, 9)]
log5 = []; bad = False
for i, (v, w) in enumerate(wv5):
    if i == 0: continue
    case = {u: 0 for u, _ in wv5[:i]}; case[v] = 1
    e2 = [R5.P(e.as_expr().subs(case)) for e in eqs5]
    so = elim_qs(R5, e2, [u for u, _ in wv5[i+1:]], 1, log5)
    if so: bad = True
report('C6b d=5 cases q4=0,q3=1 | q4=q3=0,q2=1 | q=0,mu3=1 | q=0,mu3=0,mu2=1: all inconsistent (both embeddings)', not bad)
# d=5 case A (q4 = 1): exact resultant chain not finished in budget; mod-p PROBE only (not a proof)
def msolve_probe(d, C, R, eqs, unk, qlow, prime=1073741827):
    fn = tempfile.NamedTemporaryFile('w', suffix='.ms', delete=False)
    varsA = [s] + [v for v in unk if v != qlow]
    fn.write(','.join(str(v) for v in varsA) + '\n%d\n' % prime)
    strs = []
    for p in eqs:
        e = sp.expand(p.as_expr().subs(qlow, 1))
        e = sp.expand(e*sp.ilcm(*[sp.fraction(c)[1] for c in sp.Poly(e, *varsA).coeffs()]))
        strs.append(str(e).replace('**', '^'))
    strs.append('s^2-%d' % (3*d)); fn.write(',\n'.join(strs) + '\n'); fn.close()
    try:
        subprocess.run(['msolve', '-f', fn.name, '-o', fn.name + '.out', '-g', '2', '-t', '4'], capture_output=True, text=True, timeout=40)
        out = open(fn.name + '.out').read()
        return 'basis [1]' if '[1]:' in out or out.strip().endswith('[1]') else 'basis not [1]: ' + out[-200:]
    except Exception as ex:
        return 'msolve unavailable or timeout: %s' % ex
if os.system('which msolve >/dev/null 2>&1') == 0:
    pr = msolve_probe(5, C5, R5, eqs5, C5['unknowns'], sp.Symbol('q4'))
    print('[PROBE] d=5 case A (q4=1) msolve mod 1073741827:', pr, '(a modular probe, not an emptiness proof)')
else:
    print('[PROBE] msolve not found; d=5 case A probe skipped')

print()
nfail = sum(1 for _, ok in RESULTS if not ok)
print('%d checks, %d FAIL, %.1fs' % (len(RESULTS), nfail, time.time()-T0))
sys.exit(1 if nfail else 0)

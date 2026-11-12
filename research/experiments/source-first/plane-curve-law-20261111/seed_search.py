"""Search weighted-homogeneous seeds h0 with a polynomial T, J(h0,T) = c*h0^j, c != 0.

Exact linear algebra over QQ.  For weights w(x)=p, w(y)=q and a weighted-homogeneous
h0 of weight dh, a weighted-homogeneous T of weight dT=(j-1)*dh+p+q gives J(h0,T)
of weight j*dh, so J(h0,T)=c*h0^j is a finite linear system in the coefficients of T and c.
A solution with c != 0 means: on every fibre h0=t (t != 0) the residue form
dx/h0_y equals dT/(c t^j), i.e. it is exact with a polynomial primitive.
"""
import itertools, sys
import sympy as sp

x, y = sp.symbols('x y')


def jac(f, g):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def solve_seed(h0, p, q, jmax=4):
    dh = sp.Poly(h0, x, y)
    terms = dh.terms()
    w = {p * a + q * b for (a, b), _ in terms}
    assert len(w) == 1, 'not weighted homogeneous'
    dh = w.pop()
    out = []
    for j in range(1, jmax + 1):
        dT = (j - 1) * dh + p + q
        mons = [(a, (dT - p * a) // q) for a in range(dT // p + 1) if (dT - p * a) % q == 0]
        if not mons:
            continue
        cs = sp.symbols('a0:%d' % len(mons))
        c = sp.Symbol('c')
        T = sum(ci * x ** a * y ** b for ci, (a, b) in zip(cs, mons))
        eq = sp.Poly(jac(h0, T) - c * sp.expand(h0 ** j), x, y).coeffs()
        sol = sp.linsolve(eq, list(cs) + [c])
        for s in sol:
            cval = s[-1]
            if cval != 0:
                # pick a particular solution with c=1 if c is free
                subs = {}
                free = set().union(*[sp.sympify(v).free_symbols for v in s])
                if c in free:
                    subs[c] = 1
                for f in free:
                    if f != c:
                        subs[f] = 0
                Ts = sp.expand(T.subs(dict(zip(list(cs) + [c], [sp.sympify(v).subs(subs) for v in s]))))
                cc = sp.sympify(cval).subs(subs)
                if cc != 0 and Ts != 0:
                    assert sp.expand(jac(h0, Ts) - cc * h0 ** j) == 0
                    out.append((j, cc, Ts))
    return out


if __name__ == '__main__':
    found = 0
    tested = 0
    seeds = []
    for (p, q) in [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (1, 3)]:
        for al in range(0, 4):
            for be in range(0, 3):
                for gammas in [(), (1,), (2,), (1, 1), (2, 1), (1, 2), (2, 2), (3,), (1, 1, 1)]:
                    if al == 0 and be == 0 and len(gammas) < 2:
                        continue
                    lams = [1, 2, 3][:len(gammas)]
                    h0 = x ** al * y ** be
                    for lam, g in zip(lams, gammas):
                        h0 *= (x ** q - lam * y ** p) ** g
                    h0 = sp.expand(h0)
                    if h0 == 0 or sp.Poly(h0, x, y).total_degree() > 12:
                        continue
                    tested += 1
                    res = solve_seed(h0, p, q, jmax=3)
                    tag = 'p=%d q=%d alpha=%d beta=%d gammas=%s' % (p, q, al, be, gammas)
                    if res:
                        found += 1
                        j, cc, Ts = res[0]
                        print('EXACT  ', tag, '| j=%d c=%s T=%s' % (j, cc, sp.factor(Ts)))
                    else:
                        print('none   ', tag)
    print('tested', tested, 'seeds with exact residue form (j<=3):', found)

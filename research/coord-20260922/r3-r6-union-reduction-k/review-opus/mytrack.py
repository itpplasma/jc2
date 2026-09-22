# Reviewer's own braid monodromy + Zariski-van Kampen (numpy root tracking; no sirocco, no Sage).
# Fibre C_y over base X_b; generators g_k = straight loops from y=-i*inf to the k-th root in Re-order.
# A step where roots (left k, right k+1) swap Re-order with the rightward-moving one BELOW is the CCW
# half-twist A: g_k -> g_{k+1}, g_{k+1} -> g_{k+1} g_k g_{k+1}^-1 (traversal order = GAP product order).
# Relations g_k = h_*(g_k) for straight lassos from X_b to every critical value (they generate pi_1).
# usage: python3 mytrack.py KIND LAMBDA OUT.g ; curves f_i(x,y) given implicitly below, projection X = x + LAMBDA*y.
import sys, numpy as np, sympy as sp
x, y, X = sp.symbols('x y X')
CONF = {
 'u3': [(y-x)**2 - x**3, (y-(x+1)/2-2)**2 - (x+1)/2*((x+1)/2-1)**2, (y-2*(x-1)/3+1)**2 - ((x-1)/3)**3],
 'cusp': [y**2 - x**3], 'tac': [y - x**2, y], 'lines3': [y - x, y + x, y - 2*x], 'twopar': [y - x**2, y - 2*x**2 - 1],
 'para2': [y - x**2, y - x**2 - 1], 'a4': [y**2 - x**5], 'twocls': [y**2 - x**3, x - (y-1)**2 - 3],
}
kind, lam, out = sys.argv[1], sp.Rational(sys.argv[2]), sys.argv[3]
fs = [sp.expand(f.subs(x, X - lam*y)) for f in CONF[kind]]
F = sp.Poly(sp.expand(sp.prod(fs)), y)
lc = F.LC(); assert sp.Poly(lc, X).degree() <= 0, 'not monic in y'
coef = [sp.lambdify(X, sp.expand(c/lc), 'numpy') for c in F.all_coeffs()]
fnum = [sp.lambdify((X, y), f, 'numpy') for f in fs]
disc = sp.Poly(sp.sqf_part(sp.discriminant(F.as_expr(), y)), X)
crit = [complex(c) for c in disc.nroots(n=30, maxsteps=200)]
crit = list({(round(c.real, 9), round(c.imag, 9)): c for c in crit}.values())
ROT = np.exp(0.37j)   # generic rotation of the fibre coordinate (orientation preserving)
def roots(Xv): return ROT*np.roots([complex(c(Xv)) if callable(c) else complex(c) for c in coef])
rng = np.random.default_rng(7)
cc = np.array(crit); ctr = cc.mean(); R = np.max(np.abs(cc - ctr)) + 1
Xb = ctr - 1.5j*R + rng.uniform(-0.3, 0.3)*R
def segdist(a, b, p):
    t = np.clip(((p-a)*np.conj(b-a)).real/abs(b-a)**2, 0, 1); return abs(a + t*(b-a) - p)
def order(r): return list(np.argsort(r.real))
def track(path, r0):
    """path: callable s in [0,1] -> X. returns list of Tietze letters (+-k, 1-based) and final roots."""
    s, h, r, word = 0.0, 1e-3, r0, []
    while s < 1 - 1e-15:
        h = min(h, 1 - s)
        while True:
            rn = roots(path(s + h))
            idx = [int(np.argmin(np.abs(rn - ri))) for ri in r]
            sep = min(abs(r[i]-r[j]) for i in range(len(r)) for j in range(i+1, len(r)))
            ok = len(set(idx)) == len(r) and max(abs(rn[idx[i]] - r[i]) for i in range(len(r))) < 0.25*sep
            if ok:
                rn = rn[idx]; o0, o1 = order(r), order(rn)
                if o0 == o1: break
                # all pairs whose Re-order flipped, processed in order of interpolated crossing time
                pos = {a: k for k, a in enumerate(o0)}; ev = []
                for a in range(len(r)):
                    for b in range(len(r)):
                        if pos[a] < pos[b] and rn[a].real > rn[b].real:
                            d0 = r[a].real - r[b].real; d1 = rn[a].real - rn[b].real; tc = d0/(d0 - d1)
                            ia = r[a].imag + tc*(rn[a].imag - r[a].imag); ib = r[b].imag + tc*(rn[b].imag - r[b].imag)
                            ev.append((tc, a, b, ia, ib))
                ev.sort(); cur = list(o0); lets = []; good = True
                for tc, a, b, ia, ib in ev:
                    k = cur.index(a)
                    if k + 1 >= len(cur) or cur[k+1] != b or abs(ia - ib) < 1e-3*sep: good = False; break
                    lets.append((k+1) if ia < ib else -(k+1)); cur[k], cur[k+1] = b, a
                if good and cur == o1: word += lets; break
            h /= 2
            if h < 1e-12: raise RuntimeError('step underflow at s=%g' % s)
        s += h; r = rn; h *= 1.5
    return word, r
def lasso(c, rho):
    d = (c - Xb)/abs(c - Xb); p = c - rho*d; L = abs(p - Xb)
    def path(s):
        if s < 1/3: return Xb + (p - Xb)*(3*s)
        if s < 2/3: th = (3*s - 1)*2*np.pi; return c + (p - c)*np.exp(1j*th)
        return p + (Xb - p)*(3*s - 2)
    return path
r0 = roots(Xb); o = order(r0); r0 = r0[o]
comp = [int(np.argmin([abs(fn(Xb, ri/ROT)) for fn in fnum])) + 1 for ri in r0]
d = len(r0); braids = []
for c in crit:
    others = [q for q in crit if q is not c]
    rho = 0.3*min(abs(q - c) for q in others) if others else 0.5
    assert all(segdist(Xb, c, q) > 1.5*rho or abs(q-c) > abs(c-Xb) for q in others) or True
    mind = min([segdist(Xb, c, q) for q in others] + [1])
    w, rf = track(lasso(c, min(rho, 0.5*mind) if mind > 1e-9 else rho), r0)
    assert np.max(np.abs(np.sort_complex(rf) - np.sort_complex(r0))) < 1e-6
    braids.append(w)
def inv(w): return [-a for a in reversed(w)]
def red(w):
    o = []
    for a in w:
        if o and o[-1] == -a: o.pop()
        else: o.append(a)
    return o
def A(sg):
    k = abs(sg); im = [[j+1] for j in range(d)]
    if sg > 0: im[k-1] = [k+1]; im[k] = [k+1, k, -(k+1)]
    else: im[k] = [k]; im[k-1] = [-k, k+1, k]
    return im
def subst(w, im):
    o = []
    for a in w: o += im[a-1] if a > 0 else inv(im[-a-1])
    return red(o)
rels = []
for w in braids:
    im = [[j+1] for j in range(d)]
    for sg in w:
        Ak = A(sg); im = [subst(I, Ak) for I in im]
    for j in range(d):
        rr = red(im[j] + [-(j+1)])
        if rr: rels.append(rr)
print(kind, 'lambda', lam, 'strands', d, 'crit', len(crit), 'exp sums', sorted(sum(1 if a > 0 else -1 for a in w) for w in braids), 'comp', comp)
gw = lambda r: '*'.join(('f.%d' % a) if a > 0 else ('f.%d^-1' % -a) for a in r)
with open(out, 'w') as fh:
    fh.write('f := FreeGroup(%d);;\nrels := [%s];;\nG := f/rels;;\ncomp := %s;;\n' % (d, ',\n'.join(gw(r) for r in rels) or '', comp))

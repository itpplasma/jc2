# Reviewer oracle 2: braid monodromy of the affine curves {y(y-x^2)=0} (tacnode) and {x(y^2-x^3)=0}
# (i=2 germ) over a TILTED projection u = x + a*y (author used the y- or x-coordinate loop).
# Both curves are quasi-homogeneous, so pi_1(C^2 \ curve) = local group. Star of straight lassos
# from a generic base point; strands tracked by nearest-neighbour continuation with step control.
import numpy as np, sys
def poly_y(f, u, a):          # coefficients (in y) of f(u - a*y, y), via sampling + fit (exact degree known)
    ys = np.exp(2j*np.pi*np.arange(9)/9)
    vals = [f(u - a*yy, yy) for yy in ys]
    c = np.fft.fft(vals)/9     # c[k] = coeff of y^k
    return c
def roots(f, u, a, n):
    c = poly_y(f, u, a)[:n+1]
    return np.roots(c[::-1])
def track(f, a, n, path):
    r = roots(f, path[0], a, n); out = [r]
    for u in path[1:]:
        new = roots(f, u, a, n); perm = []
        for z in r:
            k = int(np.argmin(abs(new - z)));
            perm.append(new[k])
        r = np.array(perm); out.append(r)
    return out
def word(frames):
    order = list(np.argsort([z.real for z in frames[0]])); w = []
    for fr in frames[1:]:
        ch = True
        while ch:
            ch = False
            for j in range(len(order)-1):
                p, q = fr[order[j]], fr[order[j+1]]
                if p.real > q.real:
                    w.append((j+1) if p.imag < q.imag else -(j+1)); order[j], order[j+1] = order[j+1], order[j]; ch = True
    return w
def lasso(u0, c, rad, N=4000):
    d = c - u0; e = d/abs(d); start = c - rad*e
    seg = [u0 + (start-u0)*s/N for s in range(N+1)]
    circ = [c - rad*e*np.exp(2j*np.pi*s/N) for s in range(N+1)]
    return seg + circ + seg[::-1]
def run(name, f, disc_roots, a, n, u0):
    cs = sorted(disc_roots, key=lambda c: np.angle(c - u0))
    dmin = min([abs(c1-c2) for i, c1 in enumerate(cs) for c2 in cs[i+1:]] + [1.0])
    words = []
    for c in cs:
        fr = track(f, a, n, lasso(u0, c, dmin/8))
        assert max(abs(fr[0] - fr[-1]).min() for _ in [0]) < 1e-6
        words.append(word(fr))
    print('# %s: %d critical values, exponent sums %s' % (name, len(cs), [sum(np.sign(w)) for w in words]))
    print('%s := %s;;' % (name, str(words)))
a = 0.37 + 0.11j; u0 = -2.3 - 1.7j
tac = lambda x, y: y*(y - x**2)
# discriminant roots in u of tac(u - a y, y) as poly in y (deg 3): compute numerically from sympy
import sympy as sp
U, Y = sp.symbols('U Y'); A = sp.nsimplify(0.37) + sp.I*sp.nsimplify(0.11)
def disc(expr, deg):
    P = sp.Poly(sp.expand(expr), Y); D = sp.Poly(sp.discriminant(P, Y), U).sqf_part()
    return [complex(r) for r in D.nroots(n=15, maxsteps=500)], P.degree()
dr, n = disc(Y*(Y - (U - A*Y)**2), 3); dr = list({(round(z.real, 9), round(z.imag, 9)): z for z in dr}.values())
run('tacw', tac, dr, a, n, u0)
cl = lambda x, y: x*(y**2 - x**3)
dr, n = disc((U - A*Y)*(Y**2 - (U - A*Y)**3), 4); dr = list({(round(z.real, 9), round(z.imag, 9)): z for z in dr}.values())
run('cuspw', cl, dr, a, n, u0)

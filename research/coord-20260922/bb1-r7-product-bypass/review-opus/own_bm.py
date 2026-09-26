# Reviewer's own braid monodromy (no sirocco): analytic strands y=+-x^(3/2) (f1) and
# y=(x-1)/3+2 +- (x-1)^(5/2) (f2), continued along star lassos from a generic base point;
# braid letters from real-part order swaps, sign from imaginary parts. Writes a GAP file.
import numpy as np, sys, cmath
R_x = np.roots  # unused placeholder
# critical x: 0, 1, and the 10 roots of Res_y(f1,f2) (computed here in numpy from exact coeffs file)
import os
MODE = os.environ.get('MODE', 'cusp')
coeffs = [1] if MODE == 'par' else [complex(eval(c)) for c in open({'cusp':'res_coeffs.txt','ell':'res_coeffs_ell.txt','ctl':'res_coeffs_ctl.txt'}[MODE]).read().split()]
crit = {'cusp':[0j, 1+0j], 'ell':[0j, 1j, -1j, 1+0j], 'ctl':[0j, -1+0j], 'par':[0j]+[complex(np.exp(1j*np.pi*(2*k+1)/3)) for k in range(3)]}[MODE] + list(np.roots(coeffs))
crit = np.array(crit)
import itertools
def ok(x0, rad):
    for k in range(len(crit)):
        ck = crit[k]; u = (ck-x0)/abs(ck-x0); p = ck - rad*u
        for j in range(len(crit)):
            if j == k: continue
            s = np.clip(((crit[j]-x0)*np.conj(p-x0)).real/abs(p-x0)**2, 0, 1)
            if abs(x0 + s*(p-x0) - crit[j]) <= 1.2*rad: return False
    return True
X0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
x0 = None
dmin = min(abs(a-b) for i,a in enumerate(crit) for b in crit[i+1:])
rad = dmin/8
for Rr in [4.0, 6.0, 9.0, 13.0]:
    for ang in np.linspace(0, 2*np.pi, 721)[:-1]:
        cand = 1.2 + Rr*cmath.exp(1j*(ang + X0))
        if ok(cand, rad): x0 = cand; break
    if x0 is not None: break
assert x0 is not None
print('base point', x0)
def strands_step(x, prev):
    s1 = cmath.sqrt(x**3 + x if MODE == 'ell' else x**3); s2 = cmath.sqrt({'ctl':(x+1)**5, 'par':x**3+1}.get(MODE, (x-1)**5)); c = {'ctl':-1+0*x, 'par':0*x}.get(MODE, (x-1)/3+2)
    if prev is None: a, b = s1, s2
    else:
        a = s1 if abs(s1-prev[0]) <= abs(-s1-prev[0]) else -s1
        b = s2 if abs(c+s2-prev[2]) <= abs(c-s2-prev[2]) else -s2
    return [a, -a, c+b, c-b]
def path_pts(k):
    ck = crit[k]; u = (ck-x0)/abs(ck-x0); p = ck - rad*u
    for j in range(len(crit)):
        if j == k: continue
        # distance of crit[j] to segment [x0,p]
        s = np.clip(((crit[j]-x0)*np.conj(p-x0)).real/abs(p-x0)**2, 0, 1)
        assert abs(x0 + s*(p-x0) - crit[j]) > 1.05*rad, ('segment too close', k, j)
    N = 20000
    seg = [x0 + (p-x0)*i/N for i in range(N+1)]
    th0 = cmath.phase(p-ck)
    circ = [ck + rad*cmath.exp(1j*(th0 + 2*np.pi*i/N)) for i in range(1, N+1)]
    return seg + circ + seg[::-1][1:]
def braid(pts):
    ys = None; word = []
    ys = strands_step(pts[0], None); start = list(ys)
    order = sorted(range(4), key=lambda i: ys[i].real)
    for xp in pts[1:]:
        ys = strands_step(xp, ys)
        # bubble to new order, recording adjacent swaps
        changed = True
        while changed:
            changed = False
            for i in range(3):
                a, b = order[i], order[i+1]
                if ys[a].real > ys[b].real:
                    sgn = 1 if ys[a].imag < ys[b].imag else -1
                    word.append(sgn*(i+1)); order[i], order[i+1] = b, a; changed = True
    assert max(abs(ys[i]-start[i]) for i in range(4)) > -1
    endset = sorted([complex(round(z.real,6), round(z.imag,6)) for z in ys], key=lambda z:(z.real,z.imag))
    return word, order
y0 = strands_step(x0, None)
order0 = sorted(range(4), key=lambda i: y0[i].real)
reals = sorted(z.real for z in y0); assert min(np.diff(reals)) > 1e-3
comp = [1 if order0[i] < 2 else 2 for i in range(4)]
words = []
for k in range(len(crit)):
    w, order = braid(path_pts(k))
    words.append(w)
print('ncrit', len(crit), 'rad %.3g' % rad, 'exp sums', sorted(sum(1 if a>0 else -1 for a in w) for w in words))
print('comp(position)', comp)
open('own_braids_%s.txt' % MODE,'w').write(repr(words)+'\n'+repr(comp)+'\n')

# Reviewer oracle: braid monodromy of Gamma_1 u Gamma_2 u Gamma_3 by explicit root tracking
# (strands y = f s + k +- sqrt(s)(b s + g), s = (x-e)/a), no sirocco, no implicit equation
# except numpy roots of exact sympy resultants for the mutual-crossing x-values.
# Usage: sage -python oracle_bm.py POS  -> writes oracle_<POS>.g (GAP, raw ZvK x_i = x_i^beta)
import sys, cmath, numpy as np, sympy as sp
POS = {
 'A': [(1,0,1,0,-1,0), (1,3,2,1,-2,1), (2,-1,1,-1,3,2)],
 'B': [(1,1,1,2,-3,1), (3,-2,1,0,2,-1), (1,2,-3,1,1,3)],
 'Ccusp': [(1,0,1,0,-1,0), (1,3,2,1,-2,1), (2,-1,1,-1,0,5)],
 'Dcusp': [(1,1,1,2,-3,1), (3,-2,1,0,2,-1), (1,2,-3,1,0,3)],
 'X1cusp': [(1,0,1,0,0,0), (1,3,2,1,-2,1), (2,-1,1,-1,3,2)],   # cusp on Gamma_1 instead
}
pos = sys.argv[1]; C = POS[pos]
X, Y = sp.symbols('X Y')
def fimp(a,e,b,f,g,k):
    s = (X - e) / sp.Integer(a)
    return sp.expand((Y - f*s - k)**2 - s*(b*s + g)**2)
fs = [fimp(*c) for c in C]
crit = []
for (a,e,b,f,g,k) in C:
    crit.append(complex(e))                      # vertical tangency (or cusp if g = 0)
    if g != 0: crit.append(complex(e - a*g/b))   # self-node
for i in range(3):
    for j in range(i+1, 3):
        r = sp.Poly(sp.resultant(fs[i], fs[j], Y), X)
        crit += [complex(z) for z in np.roots([complex(c) for c in r.all_coeffs()])]
crit = np.array(crit)
dmin = min(abs(crit[i]-crit[j]) for i in range(len(crit)) for j in range(i))
print('critical values', len(crit), 'min separation %.3g' % dmin)
def roots(x, prev_sq):
    out = []; sq = []
    for j, (a,e,b,f,g,k) in enumerate(C):
        s = (x - e) / a; r = cmath.sqrt(s)
        if prev_sq is not None and abs(r - prev_sq[j]) > abs(-r - prev_sq[j]): r = -r
        sq.append(r)
        out += [f*s + k + r*(b*s + g), f*s + k - r*(b*s + g)]
    return out, sq
def track(path, ys0, sq0):
    # path: list of complex x; returns braid word (list of +-(i+1)) and final (ys, sq)
    word = []; ys, sq = ys0, sq0
    order = sorted(range(6), key=lambda i: ys[i].real)
    xprev = path[0]
    pts = []
    for x in path[1:]:
        stack = [x]
        while stack:
            xt = stack[-1]
            ny, nsq = roots(xt, sq)
            step = max(abs(ny[i] - ys[i]) for i in range(6))
            gap = min(abs(ys[i] - ys[j]) for i in range(6) for j in range(i))
            if step > 0.1 * gap:
                stack.append((xprev + xt) / 2); continue
            stack.pop(); xprev = xt
            ys, sq = ny, nsq
            pts.append(ys)
            # bubble sort current order by real part, recording adjacent swaps
            changed = True
            while changed:
                changed = False
                for p in range(5):
                    u, v = order[p], order[p+1]
                    if ys[u].real > ys[v].real:
                        # u (left) moves right past v: sign from imaginary parts
                        sgn = 1 if ys[u].imag > ys[v].imag else -1
                        word.append(sgn * (p + 1)); order[p], order[p+1] = v, u; changed = True

    return word, (ys, sq), order
def seg(z0, z1, h):
    n = max(2, int(abs(z1 - z0) / h) + 1)
    return [z0 + (z1 - z0) * t / n for t in range(n + 1)]
x0 = complex(sys.argv[2]) if len(sys.argv) > 2 else complex(-7.3, -9.1)
ys0, sq0 = roots(x0, None)
order0 = sorted(range(6), key=lambda i: ys0[i].real)
comp_of_pos = [order0[p] // 2 + 1 for p in range(6)]
print('base', x0, 'components by position', comp_of_pos)
rad = 0.3 * dmin
braids = []
for ci in sorted(range(len(crit)), key=lambda i: cmath.phase(crit[i] - x0)):
    c = crit[ci]
    d = (c - x0) / abs(c - x0)
    for oi, o in enumerate(crit):   # the straight path must stay away from other critical values
        if oi == ci: continue
        tpar = ((o - x0) * d.conjugate()).real
        if 0 < tpar < abs(c - x0) and abs(((o - x0) * d.conjugate()).imag) < 0.02 * rad:
            raise RuntimeError('base point nearly collinear; choose another')
    h = max(rad / 4, 0.05)
    p1 = seg(x0, c - rad * d, h)
    th0 = cmath.phase(-d)
    circ = [c + rad * cmath.exp(1j * (th0 + 2 * cmath.pi * t / 200)) for t in range(201)]
    path = p1 + circ[1:] + p1[::-1][1:]
    w, (ys1, sq1), ordf = track(path, ys0, sq0)
    err = max(min(abs(ys1[i] - ys0[j]) for j in range(6)) for i in range(6)); assert err < 1e-6, ('loop did not close', c, err)
    braids.append(w)
print('exp sums', sorted(sum(1 if a > 0 else -1 for a in w) for w in braids))
with open('oracle_%s.g' % pos, 'w') as fh:
    fh.write('# reviewer oracle, raw ZvK relations x_i = x_i^beta (Artin right action)\n')
    fh.write('comp := %s;;\nbraids := %s;;\n' % (comp_of_pos, braids))

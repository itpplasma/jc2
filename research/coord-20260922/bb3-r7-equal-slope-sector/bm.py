# Braid monodromy of C u D_w, C=(t^2,t^3), D_w=(t^4+w1, k t^qd+t^ee+w2) (argv: k a out [ee [qd]]), over u = x + a*y (a=0: x-projection).
# Exact curve equations and discriminant (sympy), numerical strand tracking with adaptive steps.
# Output: GAP file with braid words and the strand labels (C or D) of the base fibre.
import sympy as sp, numpy as np, sys
k = sp.Rational(sys.argv[1]); a = sp.sympify(sys.argv[2]); out = sys.argv[3]; ee = int(sys.argv[4]) if len(sys.argv) > 4 else 1; qd = int(sys.argv[5]) if len(sys.argv) > 5 else 6
W1 = sp.Rational(2, 7) + 3*sp.I/11; W2 = -sp.Rational(5, 13) + sp.I/3
t, x, y, u = sp.symbols('t x y u')
FC = y**2 - x**3
FD = sp.resultant(t**4 + W1 - x, k*t**qd + t**ee + W2 - y, t)
def inu(F):
    return sp.Poly(sp.expand(F.subs(x, u - a*y)), y)
PC, PD = inu(FC), inu(FD)
PF = sp.Poly(sp.expand(PC.as_expr()*PD.as_expr()), y)
n, nC, nD = PF.degree(), PC.degree(), PD.degree()
assert PF.LC().free_symbols == set(), 'not monic up to constant: vertical asymptotes'
disc = sp.Poly(sp.discriminant(PF, y), u).sqf_part()
crit = [complex(r) for r in disc.nroots(n=30, maxsteps=2000)]
print('strands', n, '(C %d, D %d); critical values' % (nC, nD), len(crit))
cC = [sp.lambdify(u, c, 'numpy') for c in PC.all_coeffs()]
cD = [sp.lambdify(u, c, 'numpy') for c in PD.all_coeffs()]
def roots(uu):
    rc = np.roots([complex(f(uu)) for f in cC]); rd = np.roots([complex(f(uu)) for f in cD])
    return np.concatenate([rc, rd])
lab = ['C']*nC + ['D']*nD
def track(path, r0=None):
    r = roots(path[0]) if r0 is None else r0; frames = [r]; i = 0
    while i < len(path) - 1:
        p0, p1 = path[i], path[i+1]; sub = 1
        while True:
            ok = True; rr = r; fr = []
            for j in range(1, sub + 1):
                new = roots(p0 + (p1 - p0)*j/sub)
                d = abs(new[None, :] - rr[:, None]); idx = d.argmin(axis=1)
                sep = min(abs(new[m] - new[l]) for m in range(n) for l in range(m+1, n))
                if len(set(idx)) < n or d.min(axis=1).max() > sep/4: ok = False; break
                rr = new[idx]; fr.append(rr)
            if ok: break
            sub *= 2
            assert sub < 2**14, 'tracking failed'
        frames += fr; r = rr; i += 1
    return frames
def word(frames):
    order = list(np.argsort([z.real for z in frames[0]])); w = []
    for fr in frames[1:]:
        ch = True
        while ch:
            ch = False
            for j in range(n-1):
                p, q = fr[order[j]], fr[order[j+1]]
                if p.real > q.real:
                    w.append((j+1) if p.imag < q.imag else -(j+1)); order[j], order[j+1] = order[j+1], order[j]; ch = True
    return w, order
u0 = complex(-7.3, -5.9)
cs = sorted(crit, key=lambda c: np.angle(c - u0))
dmin = min(abs(c1 - c2) for i, c1 in enumerate(cs) for c2 in cs[i+1:])
words = []
for c in cs:
    d = c - u0; e = d/abs(d); rad = dmin/5; st = c - rad*e; N = 400
    path = [u0 + (st - u0)*j/N for j in range(N+1)] + [c - rad*e*np.exp(2j*np.pi*j/N) for j in range(1, N+1)]
    fr = track(path); back = track(path[::-1][N:], fr[-1])  # return along the segment, continuing the strands
    frames = fr + back[1:]
    assert abs(frames[-1][:, None] - frames[0][None, :]).min(axis=1).max() < 1e-6
    w, _ = word(frames); words.append(w)
base = roots(u0); order = list(np.argsort([z.real for z in base]))
labels = [lab[i] for i in order]
print('exponent sums', [int(sum(np.sign(w))) for w in words])
with open(out, 'w') as f:
    f.write('W := %s;;\nLAB := %s;;\nNSTR := %d;;\n' % (str(words), str(labels).replace("'", '"'), n))
print('labels (by real part at base):', labels)

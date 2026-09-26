"""H=3 all-singular R5(ii): arithmetic data from the reviewed all-H equations,
and exact checks of the trace-form claims.  Oracle A: exact Fraction arithmetic
of the formulas.  Oracle B (independent): integer Gram matrix built from the
linking description (lk of m_i with core K_j) and signature via sympy
eigenvalue signs / LDL, not via the closed formula."""
import itertools, math, sys
from fractions import Fraction as F
import sympy as sp

H = 3
def cases(Lmax):
    out = []
    for t in range(0, 3):
        for As in itertools.combinations_with_replacement(range(2, 8), t):
            if t == 2 and math.gcd(*As) != 1:
                continue
            D = math.prod(As) if As else 1
            nbig = 2 - t
            for a in itertools.product(range(1, 10), repeat=H):
                if sum(x > 1 for x in a) > nbig or list(a) != sorted(a):
                    continue
                if sum(x > 1 for x in a) == 2 or (t >= 1 and any(x > 1 for x in a)):
                    big = [x for x in a if x > 1] + list(As)
                    if len(big) == 2 and math.gcd(*big) != 1:
                        continue
                Pi = D * math.prod(a)
                Lq = Pi * (H - 2 + t - sum(F(1, x) for x in As) + sum(F(1, x) for x in a))
                if Lq.denominator != 1 or Lq > Lmax:
                    continue
                L = int(Lq)
                opts = []
                for ai in a:
                    oi = []
                    for gi in range(2, 40):
                        if (gi * L - 1) % ai or math.gcd(gi, ai) != 1:
                            continue
                        ei = (gi * L - 1) // ai
                        if 2 <= gi <= ei - 1:
                            oi.append((gi, ei))
                    opts.append(oi[:3])
                for combo in itertools.product(*opts):
                    g = tuple(c[0] for c in combo); e = tuple(c[1] for c in combo)
                    out.append((t, As, a, g, e, L, Pi))
    return out

def gram_B(a, g, Pi):
    # linking of attaching knot C_i (m_i pushed in P_i, winding g_i) with C_j:
    # m_i = beta_i/a_i + (g_i/a_i) h,  h = -Pi sum_j beta_j/a_j  (reviewed (1),(5)).
    b = sp.symbols('b0:%d' % H); hh = -Pi * sum(b[j] / a[j] for j in range(H))
    m = [sp.expand(b[i] / sp.Integer(a[i]) + sp.Rational(g[i], a[i]) * hh) for i in range(H)]
    lk = [[m[i].coeff(b[j]) for j in range(H)] for i in range(H)]  # lk(m_i, K_j)
    return sp.Matrix(H, H, lambda i, j: g[j] * lk[i][j])  # C_j winds g_j about K_j

cs = cases(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
print("H=3 all-singular arithmetic cases (L<=bound):", len(cs))
nonint = 0; bad = 0
for (t, As, a, g, e, L, Pi) in cs:
    Q = gram_B(a, g, Pi)
    if Q != Q.T: bad += 1
    if any(x.q != 1 for x in Q): nonint += 1
    v = [F(g[i], a[i]) for i in range(H)]
    QA = [[(F(g[i], a[i]) if i == j else 0) - Pi * v[i] * v[j] for j in range(H)] for i in range(H)]
    if any(F(int(sp.numer(Q[i, j])), int(sp.denom(Q[i, j]))) != QA[i][j] for i in range(H) for j in range(H)):
        bad += 1
    Z = sp.Matrix([g[1] * a[0], -g[0] * a[1], 0])
    z2 = (Z.T * Q * Z)[0]
    if z2 != g[0] * g[1] ** 2 * a[0] + g[1] * g[0] ** 2 * a[1] or z2 <= 0: bad += 1
    import numpy as np
    ev = list(np.linalg.eigvalsh(np.array(Q.tolist(), dtype=float)))
    if (sum(x > 1e-9 for x in ev), sum(x < -1e-9 for x in ev)) != (H - 1, 1): bad += 1
print("formula/Z^2/signature mismatches:", bad, " nonintegral Gram entries:", nonint)
for c in cs[:6]:
    print("  t,A,a,g,e,L,Pi =", c)
big = [c for c in cs if c[5] >= 5]
print("cases with L>=5:", len(big), " distinct (t,A,a,L):", len({(c[0], c[1], c[2], c[5]) for c in big}))
print("  e.g.", big[:3])

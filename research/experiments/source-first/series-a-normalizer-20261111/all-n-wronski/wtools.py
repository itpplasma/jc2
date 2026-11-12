# Shared tools for the Wronski-plane search (all-n-wronski/attempt.md).
# Data: solutions of (III) of exact degree d <= 6 written by ../all-n-structure/solutions.py
# (pairs (U, K) of coefficient lists over ComplexField(4000)); default directory SOLDIR below.
import os, itertools
from sage.all import load, ComplexField, PolynomialRing, prod
import flint

SOLDIR = os.environ.get('WSOLDIR',
    '/var/tmp/ert-claude/claude-1000/-home-ert-proj-jc2/17d64f8f-1676-4cb5-a2d1-5a03da97701c/scratchpad/sol')
PREC = 1200
C = ComplexField(PREC)
R = PolynomialRing(C, 'r'); r = R.gen()          # r-line
Ts = PolynomialRing(C, 's'); s = Ts.gen()        # sigma-line, r = s^2 - 1/4, tau = s + 1/2
flint.ctx.prec = 640
TINY = -120      # log10 of a relative Gram eigenvalue that counts as an exact null vector (working precision 640 bits)


def wr(a, b):
    return a * b.derivative() - a.derivative() * b


def even_odd_parts(f):
    """f(s) = fe(s^2 - 1/4) + s fo(s^2 - 1/4); returns (fe, fo) in R."""
    cs = f.list(); quarter = C(1) / 4
    ev = Ts([cs[i] if i % 2 == 0 else 0 for i in range(len(cs))])
    od = Ts([cs[i] if i % 2 == 1 else 0 for i in range(len(cs))]) // s
    def to_r(h):   # h even in s: h(s) = H(s^2), then fe(r) = H(r + 1/4)
        H = R([h[2 * i] for i in range(h.degree() // 2 + 1)]) if h != 0 else R(0)
        return H(r + quarter)
    return to_r(ev), to_r(od)


def solution_data(U, K):
    """All derived objects of one solution."""
    U = R([C(a) for a in U]); K = R([C(a) for a in K])
    d = U.degree()
    o = {'d': d, 'U': U, 'K': K, 'S': 2 * K - 1, 'g': U - K}
    g = o['g']
    o['V'] = (r - g - g ** 2) // (r * U)
    o['G'] = r * (U - 1)
    o['H'] = 2 * o['G'].derivative() / 3          # = a(s) a(-s)
    # u(s), a(s): roots of u are tau_i = 1 - K(r_i), r_i the roots of U (Theorem 3 of all-n-geometric)
    Ttau = PolynomialRing(C, 't'); t = Ttau.gen()
    taus = [1 - K(ri) for ri, m in U.roots()]
    assert len(taus) == d
    u = prod([t - ti for ti in taus])
    c = U(t ** 2 - t).leading_coefficient() / (u * u(1 - t)).leading_coefficient()
    u = u * c.sqrt()
    z, rem = (K(t ** 2 - t) - t).quo_rem(u(1 - t))
    assert rem.norm(2) < C(10) ** (-200) * z.norm(2)
    half = C(1) / 2
    us = Ts(u(s + half)); as_ = Ts(z(s + half))
    o['u'] = us; o['a'] = as_; o['ub'] = us(-s); o['ab'] = as_(-s)
    chk = us * as_(-s) - us(-s) * as_ - 2 * s
    assert chk.norm(2) < C(10) ** (-200) * us.norm(2) * as_.norm(2)
    o['ue'], o['uo'] = even_odd_parts(us)
    o['ae'], o['ao'] = even_odd_parts(as_)
    det = o['uo'] * o['ae'] - o['ue'] * o['ao']      # u(s) a(-s) - u(-s) a(s) = 2s  <=>  uo ae - ue ao = 1
    assert (det - 1).norm(2) < C(10) ** (-200) * max(1, o['ue'].norm(2) * o['ao'].norm(2))
    o['rho'] = K.leading_coefficient() / U.leading_coefficient()
    o['sign'] = '+' if o['rho'].real() > 0 else '-'
    return o


_cache = {}
def classes(d):
    """dict sign -> list of solution_data, sign = sign of k_d/u_d."""
    if d in _cache: return _cache[d]
    out = {'+': [], '-': []}
    for U, K in load(os.path.join(SOLDIR, 'solutions_d%d.sobj' % d)):
        o = solution_data(U, K)
        out[o['sign']].append(o)
    _cache[d] = out
    return out


def _gram_spectrum(rows, ncols, vectors=False):
    """rows: list of lists of C elements. Rows normalised, columns equilibrated, then the eigenvalues of the
    Hermitian Gram matrix A^H A; returns sorted log10(lambda/lambda_max) (relative squared singular values).
    With vectors=True also returns the null vectors (relative eigenvalue < 10^TINY) in the original column
    coordinates, as lists of mpmath numbers."""
    A = []
    for row in rows:
        nrm = max(abs(x) for x in row)
        if nrm == 0: continue
        A.append([x / nrm for x in row])
    cn = [max(abs(A[i][j]) for i in range(len(A))) for j in range(ncols)]
    keep = [j for j in range(ncols) if cn[j] != 0]
    M = flint.acb_mat(len(A), len(keep),
                      [flint.acb(flint.arb(str((A[i][j] / cn[j]).real())), flint.arb(str((A[i][j] / cn[j]).imag())))
                       for i in range(len(A)) for j in keep])
    B = M.conjugate().transpose() * M
    if vectors:
        ev, vecs = B.eig(right=True, algorithm='approx')
    else:
        ev = B.eig(algorithm='approx')
    vals = [abs(e.real.mid()) for e in ev]
    top = max(vals)
    lg = [(-9999.0 if v == 0 else float((v / top).log() / flint.arb(10).log())) for v in vals]
    res = sorted(lg)
    if not vectors:
        return res, len(A), len(keep), ncols - len(keep)
    import mpmath
    mpmath.mp.prec = 1000
    def tompc(z): return mpmath.mpc(mpmath.mpf(z.real.mid().str(300, radius=False)), mpmath.mpf(z.imag.mid().str(300, radius=False)))
    nulls = []
    for i in range(len(lg)):
        if lg[i] < TINY:
            v = [mpmath.mpc(0)] * ncols
            for jj, j in enumerate(keep):
                v[j] = tompc(vecs[jj, i]) / mpmath.mpf(str(cn[j]))
            nulls.append(v)
    return res, len(A), len(keep), ncols - len(keep), nulls


def mp_rank(vectors, tol=-60):
    import mpmath
    if not vectors: return 0
    Mx = mpmath.matrix([[x for x in v] for v in vectors])
    for i in range(Mx.rows):
        nrm = max(abs(Mx[i, j]) for j in range(Mx.cols))
        if nrm > 0:
            for j in range(Mx.cols): Mx[i, j] /= nrm
    sv = mpmath.svd_c(Mx, compute_uv=False)
    if len(sv) == 0: return 0
    smax = max(abs(x) for x in sv)
    if smax == 0: return 0
    return sum(1 for x in sv if abs(x) > smax * mpmath.mpf(10) ** tol)


def count_null(spec):
    n0 = sum(1 for x in spec if x < TINY)
    nxt = [x for x in spec if x >= TINY]
    return n0, (round(nxt[0], 1) if nxt else None)


def test_A(ys, degT):
    """Wronski/Bethe test: common T (deg <= degT) with T'(t) y'(t) = T(t) y''(t) at every root t of every y."""
    rows = []
    for y in ys:
        yp = y.derivative(); ypp = yp.derivative()
        rts = y.roots()
        assert sum(m for _, m in rts) == y.degree()
        for x0, m in rts:
            rows.append([(k * x0 ** (k - 1) if k > 0 else 0) * yp(x0) - x0 ** k * ypp(x0) for k in range(degT + 1)])
    spec, nr, nc, dropped = _gram_spectrum(rows, degT + 1)
    return spec, nr, nc


def test_HS(ys, degA, degB):
    """Heine-Stieltjes test: common (A, B), deg A <= degA, deg B <= degB, A(t) y''(t) + B(t) y'(t) = 0 at roots."""
    rows = []
    for y in ys:
        yp = y.derivative(); ypp = yp.derivative()
        for x0, m in y.roots():
            rows.append([x0 ** k * ypp(x0) for k in range(degA + 1)] + [x0 ** k * yp(x0) for k in range(degB + 1)])
    spec, nr, nc, dropped = _gram_spectrum(rows, degA + degB + 2)
    return spec, nr, nc


def test_C(gens_per_sol, fixed, parity, degT, normalize=None):
    """Pluecker test. gens_per_sol: list (per solution) of lists of polynomials N_0..N_{n-1} (same variable);
    fixed[k]: N_k is the same for all solutions; parity[k] in {0,1}: behaviour under the sign change (u,a)->(-u,-a).
    Unknowns: constants p_kl (k<l, equal parity, not both fixed) and T (deg <= degT); equations
    sum p_kl Wr(N_k, N_l) = T for every solution.
    Counts returned: n1 = null vectors with T, n0 = null vectors with T = 0 (identities sum p Wr = 0),
    q1, q0 = ranks of their projections to the pairs of two non-fixed generators. A null vector supported on
    pairs (fixed, non-fixed) only is a linear relation sum_k Wr(f_k, L_k) = T, i.e. a linear differential relation
    between the generators, not a plane. "Genuine" = q1 - q0: relations that need products of two non-fixed
    generators and are not explained by identities."""
    n = len(gens_per_sol[0])
    pairs = [(k, l) for k, l in itertools.combinations(range(n), 2) if parity[k] == parity[l] and not (fixed[k] and fixed[l])]
    vv = [i for i, (k, l) in enumerate(pairs) if not fixed[k] and not fixed[l]]
    rows = []; rows0 = []
    for Ns in gens_per_sol:
        if normalize is not None:
            Ns = [normalize(N) for N in Ns]
        Ws = [wr(Ns[k], Ns[l]) for k, l in pairs]
        D = max([w.degree() for w in Ws] + [degT])
        for j in range(D + 1):
            rows.append([w[j] for w in Ws] + [C(-1) if (jj == j) else C(0) for jj in range(degT + 1)])
            rows0.append([w[j] for w in Ws])
    spec, nr, nc, dropped, nul1 = _gram_spectrum(rows, len(pairs) + degT + 1, vectors=True)
    spec0, nr0, nc0, dropped0, nul0 = _gram_spectrum(rows0, len(pairs), vectors=True)
    q1 = mp_rank([[v[i] for i in vv] for v in nul1]) if vv else 0
    q0 = mp_rank([[v[i] for i in vv] for v in nul0]) if vv else 0
    return spec, spec0, nr, nc, (len(nul1), len(nul0), q1, q0)


def fmtC(res):
    spec, spec0, nr, nc, (n1, n0, q1, q0) = res
    x1 = count_null(spec)[1]
    return 'genuine %d (null %d, identities %d; ranks on products of two varying generators %d, %d), next %s (rows %d, unknowns %d)' % (
        q1 - q0, n1, n0, q1, q0, x1, nr, nc)


def independent(gens_per_sol, tol=-100):
    """indices of a maximal subset (greedy, in the given order) of generators without a linear relation with
    constant coefficients valid for all solutions (each generator is the concatenation of its coefficient
    vectors over the solutions)."""
    keep = []
    n = len(gens_per_sol[0])
    D = max(N.degree() for Ns in gens_per_sol for N in Ns)
    vec = [[Ns[i][k] for Ns in gens_per_sol for k in range(D + 1)] for i in range(n)]
    for i in range(n):
        trial = keep + [i]
        spec, _, _, _ = _gram_spectrum([list(col) for col in zip(*[vec[j] for j in trial])], len(trial))
        if spec[0] > tol: keep.append(i)
    return keep


def test_ric(pairs_per_sol, degD, degABC):
    """Fixed Riccati test: common polynomials D (deg <= degD), A, B, C (deg <= degABC) with
    D Wr(y1, y2) = A y1^2 + B y1 y2 + C y2^2 for every solution."""
    rows = []
    for y1, y2 in pairs_per_sol:
        w = wr(y1, y2); q = [y1 ** 2, y1 * y2, y2 ** 2]
        top = max(w.degree() + degD, max(x.degree() for x in q) + degABC)
        for j in range(top + 1):
            row = [w[j - k] if 0 <= j - k <= w.degree() else C(0) for k in range(degD + 1)]
            for x in q:
                row += [-(x[j - k]) if 0 <= j - k <= x.degree() else C(0) for k in range(degABC + 1)]
            rows.append(row)
    spec, nr, nc, dropped = _gram_spectrum(rows, degD + 1 + 3 * (degABC + 1))
    return spec, nr, nc


def fmt(res):
    spec = res[0]
    n0, nxt = count_null(spec)
    return 'null %d, next %s (rows %d, unknowns %d)' % (n0, nxt, res[1], res[2])

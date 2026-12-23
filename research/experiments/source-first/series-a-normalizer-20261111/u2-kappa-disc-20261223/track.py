# Parameter homotopy for the kappa family
#     K^2 - K - r = kappa U (rU - r)',   U(0) = K(0) = 1,   deg U = deg K = d,
# from the solutions at kappa0 to kappa1 along kappa(t) = kappa0 + (kappa1 - kappa0) (t + i gamma t (1 - t)).
# Unknowns x = (u_1..u_d, k_1..k_d). Each path is tracked in the rescaled variable r = lam * s, with
# lam = (|u_1| / |u_d|)^(1/(d-1)) fixed per path, so that the coefficients have comparable sizes. The
# rescaled system is the same with the term r replaced by lam * s (coefficient m is multiplied by lam^m).
# Batched RK4 predictor and Newton corrector with per-path adaptive step, relative weighted norms.
# Output: one line per solution, real and imaginary parts of u_1..u_d, k_1..k_d, then the last relative
# Newton correction (same layout as the input solution files).
# usage: python3 track.py d sols_in.txt.gz kappa0 kappa1 gamma sols_out.txt.gz
import sys, gzip, time
from fractions import Fraction
import numpy as np


def unpack(x, d):
    N = x.shape[0]
    one = np.ones((N, 1), complex)
    return np.hstack([one, x[:, :d]]), np.hstack([one, x[:, d:]])


def conv(a, b, d):
    """coefficients 1..2d of the product of two degree-d series (batched)."""
    N = a.shape[0]
    out = np.zeros((N, 2 * d + 1), complex)
    for i in range(d + 1):
        out[:, i:i + d + 1] += a[:, i:i + 1] * b
    return out[:, 1:]


def system(x, kap, lam, d):
    """F (N, 2d), dF/dkappa (N, 2d), Jacobian (N, 2d, 2d) in the rescaled variables."""
    u, k = unpack(x, d)
    w = u * np.arange(1, d + 2)[None, :]
    w[:, 0] = 0
    UW = conv(u, w, d)
    F = conv(k, k, d)
    F[:, :d] -= k[:, 1:]
    F[:, 0] -= lam
    F -= kap[:, None] * UW
    N = x.shape[0]
    J = np.zeros((N, 2 * d, 2 * d), complex)
    for m in range(1, 2 * d + 1):
        for l in range(1, d + 1):
            i = m - l
            if 0 <= i <= d:
                J[:, m - 1, l - 1] = -kap * (w[:, i] + (l + 1) * u[:, i])
                J[:, m - 1, d + l - 1] = 2 * k[:, i] - (1 if i == 0 else 0)
    return F, -UW, J


def weights(x):
    a = np.abs(x)
    return np.maximum(a, 1e-8 * a.max(axis=1, keepdims=True))


def solve(J, b, x):
    """J^-1 b with column scaling by the weights of x and row equilibration."""
    C = weights(x)
    JC = J * C[:, None, :]
    R = 1 / np.abs(JC).max(axis=2)
    return C * np.linalg.solve(JC * R[:, :, None], (b * R)[..., None])[..., 0]


def newton(x, kap, lam, d, iters):
    hist = []
    for _ in range(iters):
        F, _, J = system(x, kap, lam, d)
        dx = solve(J, F, x)
        x = x - dx
        hist.append(np.max(np.abs(dx) / weights(x), axis=1))
    return x, hist


def track(x0, lam, d, k0, k1, gamma, hmax=0.02, hmin=1e-13):
    N = x0.shape[0]
    path = lambda t: k0 + (k1 - k0) * (t + 1j * gamma * t * (1 - t))
    dpath = lambda t: (k1 - k0) * (1 + 1j * gamma * (1 - 2 * t))
    x = x0.copy(); t = np.zeros(N); h = np.full(N, 0.002); done = np.zeros(N, bool); fail = np.zeros(N, bool)
    nsteps = np.zeros(N, int); nrej = np.zeros(N, int)
    while True:
        act = ~(done | fail)
        if not act.any():
            break
        idx = np.where(act)[0]
        xa, ta, ha, la = x[idx], t[idx], np.minimum(h[idx], 1 - t[idx]), lam[idx]

        def rhs(xx, tt):
            _, Fk, J = system(xx, path(tt), la, d)
            return -solve(J, Fk * dpath(tt)[:, None], xx)
        k1_ = rhs(xa, ta)
        k2_ = rhs(xa + 0.5 * ha[:, None] * k1_, ta + 0.5 * ha)
        k3_ = rhs(xa + 0.5 * ha[:, None] * k2_, ta + 0.5 * ha)
        k4_ = rhs(xa + ha[:, None] * k3_, ta + ha)
        xp = xa + (ha[:, None] / 6) * (k1_ + 2 * k2_ + 2 * k3_ + k4_)
        xc, hist = newton(xp, path(ta + ha), la, d, 3)
        ok = (hist[0] < 1e-4) & (hist[2] < 1e-8) & np.all(np.isfinite(xc), axis=1)
        good, bad = idx[ok], idx[~ok]
        x[good] = xc[ok]; t[good] = (ta + ha)[ok]; nsteps[good] += 1
        h[good] = np.minimum(2 * h[good], hmax)
        h[bad] /= 2; nrej[bad] += 1
        done |= t >= 1 - 1e-15
        fail |= h < hmin
    return x, done, fail, nsteps, nrej


def main():
    d = int(sys.argv[1]); fin = sys.argv[2]
    k0 = float(Fraction(sys.argv[3])); k1 = float(Fraction(sys.argv[4])); gamma = float(sys.argv[5]); fout = sys.argv[6]
    A = np.array([[float(s) for s in line.split()] for line in gzip.open(fin, 'rt')])
    X = A[:, 0:4 * d:2] + 1j * A[:, 1:4 * d:2]
    N = X.shape[0]
    t0 = time.time()
    lam = (np.abs(X[:, 0]) / np.abs(X[:, d - 1])) ** (1.0 / (d - 1))
    scale = np.hstack([lam[:, None] ** np.arange(1, d + 1)[None, :]] * 2)
    Y = X * scale
    Y, _ = newton(Y, np.full(N, k0, complex), lam, d, 2)
    Y, done, fail, nsteps, nrej = track(Y, lam, d, k0, k1, gamma)
    Y, hist = newton(Y, np.full(N, k1, complex), lam, d, 4)
    Xe = Y / scale
    rel = hist[-1]
    # distinctness: smallest relative distance between two endpoints
    W = np.maximum(np.abs(Xe), 1e-300)
    dmin = np.inf
    for i in range(N):
        dd = np.max(np.abs(Xe[i + 1:] - Xe[i]) / np.maximum(W[i + 1:], W[i]), axis=1) if i + 1 < N else np.array([np.inf])
        dmin = min(dmin, dd.min())
    fin_ok = np.all(np.isfinite(Xe), axis=1)
    print('d = %d, kappa %s -> %s, gamma %.3f: %d paths, %d finished, %d failed, %d nonfinite; steps %d-%d '
          '(rejections max %d); max last rel. Newton correction %.1e; min rel. distance between endpoints %.1e; '
          'min |u_d| %.2e; %.1f s' % (d, sys.argv[3], sys.argv[4], gamma, N, done.sum(), fail.sum(), (~fin_ok).sum(),
                                      nsteps.min(), nsteps.max(), nrej.max(), rel.max(), dmin,
                                      np.abs(Xe[:, d - 1]).min(), time.time() - t0))
    with gzip.open(fout, 'wt') as f:
        for i in range(N):
            f.write(' '.join('%.17E %.17E' % (z.real, z.imag) for z in Xe[i]) + ' %.3E\n' % rel[i])


if __name__ == '__main__':
    main()

"""Independent reviewer oracle (Opus) for s.3(c) of the bb5 all-singular packet.
Different code path from check_h3.py: draw the actual curves in a concrete
Seifert-fibred S3 (orbits of (z1,z2)->(e^{iq th}z1, e^{ip th}z2)), orient S3 as
the mirror (the packet's E_source<0 convention), place K_i as fibres of
multiplicity a_i, draw C_i on a thin torus about K_i in class (mu_i+g_i h)/a_i,
and measure all pairings by a numerical Gauss linking integral after
stereographic projection.  Inputs taken from reviewed data: only the relation
beta_i=a_i m_i-g_i h and the cone multiplicities.  Arithmetic data are
re-enumerated here from (1),(3),(4) with my own loop.  Inertia is computed by
exact Fraction Lagrange diagonalisation (no numpy eigen)."""
import itertools, math, sys
from fractions import Fraction as F
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
def proj(Z):  # Z: (n,2) complex on S3 -> R3 stereographic from a generic pole
    x = np.stack([Z[:, 0].real, Z[:, 0].imag, Z[:, 1].real, Z[:, 1].imag], 1)
    pole = np.array([0.31, -0.52, 0.44, 0.0]); pole /= np.linalg.norm(pole)
    # rotate pole to e4 via Householder
    e4 = np.array([0, 0, 0, 1.0]); u = pole - e4; u /= np.linalg.norm(u)
    R = np.eye(4) - 2 * np.outer(u, u); y = x @ R.T
    return y[:, :3] / (1 - y[:, 3:4])

def lk(A, B):  # discrete Gauss linking integral of closed polylines
    dA = np.roll(A, -1, 0) - A; dB = np.roll(B, -1, 0) - B
    mA = A + dA / 2; mB = B + dB / 2
    tot = 0.0
    for k in range(0, len(mA), 1000):
        r = mA[k:k+1000, None, :] - mB[None, :, :]
        cr = np.cross(dA[k:k+1000, None, :], dB[None, :, :])
        tot += np.sum(np.einsum('ijk,ijk->ij', r, cr) / np.linalg.norm(r, axis=2) ** 3)
    return -tot / (4 * np.pi)

def curves(p, q, Ks, gs, a_s, eps):
    """Ks: list of ('x1',)|('x2',)|('reg',rho,phase). Returns K polylines, C_i and
    pushoffs C_i^+ (in R3), plus orientation-fixed classes."""
    th = np.linspace(0, 2 * np.pi, N, endpoint=False)
    out = []
    for K, g, a in zip(Ks, gs, a_s):
        def torus(x, y, rad, K=K):  # curve of class x*mu + y*fibre-direction coordinate
            if K[0] == 'x1':  # K={z1=0}, multiplicity p ; coords (alpha,beta)
                s = th; return np.stack([rad * np.exp(1j * x * s), np.sqrt(1 - rad ** 2) * np.exp(1j * y * s)], 1)
            if K[0] == 'x2':  # K={z2=0}, multiplicity q
                s = th; return np.stack([np.sqrt(1 - rad ** 2) * np.exp(1j * y * s), rad * np.exp(1j * x * s)], 1)
            rho, ph = K[1], K[2]; P = np.array([rho, np.sqrt(1 - rho ** 2) * np.exp(1j * ph)])
            v = lambda Pz: np.array([Pz[0].real, Pz[0].imag, Pz[1].real, Pz[1].imag])
            T = v(np.array([1j * q * P[0], 1j * p * P[1]])); P4 = v(P)
            B = np.linalg.svd(np.stack([P4, T]))[2][2:]  # two normal directions
            s = th; w = P4[None, :] + rad * (np.cos(x * s)[:, None] * B[0] + np.sin(x * s)[:, None] * B[1])
            w /= np.linalg.norm(w, axis=1)[:, None]; z = w[:, 0] + 1j * w[:, 1]; z2 = w[:, 2] + 1j * w[:, 3]
            tt = y * s; return np.stack([z * np.exp(1j * q * tt), z2 * np.exp(1j * p * tt)], 1)
        core = {'x1': np.stack([0 * th, np.exp(1j * th)], 1), 'x2': np.stack([np.exp(1j * th), 0 * th], 1)}
        if K[0] == 'reg':
            Kc = torus(0, 1, 0.0); fib = (0, 1)  # regular fibre: theta-direction, period 2pi
        else:
            Kc = core[K[0]]; fib = (q, p) if K[0] == 'x1' else (p, q)  # (alpha-wind, beta-wind)
        out.append(dict(K=proj(Kc), torus=torus, fib=fib, g=g, a=a))
    return out

def build(p, q, Ks, gs, a_s, eps=0.05):
    cs = curves(p, q, Ks, gs, a_s, eps)
    for c in cs:  # orient meridian so that lk_mirror(mu,K)=+1 ; lk_mirror=-lk_std
        mu = proj(c['torus'](1, 0, eps)); c['sig'] = -int(round(lk(mu, c['K'])))
        assert abs(c['sig']) == 1, (K if False else c['fib'], lk(mu, c['K']))
        # class m=(sig*mu + g*h)/a in (mu-coord, fibre-coord); h=fib
        x, y = c['sig'] + c['g'] * c['fib'][0], c['g'] * c['fib'][1]
        if c['fib'] == (0, 1): x, y = c['sig'], c['g']
        assert x % c['a'] == 0 and y % c['a'] == 0, ('nonintegral m', x, y, c['a'])
        c['C'] = proj(c['torus'](x // c['a'], y // c['a'], eps)); c['Cp'] = proj(c['torus'](x // c['a'], y // c['a'], 1.7 * eps))
        c['h'] = proj(c['torus'](*((0, 1) if c['fib'] == (0, 1) else c['fib']), 2.5 * eps))
    H = len(cs); Q = [[0] * H for _ in range(H)]; lkK = [[0] * H for _ in range(H)]; lkh = []
    for i in range(H):
        for j in range(H):
            raw = -lk(cs[i]['C'], cs[j]['Cp'] if i == j else cs[j]['C'])
            Q[i][j] = int(round(raw)); assert abs(raw - Q[i][j]) < 0.05, raw
            if i != j: lkK[i][j] = int(round(-lk(cs[i]['K'], cs[j]['K'])))
        lkh.append(int(round(-lk(cs[i]['h'], cs[i]['K']))))
    return Q, lkK, lkh

def inertia(Q):  # exact Lagrange diagonalisation
    M = [[F(x) for x in r] for r in Q]; n = len(M); d = []
    while n:
        k = next((i for i in range(n) if M[i][i] != 0), None)
        if k is None:
            i, j = next((i, j) for i in range(n) for j in range(n) if M[i][j] != 0)
            for c in range(n): M[i][c] += M[j][c]
            for r in range(n): M[r][i] += M[r][j]
            continue
        piv = M[k][k]; d.append(piv)
        M = [[M[r][c] - M[r][k] * M[k][c] / piv for c in range(n) if c != k] for r in range(n) if r != k]; n -= 1
    return sum(x > 0 for x in d), sum(x < 0 for x in d)

def data(Lmax=60):  # own re-enumeration of H=3 all-singular data from (1),(3),(4)
    out = []
    for t in range(3):
        for As in itertools.combinations_with_replacement(range(2, 6), t):
            for a in itertools.combinations_with_replacement(range(1, 6), 3):
                ex = list(As) + [x for x in a if x > 1]
                if len(ex) > 2 or (len(ex) == 2 and math.gcd(*ex) != 1): continue
                Pi = math.prod(As) * math.prod(a)
                L = Pi * (1 + t - sum(F(1, x) for x in As) + sum(F(1, x) for x in a))
                if L.denominator != 1 or L > Lmax: continue
                L = int(L); gs = []
                for ai in a:
                    gs.append([g for g in range(2, 6) if (g * L - 1) % ai == 0 and math.gcd(g, ai) == 1
                               and 2 <= g <= (g * L - 1) // ai - 1])
                if all(gs): out.append((t, As, a, L, Pi, tuple(x[0] for x in gs)))
    return out

if __name__ == '__main__':
    D = data(); print('own H=3 data classes (t,A,a) with some admissible g:', len(D))
    picks = {}
    for d in D:
        key = (d[0], len([x for x in d[2] if x > 1]))
        if key not in picks and max(list(d[1]) + list(d[2]) + [1]) <= 3: picks[key] = d
    bad = 0
    sel = list(picks.values())[int(sys.argv[2]):int(sys.argv[3])] if len(sys.argv) > 3 else list(picks.values())
    print('selected classes', [(d[0], d[1], d[2]) for d in sel])
    for (t, As, a, L, Pi, g) in sel:
        ex = [('A', x) for x in As] + [('a', i) for i in range(3) if a[i] > 1]
        ex += [('n', 1)] * (2 - len(ex))
        ordr = lambda e: e[1] if e[0] != 'a' else a[e[1]]
        p, q = ordr(ex[0]), ordr(ex[1])
        Ks = []; regk = 0
        for i in range(3):
            if a[i] > 1: Ks.append('x1' if ex[0] == ('a', i) else 'x2'); Ks[-1] = (Ks[-1],)
            else: Ks.append(('reg', [0.45, 0.62, 0.78][regk], [0.0, 2.1, 4.2][regk])); regk += 1
        Q, lkK, lkh = build(p, q, Ks, list(g), list(a), eps=0.06)
        v = [F(g[i], a[i]) for i in range(3)]
        QF = [[(v[i] if i == j else 0) - Pi * v[i] * v[j] for j in range(3)] for i in range(3)]
        ok = all(Q[i][j] == QF[i][j] for i in range(3) for j in range(3))
        okK = all(lkK[i][j] == -Pi // (a[i] * a[j]) for i in range(3) for j in range(3) if i != j)
        okh = all(lkh[i] == -Pi // a[i] for i in range(3))
        z = [g[1] * a[0], -g[0] * a[1], 0]
        z2 = sum(z[i] * Q[i][j] * z[j] for i in range(3) for j in range(3))
        inn = inertia(Q); EY = F(-1, Pi) + sum(v)
        good = ok and okK and okh and z2 == g[0]*g[1]**2*a[0] + g[0]**2*g[1]*a[1] and inn == (2, 1) and EY != 0
        bad += not good
        print('t,A,a,L,Pi,g,(p,q)=', (t, As, a, L, Pi, g, (p, q)), 'Q=', Q, 'lkK ok', okK, 'lkh ok', okh,
              'Q=formula', ok, 'Z2', z2, 'inertia', inn, 'E_Y', EY)
    print('cases', len(picks), 'failures', bad)

"""Inner/outer mechanism on all computed solutions of (III), d = 3..10 (11..13 if present).

Q := 4 g1^2 - 3 = k1^2 - (4/3) u1^2.  r1 = zero of U of smallest modulus ("inner"),
eps = sum over the other zeros rho of 1/rho ("outer").  Exact split (verify_identities.py, E2):
    Q = A + B,   A = (2 - 5 u1/(3 k1)) * eps / r1,
    B = (2 - 5 u1/(3 k1)) * e2(1/rho) + (3 k3 - 8 u3)/(6 k1)
(A uses u2 = eps/r1 + e2(1/rho)).  First-order prediction for the extremal solutions:
Q ~ lambda_pm eps with lambda_pm = (1/r1^0) (1 + 3h)/(3 + 4h), h = +-sqrt(3)/2.
Part 1: A, B over all solutions.  Part 2: extremal solutions per class.  Part 3: size of
U and K on the outer zeros' loop of the extremal solutions, in units of sqrt|r|.
"""
import numpy as np
from load import *

h = {+1: H1, -1: -H1}
r10 = {c: -1 / (-3 - 3 * h[c]) for c in (+1, -1)}                # degree-1 zero of U
lam = {c: (1 / r10[c]) * (1 + 3 * h[c]) / (3 + 4 * h[c]) for c in (+1, -1)}

print("Part 1: Q = A + B over all solutions (A first order in the outer zeros)")
print(" d cls   n   min Re A    max|arg A|/pi  max|arg Q|/pi  max |B|/|A|  max |B|/Re A   min Re eps  max|arg eps|/pi  |Q/(lambda eps)| range  |r2/r1| at worst |B|/Re A  |B|/Re A at extremal")
ext = {}; extra = {}
for d in degrees():
    u, k = load(d); s = sign_class(u, k); g = g1(u, k)
    for cl in (+1, -1):
        idx = np.where(s == cl)[0]
        A = []; B = []; Q = []; E = []; Z = []
        for j in idx:
            z = zeros_U(u[j]); r1 = z[0]; o = z[1:]
            eps = np.sum(1 / o)
            fac = 2 - 5 * u[j, 0] / (3 * k[j, 0])
            q = 4 * g[j]**2 - 3
            a = fac * eps / r1
            A.append(a); B.append(q - a); Q.append(q); E.append(eps); Z.append(z)
        A = np.array(A); B = np.array(B); Q = np.array(Q); E = np.array(E)
        jm = np.argmin(np.abs(g[idx]) - H1); jw = np.argmax(np.abs(B) / A.real)
        r21 = np.array([abs(z[1] / z[0]) for z in Z])
        extra[(d, cl)] = (r21.min(), abs(Q[jw]), r21[jw], int(np.argmin(np.abs(Q)) == np.argmax(r21)),
                          np.abs(np.angle(A)).max() / np.pi)
        print(f"{d:2d} {cl:+d} {len(idx):5d}  {A.real.min():.3e}  {np.abs(np.angle(A)).max()/np.pi:.3f}"
              f"          {np.abs(np.angle(Q)).max()/np.pi:.3f}          {np.max(np.abs(B)/np.abs(A)):.3f}"
              f"        {np.max(np.abs(B)/A.real):.3f}        {E.real.min():.2e}    {np.abs(np.angle(E)).max()/np.pi:.3f}"
              f"           [{np.abs(Q/(lam[cl]*E)).min():.3f},{np.abs(Q/(lam[cl]*E)).max():.3f}]"
              f"         {abs(Z[jw][1]/Z[jw][0]):.1f}                        {abs(B[jm])/A[jm].real:.4f}")
        ext[(d, cl)] = dict(g=g[idx][jm], Q=Q[jm], eps=E[jm], z=Z[jm], u=u[idx][jm], k=k[idx][jm])

print("\nPart 1b: min |r2/r1| over the class; |Q| and |r2/r1| at the worst |B|/Re A;"
      " is the smallest |Q| at the largest |r2/r1| (1 = yes)?")
for (d, cl), (mn, qw, rw, same, aA) in sorted(extra.items()):
    print(f"{d:2d} {cl:+d}  min|r2/r1| = {mn:7.2f}   |Q| at worst = {qw:9.4f} (|r2/r1| = {rw:.2f})   {same}")

print("\nPart 2: extremal solution (smallest |g1|) per class; lambda_+ = %.4f, lambda_- = %.4f" % (lam[1], lam[-1]))
print(" d cls  |g1|-sqrt3/2   d*(|g1|-sqrt3/2)  d*eps     Q/(lambda eps)  r1        |r2|/d^2   outer scale ratio (-/+)")
for d in degrees():
    for cl in (+1, -1):
        e = ext[(d, cl)]
        m = abs(e['g']) - H1
        ratio = ''
        if cl == -1:
            gp = np.exp(np.mean(np.log(np.abs(ext[(d, 1)]['z'][1:]))))
            gm = np.exp(np.mean(np.log(np.abs(e['z'][1:]))))
            ratio = f"{gm/gp:.2f}"
        print(f"{d:2d} {cl:+d}   {m:.4e}      {d*m:.5f}          {d*e['eps'].real:.5f}   {(e['Q']/(lam[cl]*e['eps'])).real:.4f}"
              f"          {e['z'][0].real:.5f}  {abs(e['z'][1])/d**2:.4f}     {ratio}")

print("\nPart 3: extremal solutions, |U|/sqrt|r| and |K|/sqrt|r| at the midpoints between")
print("angularly consecutive outer zeros (around their mean), and |K(rho)|^2/|rho| at the outer zeros")
for d in [x for x in degrees() if x >= 5]:
    for cl in (+1, -1):
        e = ext[(d, cl)]
        U = np.concatenate(([1], e['u'])); K = np.concatenate(([1], e['k']))
        o = e['z'][1:]; c0 = np.mean(o)
        o = o[np.argsort(np.angle(o - c0))]
        mids = (o + np.roll(o, -1)) / 2
        Uv = np.abs(np.polyval(U[::-1], mids)) / np.sqrt(np.abs(mids))
        Kv = np.abs(np.polyval(K[::-1], mids)) / np.sqrt(np.abs(mids))
        Kz = np.abs(np.polyval(K[::-1], o))**2 / np.abs(o)
        print(f"{d:2d} {cl:+d}  |U|/sqrt|r| in [{Uv.min():.2f},{Uv.max():.2f}]  |K|/sqrt|r| in [{Kv.min():.2f},{Kv.max():.2f}]"
              f"  |K(rho)|^2/|rho| in [{Kz.min():.3f},{Kz.max():.3f}]   |U(0.5 r_2)|/sqrt(0.5|r_2|) = "
              f"{abs(np.polyval(U[::-1], 0.5*e['z'][1]))/np.sqrt(0.5*abs(e['z'][1])):.2f}")

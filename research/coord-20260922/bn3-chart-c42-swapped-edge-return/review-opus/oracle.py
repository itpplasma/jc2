"""Fresh-review oracle for bn3 C42 (independent code path; no sympy, no author code).
R1: univariate homogeneous-bracket ODE 12 phi' L - 2 phi L' = L, L=t^4 (t-alpha)^20 (from
    [X^-w1 f1, X^-w2 f2] = X^-(w1+w2-2) (w2 f1' f2 - w1 f1 f2')), own elimination over F_p and Q.
R2: bivariate check mod p: plug solution into own list-based bracket; kernel of full ansatz.
R3: clause arithmetic from GGHV (2.5), Def 5.5; SLE alignment p/q; toy-control Newton geometry."""
from fractions import Fraction as Fr
import random
P = 1000003

def solve(M, rhs, mod=None):
    """Gauss-Jordan; returns (rank, consistent, solution dict) over F_mod or Q."""
    n = len(M[0]); A = [row[:] + [r] for row, r in zip(M, rhs)]
    inv = (lambda a: pow(a, mod-2, mod)) if mod else (lambda a: 1/a)
    red = (lambda a: a % mod) if mod else (lambda a: a)
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(A)) if red(A[i][c]) != 0), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]; iv = inv(A[r][c]); A[r] = [red(x*iv) for x in A[r]]
        for i in range(len(A)):
            if i != r and red(A[i][c]) != 0:
                f = A[i][c]; A[i] = [red(x - f*y) for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    cons = all(red(A[i][n]) == 0 for i in range(r, len(A)))
    return r, cons, {c: A[i][n] for i, c in enumerate(piv)}

def pmul(a, b, red):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] = red(r[i+j] + x*y)
    return r
def pder(a, red): return [red(i*a[i]) for i in range(1, len(a))] or [0]

def Lpoly(al, red):
    L = [1]
    for _ in range(20): L = pmul(L, [red(-al), 1], red)
    return [0, 0, 0, 0] + L                      # t^4 (t-al)^20

def R1(al, mod=None, D=15):
    red = (lambda a: a % mod) if mod else (lambda a: a)
    L = Lpoly(al, red); Lp = pder(L, red); N = len(L) + D
    cols = []
    for k in range(D+1):                          # phi = t^k
        e = [0]*(k+1); e[k] = 1
        c1 = pmul(pder(e, red), L, red) if k else [0]
        c2 = pmul(e, Lp, red)
        v = [0]*N
        for i, x in enumerate(c1): v[i] = red(v[i] + 12*x)
        for i, x in enumerate(c2): v[i] = red(v[i] - 2*x)
        cols.append(v)
    M = [[cols[k][i] for k in range(D+1)] for i in range(N)]
    rhs = [L[i] if i < len(L) else 0 for i in range(N)]
    return solve(M, rhs, mod)

print("== R1 over F_p, p=%d, deg phi<=15 ==" % P)
random.seed(4242)
for _ in range(3):
    al = random.randrange(1, P)
    r, c, s = R1(al, P)
    nz = sorted(k for k, v in s.items() if v % P)
    print(f"alpha={al}: rank={r}/16 consistent={c} support t^{nz}")
print("== R1 over Q at alpha=12 and the author's closed form ==")
al = Fr(12); r, c, s = R1(al)
print("rank", r, "consistent", c, "phi coeffs", {k: str(v) for k, v in s.items() if v})
cf = [Fr(0)]*5; a = al                         # -(1/(4a^3)) t (t-a)((9/14)t^2-(3/2)a t+a^2)
q = pmul(pmul([0, 1], [-a, 1], lambda x: x), [a*a, Fr(-3, 2)*a, Fr(9, 14)], lambda x: x)
cf = [-x/(4*a**3) for x in q]
print("closed form matches R1:", all(s.get(k, 0) == (cf[k] if k < len(cf) else 0) for k in range(16)))
print("F = X^-2 phi(X^3Y): monomials X^(3k-2)Y^k:", {(3*k-2, k): str(v) for k, v in enumerate(cf) if v})

print("== R2 bivariate mod p: full weight-2 ansatz X^(3j-2)Y^j, j=0..14, own bracket ==")
def bmul(A, B):
    r = {}
    for (i, j), x in A.items():
        for (k, l), y in B.items():
            r[(i+k, j+l)] = (r.get((i+k, j+l), 0) + x*y) % P
    return {k: v for k, v in r.items() if v}
def br(A, B):   # [A,B] = A_X B_Y - A_Y B_X
    AX = {(i-1, j): i*x % P for (i, j), x in A.items() if i}
    AY = {(i, j-1): j*x % P for (i, j), x in A.items() if j}
    BX = {(i-1, j): i*x % P for (i, j), x in B.items() if i}
    BY = {(i, j-1): j*x % P for (i, j), x in B.items() if j}
    r = bmul(AX, BY)
    for k, v in bmul(AY, BX).items(): r[k] = (r.get(k, 0) - v) % P
    return {k: v for k, v in r.items() if v}
al = random.randrange(1, P)
ell = {(0, 4): 1}
for _ in range(20): ell = bmul(ell, {(3, 1): 1, (0, 0): (-al) % P})
cols = [br({(3*j-2, j): 1}, ell) for j in range(15)]
keys = sorted(set().union(*cols) | set(ell))
M = [[cl.get(k, 0) for cl in cols] for k in keys]
r, c, s = solve(M, [ell.get(k, 0) for k in keys], P)
nz = sorted(j for j, v in s.items() if v % P)
print(f"alpha={al}: eqs={len(keys)} rank={r}/15 consistent={c} support j={nz} st(F)={(3*max(nz)-2, max(nz))}")
Fm = {(3*j-2, j): s[j] for j in nz}
print("[F,ell]==ell mod p:", br(Fm, ell) == ell)

print("== R3a clause arithmetic (GGHV Def 5.5(3), (2.5) with (rho,sigma)=(3,-1), l0=1) ==")
A0, A1 = (Fr(12), Fr(30)), (Fr(16, 3), Fr(10))
for m in (2, 3):
    en = (m*A0[0], m*A0[1]); c = 3*en[0] - en[1]          # face line 3i-j=c
    mlam = m*A1[1]; k0 = m*(A1[0] - mlam/m*Fr(1, 3))
    # line through (k0,0) must be the same line (consistency of printed A1 with en)
    print(f"m={m}: en={en} line 3i-j={c}, k0={k0} (line hits y=0 at i={Fr(c,3)}), m_lam={mlam}, "
          f"deg q = en_y/3 = {en[1]/3}, single root forced: {mlam == en[1]/3}, m|m_lam: {mlam % m == 0}")
print("(3,-1).(A0-A1) =", 3*(A0[0]-A1[0]) - (A0[1]-A1[1]))

print("== R3b SLE alignment p/q=(b-a)/(bB-aA) recomputed ==")
for name, (a, b), (A, B) in [("C42", (1, 3), (30, 12)), ("C45", (1, 3), (33, 12)), ("G44", (1, 4), (33, 11)),
                             ("G28", (2, 7), (21, 7)), ("G32", (1, 4), (24, 8)), ("G33/G36", (1, 3), (24, 9))]:
    pq = Fr(b-a, b*B-a*A); print(f"{name}: p/q={pq}, qm={2*pq.denominator}, st(F)={(pq*A, pq*B)}")

print("== R3c rotation/positivity on random supports with the C42 eta face and pole 2 ==")
import math
def hull(pts):
    pts = sorted(set(pts))
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]                              # counterclockwise vertices
def ang(d): return math.atan2(d[1], d[0]) % (2*math.pi)
face = [(3*k, 4+k) for k in range(21)]
eta, om = (-1, 3), (1, -3)
bad = 0; random.seed(7)
for trial in range(300):
    extra = []
    while len(extra) < random.randint(1, 30):
        j = random.randint(0, 24); i = random.randint(-10, 84)
        if -i+3*j < 12 and i-3*j <= 2 and i+j <= 84: extra.append((i, j))
    j = random.randint(0, 24); extra.append((3*j+2, j)) if 4*j+2 <= 84 else extra.append((2, 0))
    S = face + extra; V = hull(S)
    Wp = max((p for p in S if p[0]-3*p[1] == 2), key=lambda p: p[1])
    # outward normals of hull edges (ccw), primitive
    edges = []
    for k in range(len(V)):
        p, q2 = V[k], V[(k+1) % len(V)]; dx, dy = q2[0]-p[0], q2[1]-p[1]
        g = math.gcd(dx, dy); edges.append(((dy//g, -dx//g), p, q2))
    a_om, a_eta = ang(om), ang(eta) + 2*math.pi
    cand = sorted((ang(n) + (2*math.pi if ang(n) <= a_om else 0), n, p, q2) for n, p, q2 in edges)
    cand = [x for x in cand if a_om < x[0] <= a_eta]
    th = cand[0]
    ok = Wp in (th[2], th[3]) and th[0] < a_eta
    for kk in range(400):                                 # sample directions in [theta', eta]
        t = th[0] + (a_eta - th[0])*kk/399; d = (math.cos(t), math.sin(t))
        if max(d[0]*x + d[1]*y for x, y in S) <= 1e-9: ok = False
    bad += not ok
print("trials=300, failures of (W' endpoint of theta' < eta and v>0 on [theta',eta]):", bad)
toy = face + [(2, 0)]
print("toy H=Y^4(X^3Y-a)^20+X^2: v_omega =", max(i-3*j for i, j in toy), " W'=(2,0) in 6Z^2:", (2 % 6, 0) == (0, 0))

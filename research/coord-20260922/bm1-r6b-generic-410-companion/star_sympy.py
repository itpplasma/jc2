# Engine 1 (sympy): j=1 generic (4,10) cap arithmetic and S3 source-star equations.
# Usage: timeout 120 python3 star_sympy.py
from itertools import product
from math import gcd
import sympy as sp

t = sp.symbols('t')
m, r, s = 2, 2, 5


def cinf_writhe(a):
    # positive 4-braid (s2 s1 s3 s2)^s s1^(a-2s); sl+1 = writhe - strands + 1
    return (4 * s + (a - 2 * s)) - 4 + 1


def cinf_alex(a):
    # Delta_J = Delta_T(2,5)(t^2) * Delta_T(2,a)(t); c_inf = 2g = degree
    d25 = sp.cancel((t**10 - 1) * (t - 1) / ((t**2 - 1) * (t**5 - 1)))
    d2a = sp.cancel((t**(2 * a) - 1) * (t - 1) / ((t**2 - 1) * (t**a - 1)))
    return sp.degree(sp.expand(d25.subs(t, t**2) * d2a), t)


for j in (5, 3, 1):
    a = 20 - j
    c1, c2 = cinf_writhe(a), cinf_alex(a)
    assert c1 == c2
    B = m * a - c1
    det = (r * s) * m - a * 1
    print(f"j={j} a={a} c_inf={c1} B={B} det(h0,h_C)={det}")

RECORDS = []  # (q, r, E): 7r = 3q + E, E in {10,5,2,-3}
for q in range(1, 40):
    for E in (10, 5, 2, -3):
        if (3 * q + E) % 7 == 0 and (3 * q + E) >= 0:
            RECORDS.append((q, (3 * q + E) // 7, E))


def order_h0(ell, beta, N):
    # brute force: least n>0 with (n,0) in lattice <(ell,beta),(0,N)>, basis (h0,h_C)
    n = 1
    while True:
        if n % ell == 0 and ((n // ell) * beta) % N == 0:
            return n
        n += 1


def parts(total, k):
    if k == 1:
        yield (total,)
        return
    for x in range(1, total - k + 2):
        for rest in parts(total - x, k - 1):
            yield (x,) + rest


def edge_options(ell, N, hermite, newlem):
    out = set()
    betas = range(N) if hermite else [None]
    for beta in betas:
        for (q, rr, E) in RECORDS:
            L = N * ell
            if hermite:
                n = order_h0(ell, beta, N)
                if n * q != L:
                    continue
            else:
                if L % q:
                    continue
                n = L // q
            D = n * (q + rr)
            if rr == 0:  # ordinary cover (q=1): reviewed gcd lemma
                if gcd(D, 10) != 1:
                    continue
                if newlem and D % 10 not in (1, 9):
                    continue
            out.add((q, rr, E, n, L, D))
    return sorted(out)


for e in range(2, 10):
    G = gcd(e, 12); N = e // G; A = 12 // G
    surv = {0: [], 1: [], 2: []}
    for k in range(0, G + 1):
        for bb, tt, v in product(range(3), range(1, 8), range(3)):
            if 4 * bb + 2 * (tt - 1) + v != G - k:
                continue
            if bb > 0 or v > 1 or (v == 1 and A % 2 == 0):
                continue  # H1 = Z^t of the filled piece
            for ells in set(tuple(sorted(p)) for p in parts(G + k, tt)):
                for lvl, (herm, newl) in enumerate(((False, False), (True, False), (True, True))):
                    opts = [edge_options(l, N, herm, newl) for l in ells]
                    for combo in product(*opts):
                        if sum(c[5] for c in combo) == 2 * e:
                            surv[lvl].append((k, tt, v, ells, combo))
    print(f"e={e} (G,N,A)=({G},{N},{A}) survivors: count-only={len(surv[0])}"
          f" +Hermite={len(surv[1])} +newOrdinary={len(surv[2])}")
    for x in surv[1][:4]:
        print("   Hermite survivor (k,t,v,ells,[(q,r,E,n,L,D)]):", x)

# branched-cover homology: |H1(Sigma_D)| = |Res(Phi10, (t^D-1)/(t-1))|
P10 = sp.cyclotomic_poly(10, t)
for D in (3, 7, 9, 11, 13):
    R = sp.resultant(P10, sp.cancel((t**D - 1) / (t - 1)), t)
    sl = sorted({abs(10 * qq + sg) for qq in range(-3, 4) for sg in (1, -1)})
    print(f"D={D} |H1(branched)|={abs(R)} D in {{|10q+-1|}}: {D in sl}")

"""hM-prime sanity checks (non-Keller geometry + local corner algebra).

(1) Danielewski-type Y_n = {x z = y (y-1)...(y-(n-1))}, n = hM+1: Y smooth,
    j(a,t) = (a, a t, t prod_{i>=1}(a t - i)) is an open immersion A2 -> Y with
    image Y minus the hM lines M_i = {x=0, y=i}, i=1..hM (pairwise disjoint).
    Method A: sympy Groebner (singular ideal) + exact inverse round trip.
    Method B (independent oracle): brute-force F_p point counts.
(2) Corner algebra per prime: P = u^-r (A0 + u^k w^e), Q = u^-s gives
    dP^dQ = s e u^(k-r-s-1) w^(e-1) (up to sign), so A = k-r-s-1 and
    adjunction A = e b - 2 gives k = e b + r + s - 1, independently per corner.
Run: timeout 120 python3 check_hm_models.py
"""
import itertools, random
import sympy as sp

x, y, z, a, t, u, w = sp.symbols('x y z a t u w')

def dan(hM):
    f = x*z - sp.prod([y - i for i in range(hM + 1)])
    # (1A) smoothness
    G = sp.groebner([f, sp.diff(f, x), sp.diff(f, y), sp.diff(f, z)], x, y, z, order='grevlex')
    smooth = (list(G.exprs) == [1])
    img = (a, a*t, t*sp.prod([a*t - i for i in range(1, hM + 1)]))
    on_surface = sp.expand(f.subs({x: img[0], y: img[1], z: img[2]}, simultaneous=True)) == 0
    # inverse: t = y/x on x!=0; near retained line M_0 (x=0,y=0): t = z/prod(y-i)
    inv1 = sp.simplify(img[1]/img[0] - t) == 0
    inv2 = sp.simplify(img[2]/sp.prod([img[1] - i for i in range(1, hM + 1)]) - t) == 0
    # (1B) F_p counts, independent brute force
    counts = []
    for p in (5, 7, 11):
        if p <= hM:
            continue
        Y = [(X, Yv, Z) for X in range(p) for Yv in range(p) for Z in range(p)
             if (X*Z - sp.prod([Yv - i for i in range(hM + 1)])) % p == 0]
        miss = [P for P in Y if P[0] == 0 and P[1] in range(1, hM + 1)]
        imgset = set()
        for A_ in range(p):
            for T_ in range(p):
                Z_ = T_
                for i in range(1, hM + 1):
                    Z_ = Z_*(A_*T_ - i)
                imgset.add((A_ % p, (A_*T_) % p, Z_ % p))
        ok = (len(Y) == p*p + hM*p and len(miss) == hM*p and len(imgset) == p*p
              and imgset == set(Y) - set(miss))
        counts.append((p, len(Y), len(miss), len(imgset), ok))
    return smooth, on_surface, inv1, inv2, counts

def corner(r, s, e, k):
    A0 = 1 + 3*u + 2*u**2
    P = u**(-r)*(A0 + u**k*w**e)
    Q = u**(-s)
    J = sp.simplify(sp.diff(P, u)*sp.diff(Q, w) - sp.diff(P, w)*sp.diff(Q, u))
    target = s*e*u**(k - r - s - 1)*w**(e - 1)
    return sp.simplify(J - target) == 0 or sp.simplify(J + target) == 0

if __name__ == '__main__':
    allok = True
    for hM in (2, 3):
        sm, on, i1, i2, cnt = dan(hM)
        ok = sm and on and i1 and i2 and all(c[-1] for c in cnt)
        allok &= ok
        print(f"Danielewski hM={hM}: smooth={sm} on={on} inv={i1 and i2} Fp={cnt} -> {'PASS' if ok else 'FAIL'}")
    random.seed(20260923)
    cok = True
    for _ in range(12):
        r = random.randint(2, 6); s = r + random.randint(1, 5)
        if sp.gcd(r, s) != 1:
            continue
        for e in (1, 2, 3, 5):   # e_j = 1 allowed for a second prime
            b = random.randint(-3, 4)
            k = e*b + r + s - 1
            Avol = k - r - s - 1
            cok &= corner(r, s, e, k) and Avol == e*b - 2
    allok &= cok
    print("corner/adjunction per prime:", 'PASS' if cok else 'FAIL')
    print("ALL", 'PASS' if allok else 'FAIL')

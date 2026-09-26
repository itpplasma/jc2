"""Independent oracle: does P = A u^2 + B u + C admit Q with J(P,Q) = 1?
Direct linear solve over GF(p) of P_f Q_u - P_u Q_f = 1 for all Q with
deg_u Q <= DU, deg_f Q <= DF.  Uses no part of the quadratic-field lemma.
Usage: python3 mate_search.py [seed]"""
import random, sys
p = 1000003
DU, DF = 5, 36

def mul(a, b):
    r = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            r[(i+k, j+l)] = (r.get((i+k, j+l), 0) + x*y) % p
    return {k: v for k, v in r.items() if v}

def df(a):
    return {(i-1, j): i*x % p for (i, j), x in a.items() if i}

def du(a):
    return {(i, j-1): j*x % p for (i, j), x in a.items() if j}

def poly_f(cs, j):  # sum cs[i] f^i u^j
    return {(i, j): c % p for i, c in enumerate(cs) if c % p}

def upoly(cs):
    r = [1]
    for c in cs:  # prod (f - c)
        r = [((r[i-1] if i else 0) - c*(r[i] if i < len(r) else 0)) % p
             for i in range(len(r)+1)]
    return r

def has_mate(A, B, C):
    P = {}
    for d in (poly_f(A, 2), poly_f(B, 1), poly_f(C, 0)):
        P.update(d)
    Pf, Pu = df(P), du(P)
    cols, rows = [], {}
    for i in range(DF+1):
        for j in range(DU+1):
            m = {(i, j): 1}
            col = {}
            for k, v in mul(Pf, du(m)).items():
                col[k] = (col.get(k, 0) + v) % p
            for k, v in mul(Pu, df(m)).items():
                col[k] = (col.get(k, 0) - v) % p
            col = {k: v for k, v in col.items() if v}
            for k in col:
                rows.setdefault(k, len(rows))
            cols.append(col)
    rows.setdefault((0, 0), len(rows))
    n = len(cols)
    M = [[0]*(n+1) for _ in rows]
    for c, col in enumerate(cols):
        for k, v in col.items():
            M[rows[k]][c] = v
    M[rows[(0, 0)]][n] = 1
    r = 0  # Gaussian elimination mod p; inconsistent row => no mate
    for c in range(n+1):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        if c == n:
            return False
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p-2, p)
        M[r] = [x*inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                t = M[i][c]
                M[i] = [(x - t*y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return True

def sq(a):
    out = [0]*(2*len(a)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(a):
            out[i+j] = (out[i+j] + x*y) % p
    return out

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rnd = random.Random(seed)
R = lambda: rnd.randrange(1, p)
rv = lambda n: [R() for _ in range(n)]
r0 = R()
cases = {
  # positive controls (mates exist): P=(u+b(f))^2+f, and P=u^2+u+f
  "ctrl A=1, P=(u+b)^2+f": (sq([1]), [2*x % p for x in [0]+rv(3)], None),
  "ctrl P=u^2+u+f": ([1], [1], [0, 1]),
  # deg A=8 families (lemma: no mate)
  "a=(f-r)^4, B(r)=0": (sq(upoly([r0]*4)), None, rv(5)),
  "a=f^3(f-r), random B,C": (sq(upoly([0, 0, 0, r0])), rv(4), rv(5)),
  "a=f^4, B(0)!=0": (sq(upoly([0]*4)), rv(3), rv(4)),
  "a=(f-r)^2(f-s)^2, B(r)=0": (sq(upoly([r0, r0, R(), R()])), None, rv(4)),
  "a random quartic": (sq(rv(5)), rv(5), rv(6)),
  # lemma allows only odd multiplicity >=3: a=f^3, B=f^2
  "a=f^3, B=f^2, C=const": (sq(upoly([0]*3)), [0, 0, 1], [R()]),
}
for name, (A, B, C) in cases.items():
    if name.startswith("ctrl A=1"):
        b = [0] + rv(3)
        B = [2*x % p for x in b]
        C = [x % p for x in sq(b)]
        C[1] = (C[1] + 1) % p
    if B is None:  # B = random multiple of (f-r)^1 or of (f-r)(f-s)
        B = upoly([r0]) if "(f-r)^4" in name else upoly([r0])
        B = [x*R() % p for x in B]
    print(f"{name:32s} mate(deg_u<={DU},deg_f<={DF}): {has_mate(A, B, C)}")

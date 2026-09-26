# Exact word problem in H = F<a,b> x| F<s,t> (normal form f*w), search hom G_author -> H
# with x1 -> s (C1 meridian), x0,x2 -> conjugates of t (C2 meridians).
import itertools, sys
SGN = int(sys.argv[1]) if len(sys.argv) > 1 else 1
def red(w):
    out = []
    for c in w:
        if out and out[-1] == -c: out.pop()
        else: out.append(c)
    return tuple(out)
inv = lambda w: tuple(-c for c in reversed(w))
A, B = 1, 2          # fibre letters a,b ; base letters s=3,t=4
# automorphism images of a,b for base letter (conjugation by that letter)
PHI = {3: {A: (A,), B: (B, A)}, -3: {A: (A,), B: (B, -A)},
       4: {A: (A, -SGN*B) if SGN>0 else (A, B), B: (B,)}, -4: None}
# phi_t: a -> a b^{-sgn}; inverse: a -> a b^{sgn}
PHI[4] = {A: red((A,) + ((-B,) if SGN > 0 else (B,))), B: (B,)}
PHI[-4] = {A: red((A,) + ((B,) if SGN > 0 else (-B,))), B: (B,)}
def apply(letter, f):
    m = PHI[letter]; out = ()
    for c in f:
        out += m[c] if c > 0 else inv(m[-c])
    return red(out)
def act(w, f):
    for c in reversed(w): f = apply(c, f)
    return f
def mul(x, y):
    return (red(x[0] + act(x[1], y[0])), red(x[1] + y[1]))
def ginv(x):
    f, w = x; wi = inv(w)
    return (inv(act(wi, f)), wi)
ONE = ((), ())
def word(ws, im):  # ws: tuple of signed generator indices 1..3 for x0,x1,x2
    r = ONE
    for c in ws:
        r = mul(r, im[abs(c)] if c > 0 else ginv(im[abs(c)]))
    return r
def parse(s):  # 'x2^-1*x1*...' -> signed indices (x0->1,x1->2,x2->3)
    out = []
    for tok in s.split('*'):
        base, _, e = tok.partition('^'); e = int(e) if e else 1
        g = int(base[1]) + 1
        out += [g if e > 0 else -g] * abs(e)
    return tuple(out)
RELS = {0: ["x2^-1*x1^-1*x0*x1*x2*x1^-1*x0^-1*x1",
  "x1*x2*x1*x2*x1^-1*x2^-1*x1^-1*x0*x1*x0^-1*x1^-1*x0^-1",
  "x1^-1*x0^-1*x1*x0*x1*x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2"],
 1: ["x2*x1^-1*x0*x1*x2^-1*x1^-1*x0^-1*x1",
  "x0^-1*x1*x2*x1*x2^-1*x1^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1",
  "x2^-1*x0^-1*x2^-1*x1^-1*x0*x1*x0*x1^-1*x2*x1^-1*x0^-1*x1*x0*x1"]}
fw = [()]
for L in range(1, 4):
    fw += [w for w in itertools.product([A,-A,B,-B], repeat=L) if red(w) == w]
conj = [(f, w) for f in fw for w in [(), (3,), (-3,)]]
T, S = ((), (4,)), ((), (3,))
for which in (0, 1):
    rels = [parse(r) for r in RELS[which]]
    hits = []
    for c0 in conj:
        i0 = mul(mul(c0, T), ginv(c0))
        for c2 in conj:
            im = {1: i0, 2: S, 3: mul(mul(c2, T), ginv(c2))}
            if all(word(r, im) == ONE for r in rels):
                hits.append((c0, c2))
    print(f"SGN={SGN} presentation {which}: {len(hits)} homs; first: {hits[:2]}")

# Numerical oracle for the Translate Lemma at the checkpoint, independent of the Nori argument.
# pi_1(C^2 \ {x^3=y^2}) = B_3 via (x,y) -> roots of u^3 - 3xu + 2y (centred cubics).
# For each lasso in K' \ C (K' = (a+s^2, 1+2s^3)), record the braid of the 3 roots.
import numpy as np, sys
a0 = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
base = complex(sys.argv[2]) if len(sys.argv) > 2 else None
hc = np.polynomial.polynomial.polymul  # unused
# h(s) = 3s^6 - 3a s^4 + 4 s^3 - 3a^2 s^2 + 1 - a^3  (b=1)
punct = np.roots([3, 0, -3*a0, 4, -3*a0**2, 0, 1 - a0**3])
def roots_at(s):
    x = a0 + s*s; y = 1 + 2*s**3
    return np.roots([1, 0, -3*x, 2*y])
def track(path):
    cur = roots_at(path[0]); word = []
    for s in path[1:]:
        new = roots_at(s)
        # match by nearest neighbour (steps are small; check separation)
        perm = [int(np.argmin(abs(new - c))) for c in cur]
        if len(set(perm)) < 3: raise RuntimeError("ambiguous match")
        nxt = new[perm]
        o0 = np.argsort(cur.real, kind='stable'); o1 = np.argsort(nxt.real, kind='stable')
        if not np.array_equal(o0, o1):
            # adjacent transposition(s) of the real ordering
            pos0 = {k: i for i, k in enumerate(o0)}; pos1 = {k: i for i, k in enumerate(o1)}
            for i in range(2):
                p, q = o0[i], o0[i+1]
                if pos1[p] > pos1[q]:
                    # strand p (left) passes strand q; sign from imaginary parts at crossing
                    sgn = 1 if cur[p].imag + nxt[p].imag > cur[q].imag + nxt[q].imag else -1
                    word.append((i+1)*sgn)
            if abs(np.sum([abs(pos1[k]-pos0[k]) for k in range(3)])) > 2:
                raise RuntimeError("double swap in one step; refine")
        cur = nxt
    return word, cur
def seg(p, q, n): return [p + (q-p)*t for t in np.linspace(0, 1, n)]
r = 0.2*min(abs(p - q) for i, p in enumerate(punct) for q in punct[i+1:])
def good(b):
    if min(abs(b-p) for p in punct) < 3*r: return False
    for p in punct:
        d = p-b
        for q in punct:
            if abs(q-p) < 1e-9: continue
            t = np.clip(((q-b)*np.conj(d)).real/abs(d)**2, 0, 1)
            if abs(b+t*d-q) < 1.5*r: return False
    return True
if base is None:
    rng = np.random.default_rng(1)
    while True:
        base = complex(*rng.uniform(-2, 2, 2))
        if good(base): break
print("alpha =", a0, "base =", base, "r =", r)
words = []
for k, p in enumerate(sorted(punct, key=lambda c: np.angle(c - base))):
    # segment must avoid other punctures by > r
    d = p - base; others = [q for q in punct if abs(q-p) > 1e-9]
    for q in others:
        t = np.clip(((q-base)*np.conj(d)).real/abs(d)**2, 0, 1)
        if abs(base + t*d - q) < 1.5*r: raise RuntimeError("segment too close to puncture")
    e = p - r*d/abs(d)
    circ = [p - r*d/abs(d)*np.exp(2j*np.pi*t) for t in np.linspace(0, 1, 4000)]
    path = seg(base, e, 20000) + circ + seg(e, base, 20000)
    w, fin = track(path)
    start = roots_at(base)
    closed = max(min(abs(fin - c)) for c in start) < 1e-6
    # free reduction
    red = []
    for g in w:
        if red and red[-1] == -g: red.pop()
        else: red.append(g)
    words.append(red)
    print(f"lasso {k}: puncture {p:.4f}, closed={closed}, expsum={sum(np.sign(red))}, word={red}")
def gap(wd): return "*".join(("a" if abs(g)==1 else "b") + ("^-1" if g<0 else "") for g in wd) or "One(F)"
with open(f"words_a{a0}.g", "w") as f:
    f.write("F:=FreeGroup(\"a\",\"b\");; a:=F.1;; b:=F.2;; G:=F/[a*b*a*(b*a*b)^-1];;\n")
    f.write("ws:=[" + ",".join(gap(w) for w in words) + "];;\n")
    f.write("H:=Subgroup(G, List(ws, w->MappedWord(w,[a,b],GeneratorsOfGroup(G))));;\n")
    f.write("Print(\"index of H in B3 = \", Index(G,H), \"\\n\");\nQUIT;\n")

# artin.py -- free-group words, right Artin action of braids (Sage convention), Stallings folding.
# Independent, self-contained implementation (pure Python 3, no Sage/GAP) used by make_data.py.
# Words are lists of nonzero ints, +j = g_j, -j = g_j^-1 (1-based).  Braids are lists of nonzero ints,
# +i = s_i, -i = s_i^-1 (1-based), applied LEFT TO RIGHT (right action: (x . a) . b = x . (a b)).
# Convention (Sage, checked by the R1-nofold reviewer): g_i . s_i = g_i g_{i+1} g_i^-1, g_{i+1} . s_i = g_i.

def reduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a: out.pop()
        else: out.append(a)
    return out

def inv(w): return [-a for a in reversed(w)]

def mul(*ws):
    out = []
    for w in ws:
        for a in w:
            if out and out[-1] == -a: out.pop()
            else: out.append(a)
    return out

def conj(u, w): return mul(u, w, inv(u))          # u w u^-1

def gen_images(n, i, e):
    """images of g_1..g_n under s_i^e (e = +1 / -1)."""
    img = {j: [j] for j in range(1, n + 1)}
    if e == 1: img[i] = [i, i + 1, -i]; img[i + 1] = [i]
    else:      img[i] = [i + 1];        img[i + 1] = [-(i + 1), i, i + 1]
    return img

def apply_images(img, w):
    out = []
    for a in w:
        for b in (img[a] if a > 0 else inv(img[-a])):
            if out and out[-1] == -b: out.pop()
            else: out.append(b)
    return out

def act(n, w, braid, maxlen=None):
    """w . braid (letter by letter).  maxlen: abort if an intermediate word exceeds it."""
    for b in braid:
        w = apply_images(gen_images(n, abs(b), 1 if b > 0 else -1), w)
        if maxlen is not None and len(w) > maxlen: raise OverflowError(len(w))
    return w

def split_conj(w):
    """w = v g_k v^-1 with k > 0  ->  (k, v); else None."""
    i, j = 0, len(w) - 1
    while i < j and w[i] == -w[j]: i += 1; j -= 1
    if i != j or w[i] < 0: return None
    return w[i], w[:i]

def power(w, k): return mul(*([w] * k)) if k >= 0 else mul(*([inv(w)] * (-k)))

def local_relator(X1, X2, m):
    """the single defining relator of the local group of alpha = s^m on strands (X1, X2):
       m odd = 2h+1:  X2^-1 W^h X1 W^-h (torus knot T(2,m));  m even = 2h: [X1, W^h];  W = X1 X2."""
    W = mul(X1, X2)
    if m % 2 == 1:
        h = (m - 1) // 2; return mul(inv(X2), power(W, h), X1, power(W, -h))
    h = m // 2; return mul(inv(X1), inv(power(W, h)), X1, power(W, h))

# ---------------- Stallings folding: index of a finitely generated subgroup of F_n ----------------
def fold(n, gens):
    """returns (number of vertices of the folded core graph, is_complete) -- if the folded graph is
       complete (every vertex has all 2n edges) the subgroup has finite index = number of vertices;
       index 1 iff one vertex and complete."""
    adj = [dict()]
    parent = [0]
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    edges = []
    for w in gens:
        v = 0
        for k, a in enumerate(w):
            if k == len(w) - 1: u = 0
            else:
                u = len(parent); parent.append(u); adj.append(dict())
            edges.append((v, a, u)); v = u
    # fold until no vertex has two outgoing edges with the same label
    changed = True
    while changed:
        changed = False
        seen = {}
        for (v, a, u) in edges:
            rv, ru = find(v), find(u)
            for (x, lab, y) in ((rv, a, ru), (ru, -a, rv)):
                if (x, lab) in seen:
                    z = find(seen[(x, lab)])
                    if z != y:
                        parent[max(z, y)] = min(z, y); changed = True
                else: seen[(x, lab)] = y
    verts = sorted(set(find(v) for v in range(len(parent))))
    out = {v: set() for v in verts}
    for (v, a, u) in edges: out[find(v)].add(a); out[find(u)].add(-a)
    complete = all(len(out[v]) == 2 * n for v in verts)
    return len(verts), complete

def index_in_free_group(n, gens):
    nv, complete = fold(n, gens)
    return nv if complete else None    # None = infinite index

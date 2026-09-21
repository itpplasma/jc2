# freegrp.py -- free-group words, Artin braid action (Sage right-action convention),
# Stallings folding (index / rank / membership / conjugate-containing-generator).
# Words: lists of nonzero ints, +j = g_j, -j = g_j^-1 (1-based generators).

def reduce(w):
    out = []
    for a in w:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return out

def inv(w):
    return [-a for a in reversed(w)]

def mul(*ws):
    out = []
    for w in ws:
        for a in w:
            if out and out[-1] == -a:
                out.pop()
            else:
                out.append(a)
    return out

def conj(u, w):           # u w u^-1
    return mul(u, w, inv(u))

def artin_gen_images(n, i, e):
    """Images of g_1..g_n under the right action of s_i^e (i in 1..n-1, e=+-1):
       Sage convention: g_i . s_i = g_i g_{i+1} g_i^-1, g_{i+1} . s_i = g_i."""
    img = {j: [j] for j in range(1, n + 1)}
    if e == 1:
        img[i] = [i, i + 1, -i]
        img[i + 1] = [i]
    else:
        img[i] = [i + 1]
        img[i + 1] = [-(i + 1), i, i + 1]
    return img

def apply_images(img, w):
    out = []
    for a in w:
        piece = img[a] if a > 0 else inv(img[-a])
        for b in piece:
            if out and out[-1] == -b:
                out.pop()
            else:
                out.append(b)
    return out

def act(n, w, braid):
    """w . braid, braid = list of nonzero ints (+i = s_i, -i = s_i^-1), applied left to right."""
    for b in braid:
        w = apply_images(artin_gen_images(n, abs(b), 1 if b > 0 else -1), w)
    return w

def braid_automorphism(n, braid):
    """dict j -> g_j . braid."""
    return {j: act(n, [j], braid) for j in range(1, n + 1)}

def compose_auto(n, A, B):
    """automorphism of (braid a then braid b): g -> (g.a).b = B applied to A(g)."""
    return {j: apply_images(B, A[j]) for j in range(1, n + 1)}

# ---------------- Stallings folding ----------------
class Graph:
    def __init__(self, n):
        self.n = n
        self.edges = []          # list of dict label->target for each vertex (label in +-1..n)
        self.parent = []
    def add_vertex(self):
        self.edges.append({}); self.parent.append(len(self.parent) - 0)
        self.parent[-1] = len(self.parent) - 1
        return len(self.edges) - 1

def fold(n, gens):
    """Stallings core graph (rooted at 0) of <gens>. Returns (adj, root) after folding,
       adj: list of dicts label->target (both orientations stored)."""
    adj = [{}]
    for w in gens:
        v = 0
        for k, a in enumerate(w):
            last = (k == len(w) - 1)
            if a in adj[v] and not last:
                v = adj[v][a]
            elif last:
                if a in adj[v]:
                    u = adj[v][a]
                    if u != 0:
                        adj = identify(adj, u, 0)
                else:
                    adj[v][a] = 0
                    adj[0].setdefault(-a, v)
                    if adj[0][-a] != v:
                        adj = identify(adj, adj[0][-a], v)
            else:
                u = len(adj); adj.append({})
                adj[v][a] = u; adj[u][-a] = v
                v = u
    return full_fold(adj)

def identify(adj, a, b):
    """Merge vertex a into vertex b (b survives), then fold everything."""
    if a == b:
        return adj
    return full_fold(adj, [(a, b)])

def full_fold(adj, pending=None):
    # union-find over vertices; then rebuild
    parent = list(range(len(adj)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry: return False
        if rx == 0: parent[ry] = rx
        else: parent[rx] = ry
        return True
    # collect all edges
    E = set()
    for v, d in enumerate(adj):
        for a, u in d.items():
            E.add((v, a, u))
    if pending:
        for a, b in pending:
            union(a, b)
    changed = True
    while changed:
        changed = False
        seen = {}
        for (v, a, u) in list(E):
            rv, ru = find(v), find(u)
            key = (rv, a)
            if key in seen:
                if find(seen[key]) != ru:
                    union(seen[key], ru); changed = True
            else:
                seen[key] = ru
    new_index = {}
    for v in range(len(adj)):
        r = find(v)
        if r not in new_index:
            new_index[r] = len(new_index)
    # ensure root 0 maps to 0
    r0 = find(0)
    if new_index[r0] != 0:
        other = [r for r, i in new_index.items() if i == 0][0]
        new_index[other], new_index[r0] = new_index[r0], 0
    out = [{} for _ in range(len(new_index))]
    for (v, a, u) in E:
        out[new_index[find(v)]][a] = new_index[find(u)]
        out[new_index[find(u)]][-a] = new_index[find(v)]
    return out

def core_graph(n, gens):
    return fold(n, [reduce(w) for w in gens if reduce(w)])

def rank(adj):
    E = sum(len(d) for d in adj) // 2
    return E - len(adj) + 1

def is_full(adj, n):
    return all(len(d) == 2 * n for d in adj)

def index(adj, n):
    """index of the subgroup in F_n: number of vertices if complete, else None (infinite)."""
    return len(adj) if is_full(adj, n) else None

def contains(adj, w):
    v = 0
    for a in w:
        if a not in adj[v]:
            return False
        v = adj[v][a]
    return v == 0

def loop_vertex(adj, j):
    """vertex with a loop labelled +j (unique if the subgroup is a free factor with one class); None if none."""
    vs = [v for v, d in enumerate(adj) if d.get(j) == v]
    return vs

def path_to(adj, target):
    """label word of a path from 0 to target (BFS)."""
    from collections import deque
    prev = {0: None}; dq = deque([0])
    while dq:
        v = dq.popleft()
        if v == target:
            break
        for a, u in adj[v].items():
            if u not in prev:
                prev[u] = (v, a); dq.append(u)
    w = []
    v = target
    while prev[v] is not None:
        pv, a = prev[v]; w.append(a); v = pv
    return list(reversed(w))

def cluster(adj, n):
    """sheets j whose meridian class meets the subgroup as a loop-labelled vertex."""
    return sorted(j for j in range(1, n + 1) if loop_vertex(adj, j))

def conjugator_containing(n, gens, j):
    """u with u^-1 <gens> u containing g_j, i.e. u g_j u^-1 in <gens>; None if no loop."""
    adj = core_graph(n, gens)
    vs = loop_vertex(adj, j)
    if not vs:
        return None
    return path_to(adj, vs[0])

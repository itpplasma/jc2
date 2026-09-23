"""Independent cross-check of Lemma P (no GAP): pure-Python permutation closure.
For n <= 6: a = canonical k-cycle (1..k) (every single-cycle element up to
conjugacy), b ranges over ALL nontrivial permutations of degree n.
G = <a,b>; A, B = normal closures of a, b in G.
Violation := G transitive, [A,B] = 1, b has a fixed point.  Predicted: 0.
Control: same with b fixed-point-free (hits expected > 0).
Also re-verifies the mu = 6 survivor datum and that two b-conjugates never suffice.
Run: timeout 120 python3 check_P.py
"""
from itertools import permutations

def mul(p, q):  # (p*q)(x) = q(p(x))  (GAP convention: apply p first)
    return tuple(q[p[x]] for x in range(len(p)))

def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)

def closure(gens, n):
    e = tuple(range(n)); S = {e}; frontier = [e]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = mul(g, s)
                if h not in S:
                    S.add(h); new.append(h)
        frontier = new
    return S

def normal_closure(x, G, n):
    conj = {mul(mul(inv(g), x), g) for g in G}
    return closure(list(conj), n)

def transitive(gens, n):
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for g in gens:
            if g[v] not in seen:
                seen.add(g[v]); st.append(g[v])
    return len(seen) == n

def cycle(n, pts):
    p = list(range(n))
    for i, x in enumerate(pts):
        p[x] = pts[(i + 1) % len(pts)]
    return tuple(p)

viol = ctrl = tested = 0
for n in range(2, 7):
    e = tuple(range(n))
    allp = [p for p in permutations(range(n)) if p != e]
    for k in range(2, n + 1):
        a = cycle(n, list(range(k)))
        for b in allp:
            if not transitive([a, b], n):
                continue
            G = closure([a, b], n)
            A = normal_closure(a, G, n); B = normal_closure(b, G, n)
            comm = all(mul(x, y) == mul(y, x) for x in A for y in B)
            fixed = any(b[i] == i for i in range(n))
            tested += fixed
            if comm and fixed:
                viol += 1
            if comm and not fixed:
                ctrl += 1
print(f"pairs tested (b with fixed pt, transitive)={tested} violations={viol} control hits={ctrl}")

# mu = 6 survivor datum (0-based points)
n = 6
a, a2 = cycle(n, [0, 1]), cycle(n, [1, 2])
b1, b2, b3 = cycle(n, [3, 4]), cycle(n, [0, 5]), cycle(n, [2, 3])
G = closure([a, a2, b1, b2, b3], n)
A = normal_closure(a, G, n); B = normal_closure(b1, G, n)
print("survivor: |G|=", len(G), "transitive=", transitive([a, a2, b1, b2, b3], n),
      "[A,B]=1:", all(mul(x, y) == mul(y, x) for x in A for y in B),
      "node pair commute:", mul(b1, b2) == mul(b2, b1))
transp = [cycle(n, [i, j]) for i in range(n) for j in range(i + 1, n)]
two = sum(transitive([a, a2, s, t], n) for s in transp for t in transp)
print("transitive with two transposition b-conjugates:", two)

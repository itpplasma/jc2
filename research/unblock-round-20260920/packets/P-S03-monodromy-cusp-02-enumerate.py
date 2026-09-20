"""S03 step 2: enumerate transitive rho: G -> S_mu up to simultaneous conjugation,
G = pi_1(A^2 - cusp) = <a,b | aba=bab> = <u,v | u^2=v^3>, meridian m = a = v^-1 u.

Method (NOT brute force over S_mu^2): for each conjugacy class of S_mu take one
representative u, list all v in S_mu with v^3 = u^2, then split that list into
orbits of the centraliser C(u) acting by conjugation.  This enumerates all pairs
(u,v) with u^2=v^3 up to simultaneous conjugation.  Step 1 proved the bijection
(u,v) <-> (a,b)=(v^-1 u, u^-1 v^2) with aba=bab, so this enumerates all rho.
"""
import itertools
from collections import Counter

def mul(p, q):                      # right action: (p*q)(i) = q(p(i))
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, v in enumerate(p): r[v] = i
    return tuple(r)
def pw(p, k):
    n = len(p); r = tuple(range(n))
    if k < 0: p, k = inv(p), -k
    for _ in range(k): r = mul(r, p)
    return r
def ctype(p):
    n = len(p); seen = [False]*n; out = []
    for i in range(n):
        if not seen[i]:
            l = 0; j = i
            while not seen[j]: seen[j] = True; j = p[j]; l += 1
            out.append(l)
    return tuple(sorted(out, reverse=True))
def transitive(gens, n):
    seen = {0}; st = [0]
    while st:
        i = st.pop()
        for g in gens:
            for q in (g, inv(g)):
                j = q[i]
                if j not in seen: seen.add(j); st.append(j)
    return len(seen) == n
def gengroup(gens, n):
    e = tuple(range(n)); G = {e}; st = [e]
    while st:
        x = st.pop()
        for g in gens:
            y = mul(x, g)
            if y not in G: G.add(y); st.append(y)
    return G

def enumerate_classes(n, rel=(2, 3)):
    """all (u,v) with u^rel0 = v^rel1 up to simultaneous conjugation"""
    S = [tuple(p) for p in itertools.permutations(range(n))]
    reps = {}
    for p in S: reps.setdefault(ctype(p), p)
    out = []; total_pairs = 0
    for ct, u in sorted(reps.items()):
        cent = [g for g in S if mul(g, u) == mul(u, g)]
        target = pw(u, rel[0])
        vs = [v for v in S if pw(v, rel[1]) == target]
        total_pairs += len(vs) * (len(S) // len(cent))
        rem = set(vs); 
        while rem:
            v = next(iter(rem))
            orb = {mul(mul(inv(g), v), g) for g in cent}
            assert orb <= rem, "orbit escapes solution set"
            rem -= orb
            out.append((u, v, len(orb) * (len(S) // len(cent))))
    return out, total_pairs

def brute_pairs(n, rel=(2, 3)):
    S = [tuple(p) for p in itertools.permutations(range(n))]
    return sum(1 for u in S for v in S if pw(u, rel[0]) == pw(v, rel[1]))

def report(n, rel=(2, 3), label=""):
    cls, total = enumerate_classes(n, rel)
    rows = []
    for (u, v, orbsize) in cls:
        a = mul(inv(v), u); b = mul(inv(u), pw(v, 2))
        assert mul(mul(a, b), a) == mul(mul(b, a), b) or rel != (2, 3)
        tr = transitive([a, b], n)
        fix = [i for i in range(n) if a[i] == i]
        rows.append(dict(u=u, v=v, a=a, b=b, orbsize=orbsize, transitive=tr,
                         ctype=ctype(a), fix=fix,
                         imgorder=len(gengroup([a, b], n))))
    return rows, total

if __name__ == "__main__":
    print("=== cross-check: class-wise enumeration total vs brute force over S_n^2 ===")
    for n in range(1, 7):
        rows, total = report(n)
        bf = brute_pairs(n) if n <= 6 else None
        print("  n=%d  classes(up to conj)=%3d  pairs(summed orbit sizes)=%7d  bruteforce=%s  %s"
              % (n, len(rows), total, bf, "OK" if bf == total else "*** MISMATCH ***"))
    print()
    print("=== MUTATION CONTROL: wrong relation u^2 = v^4 (not a torus-knot group) ===")
    for n in range(2, 6):
        rows, total = report(n, rel=(2, 4))
        rows23, total23 = report(n, rel=(2, 3))
        print("  n=%d  #pairs(u^2=v^4)=%6d  vs #pairs(u^2=v^3)=%6d  %s"
              % (n, total, total23, "differs (test is relation-sensitive)" if total != total23 else "*** SAME ***"))
    print()
    print("=== transitive rho up to conjugacy, meridian m = a = v^-1 u ===")
    print("  mu | # classes | # transitive | # transitive with Fix(m) != empty")
    for n in range(2, 8):
        rows, _ = report(n)
        tr = [r for r in rows if r["transitive"]]
        fx = [r for r in tr if r["fix"]]
        print("  %2d | %9d | %12d | %d" % (n, len(rows), len(tr), len(fx)))
    print()
    print("=== detail: transitive classes with at least one fixed sheet ===")
    print("  mu  cycletype(m)  d=#Fix  m_1=mu-d(max)  |image|  image=S_mu?  u-type          v-type")
    for n in range(2, 8):
        rows, _ = report(n)
        for r in sorted([r for r in rows if r["transitive"] and r["fix"]],
                        key=lambda r: (r["ctype"], r["imgorder"])):
            import math
            print("  %2d  %-12s  %6d  %12d  %7d  %-11s  %-14s  %s"
                  % (n, str(r["ctype"]), len(r["fix"]), n - len(r["fix"]), r["imgorder"],
                     str(r["imgorder"] == math.factorial(n)), str(ctype(r["u"])), str(ctype(r["v"]))))

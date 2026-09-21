#!/usr/bin/env python3
"""Falsification phase, permutation level (independent re-implementation of
W3's H1--H7 datum; W3 = RED-two-point-cycle/check_two_point_cycle.py).

Question 1 of the task: does adding the global ledger
    e_1 + e_2 + Delta_{y1} + Delta_{y2} + r = mu - 1          (H6)
remove every permutation datum with eps_i > r?  (W3's H6 already IS the
ledger; here we re-derive it independently and scan the immersed sector.)

Datum (C_1-tube frame at y_1): meridians m1, m2 at y_1, missing sets E1, E2;
y_2 data pulled back through the C_1 tube: m1 (unchanged, tube lemma), m2b,
E1 (unchanged), E2b; cycle holonomy H = T_1^{-1} T_2 with H m2 H^-1 = m2b,
H(E2) = E2b.  Immersed sector: every local orbit is a singleton or one cycle
of a single meridian inside that meridian's missing set (C/126 (L), C/299),
so Delta = 0 at both nodes.

Also tested: the prime-orbit refinement X' (H maps every m2-cycle of E2 to
itself as a set), which is the permutation shadow of "the Gamma_1 branch at
the Z-point over y_1 continues into the Gamma_1 branch at the Z-point over
y_2 of the SAME missing prime Z".
"""
import itertools, sys, time

def compose(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(p)))
def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
def supp(p): return frozenset(i for i in range(len(p)) if p[i] != i)
def img(p, S): return frozenset(p[i] for i in S)
def cycles(p):
    seen, out = set(), []
    for s in range(len(p)):
        if s in seen: continue
        c, x = [], s
        while x not in seen:
            seen.add(x); c.append(x); x = p[x]
        out.append(frozenset(c))
    return out
def orbits(gens, n):
    seen, out = set(), []
    for s in range(n):
        if s in seen: continue
        orb, st = {s}, [s]
        while st:
            x = st.pop()
            for g in gens:
                if g[x] not in orb: orb.add(g[x]); st.append(g[x])
        seen |= orb; out.append(frozenset(orb))
    return out

def local_ok(m1, m2, E1, E2, n):
    """H1 commutation, H2 supports in missing sets, H3 separation, H4 (L)."""
    if compose(m1, m2) != compose(m2, m1): return False
    if not (supp(m1) <= E1 and supp(m2) <= E2): return False
    if E1 & E2: return False
    for O in orbits([m1, m2], n):
        a, b = bool(O & E1), bool(O & E2)
        if a and b: return False
        if a and any(m2[i] != i for i in O): return False
        if b and any(m1[i] != i for i in O): return False
    return True

def datum(n, m1, m2, E1, E2, H, r, transitive=True):
    """Return dict or None. Independent derivation of the identity."""
    m2b = compose(compose(H, m2), inverse(H)); E2b = img(H, E2)
    if not local_ok(m1, m2, E1, E2, n) or not local_ok(m1, m2b, E1, E2b, n): return None
    Om = frozenset(range(n))
    fix1 = frozenset(i for i in range(n) if m1[i] == i and m2[i] == i)
    fix2 = frozenset(i for i in range(n) if m1[i] == i and m2b[i] == i)
    A1 = fix1 - E1 - E2; A2p = fix2 - E1 - E2b          # A'_{y2} in the C_1 frame
    D1 = n - len(E1) - len(E2) - len(A1); D2 = n - len(E1) - len(E2b) - len(A2p)
    if len(E1) + len(E2) + D1 + D2 + r != n - 1: return None   # H6 ledger
    trans = len(orbits([m1, m2, m2b, H], n)) == 1
    if transitive and not trans: return None       # H7 transitivity of displayed elements
    eps = len(A1 & E2b)
    common = A1 & A2p
    # independent check of W3's identity |A1 n A2'| = 1 + r + D2 - |A1 n (E2b u V2b)|
    V2b = Om - E1 - E2b - A2p
    assert len(common) == 1 + r + D2 - len(A1 & (E2b | V2b))
    # prime-orbit refinement X': every m2-cycle inside E2 is H-stable as a set
    primes = [c for c in cycles(m2) if c <= E2]
    Xprime = all(img(H, c) == c for c in primes)
    return dict(mu=n, e1=len(E1), e2=len(E2), D1=D1, D2=D2, r=r, eps=eps,
                n1=len(A1), common=len(common), Xprime=Xprime, trans=trans)

def s5_control():
    n = 5
    def pc(cyc):
        p = list(range(n))
        for c in cyc:
            for a, b in zip(c, c[1:] + c[:1]): p[a] = b
        return tuple(p)
    m1, m2 = pc([(0, 1)]), pc([(2, 3)])
    T1, T2 = pc([(0, 1, 2)]), pc([(2, 3, 4)])
    H = compose(inverse(T1), T2)
    d = datum(n, m1, m2, frozenset({0, 1}), frozenset({2, 3}), H, 0)
    print("C/300 S5 control (ledger 2+2+0+0+0 = 4 = mu-1 holds):", d)
    assert d and d["eps"] == 1 and d["r"] == 0 and d["common"] == 0 and not d["Xprime"]
    print("=> a LEDGER-CONSISTENT permutation datum with eps > r exists (X fails at permutation level).")

def cycle_type_reps(n):
    """Pairs (m1, m2) with disjoint supports up to simultaneous conjugation:
    choose partitions of subsets; realise canonically on {0..n-1}."""
    reps = []
    for k1 in range(0, n + 1):
        for k2 in range(0, n + 1 - k1):
            for lam1 in partitions(k1):
                for lam2 in partitions(k2):
                    if any(x == 1 for x in lam1) or any(x == 1 for x in lam2): continue
                    p1 = list(range(n)); p2 = list(range(n)); pos = 0
                    for L in lam1:
                        for t in range(L): p1[pos + t] = pos + (t + 1) % L
                        pos += L
                    for L in lam2:
                        for t in range(L): p2[pos + t] = pos + (t + 1) % L
                        pos += L
                    reps.append((tuple(p1), tuple(p2), k1, k2))
    return reps
def partitions(k, mx=None):
    if mx is None: mx = k
    if k == 0: yield (); return
    for f in range(min(k, mx), 0, -1):
        for rest in partitions(k - f, f): yield (f,) + rest

def scan(n, max_r=2, max_extra=2):
    P = list(itertools.permutations(range(n)))
    stats = {}
    for m1, m2, k1, k2 in cycle_type_reps(n):
        s1, s2 = supp(m1), supp(m2)
        rest = [i for i in range(n) if i not in s1 | s2]
        for x1 in range(0, max_extra + 1):
            for X1 in itertools.combinations(rest, x1):
                E1 = s1 | frozenset(X1)
                rest2 = [i for i in rest if i not in X1]
                for x2 in range(0, max_extra + 1):
                    for X2 in itertools.combinations(rest2, x2):
                        E2 = s2 | frozenset(X2)
                        if not E1 or not E2: continue
                        r = n - 1 - len(E1) - len(E2)          # immersed ledger forces r
                        if r < 0 or r > max_r: continue
                        if not local_ok(m1, m2, E1, E2, n): continue
                        for H in P:
                            d = datum(n, m1, m2, E1, E2, H, r, transitive=False)
                            if d is None: continue
                            key = (d["e1"], d["e2"], r)
                            st = stats.setdefault(key, dict(total=0, fail=0, maxeps=0, xprime_fail=0, xprime_fail_eps0=0, noH7=0, noH7_eps0=0))
                            st["noH7"] += 1
                            if d["eps"] == 0: st["noH7_eps0"] += 1
                            if not d["trans"]: continue
                            st["total"] += 1
                            if d["eps"] > r: st["fail"] += 1
                            st["maxeps"] = max(st["maxeps"], d["eps"])
                            if not d["Xprime"]:
                                st["xprime_fail"] += 1
                                if d["eps"] == 0: st["xprime_fail_eps0"] += 1
    return stats

if __name__ == "__main__":
    s5_control()
    for n in (3, 4, 5, 6):
        t = time.time(); st = scan(n)
        print("mu=%d (immersed, ledger imposed, r<=2, conj.-reduced (m1,m2)): %.1fs" % (n, time.time() - t))
        for key in sorted(st):
            s = st[key]
            print("  (e1,e2,r)=%s H1-H7 valid=%d  eps>r: %d  max eps=%d  X'-fail=%d (eps=0 among them: %d) | H1-H6 only: %d, of which eps=0: %d" % (
                key, s["total"], s["fail"], s["maxeps"], s["xprime_fail"], s["xprime_fail_eps0"], s["noH7"], s["noH7_eps0"]))

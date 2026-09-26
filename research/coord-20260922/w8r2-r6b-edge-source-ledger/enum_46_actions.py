"""Transitive end actions of pi_1(E(J)), J=C_(m,a)(T(r,s)), meridian type e 1^(mu-e),
residue degree one (ell_1 preserves the e-cycle), with the (B) ledger requirement
E=mu-1-e vs the end-allowed maximum (e-1)*g(J).  Presentation = nine-sheet s.2,
generalized: x^r=y^s=h0, m0=x y^-1, ell0=h0 m0^-(rs); q^m=h, b=q t,
m0=b^m h^-v, ell0=b^-a h^u (m u - a v = 1), m1=t, ell1=h t^-(m a).
Calibration: reproduces the frozen nine-sheet action for (m,r,s,a)=(4,3,4,23)."""
import itertools, sys
def comp(a, b): return tuple(a[i] for i in b)          # a o b (b first)
def inv(a):
    r = [0]*len(a)
    for i, j in enumerate(a): r[j] = i
    return tuple(r)
def pw(a, k):
    n = len(a); r = tuple(range(n))
    if k < 0: a, k = inv(a), -k
    for _ in range(k): r = comp(a, r)
    return r
def cyc(n, *cs):
    p = list(range(n))
    for c in cs:
        for i, x in enumerate(c): p[x] = c[(i+1) % len(c)]
    return tuple(p)
def uv(m, a):
    for v in range(0, m+1):
        if (1 + a*v) % m == 0: return (1 + a*v)//m, v
def cable_words(q, t, m, a):
    u, v = uv(m, a); h = pw(q, m); b = comp(q, t)
    m0 = comp(pw(b, m), pw(h, -v)); l0 = comp(pw(b, -a), pw(h, u))
    return h, m0, l0, comp(h, pw(t, -m*a))
def orbit(gens, x0):
    seen = {x0}; st = [x0]
    while st:
        x = st.pop()
        for g in gens:
            y = g[x]
            if y not in seen: seen.add(y); st.append(y)
    return seen
# calibration on the nine-sheet control
x = cyc(9, (0,1,2), (3,4,5), (6,7,8)); y = cyc(9, (1,2,3,4), (5,6,7,8))
t = cyc(9, (0,1)); q = cyc(9, (1,3,6,5))
h, m0, l0, l1 = cable_words(q, t, 4, 23)
assert pw(q, 4) == h and m0 == comp(x, inv(y)) and pw(x, 3) == pw(y, 4)
assert l0 == comp(pw(x, 3), pw(m0, -12)), "nine-sheet calibration failed"
print("calibration nine-sheet OK")
def enum(m, r, s, a, mu, e):
    n = mu; I = tuple(range(n)); t = cyc(n, tuple(range(e)))
    allp = list(itertools.permutations(range(n)))
    roots = {}
    for g in allp: roots.setdefault(pw(g, r), []).append(g)
    sols = set()
    cent = [g for g in allp if comp(g, t) == comp(t, g)]
    for q in allp:
        h = pw(q, m)
        if comp(h, t) != comp(t, h): continue
        h_, m0, l0, l1 = cable_words(q, t, m, a)
        if not all(l1[i] < e for i in range(e)): continue   # residue degree one
        h0 = comp(l0, pw(m0, r*s))
        for x in roots.get(h0, []):
            y = comp(inv(m0), x)
            if pw(y, s) != h0: continue
            if len(orbit([x, y, t, q], 0)) != n: continue
            key = min(tuple(comp(comp(c, g), inv(c)) for g in (x, y, q)) for c in cent)
            sols.add(key)
    return len(sols)
if __name__ == "__main__":
    m, r, s = 2, 2, 3
    g0 = (r-1)*(s-1)//2
    for a in (1, 5, 7, 9):
        gJ = m*g0 + (m-1)*(a-1)//2; B = a - 3
        for mu in range(2, int(sys.argv[1]) + 1):
            for e in range(2, mu + 1):
                N = enum(m, r, s, a, mu, e)
                if N:
                    Ereq = mu - 1 - e
                    print(f"a={a} B={B} gJ={gJ} mu={mu} e={e} classes={N} "
                          f"E_req={Ereq} E_max={(e-1)*gJ} fits={0 <= Ereq <= (e-1)*gJ}")

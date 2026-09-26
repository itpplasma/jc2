"""Deck group of the BGV/Danielewski control A2 -> Y_(l+1), l=1,2 (w10r1 checkpoint (a)).
Field extension C(s,t)=C(P,k) over C(P,V), V=f(k) (danielewski-general s.4).  A deck map is
k -> g(k) with f(g(k)) = f(k); f polynomial, so g is affine (total ramification at infinity).
Oracle A (algebra): solve f(al*k+be) = f(k) coefficientwise for (al,be) exactly (Groebner).
Oracle B (Riemann existence, independent): enumerate all branch-cycle pairs (a,b) of (l+1)-cycles in
S_(2l+1) with a*b a (2l+1)-cycle (genus-0 polynomial data); compute the centralizer of <a,b>."""
import itertools, sys
import sympy as sp

ok = True
k, x, al, be = sp.symbols('k x al be')
for l in (1, 2):
    u = sp.symbols('u')
    Fu = sp.integrate(x**l*(x-1)**l, (x, 0, u))
    G = sp.cancel(Fu/u**(l+1))
    r = sp.roots(sp.Poly(G, u))
    r0 = list(r.keys())[0]
    b = sp.nsimplify(1/r0) if l == 1 else 1/r0
    f = sp.integrate((x*(x-b))**l, (x, 0, k))
    eqs = sp.Poly(sp.expand(f.subs(k, al*k+be) - f), k).all_coeffs()
    eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
    sols = sp.solve(eqs, [al, be], dict=True)
    sols = [s for s in sols if sp.simplify(s[al]) != 0]
    print(f"l={l}: b={sp.simplify(b)}; affine solutions (al,be) of f(al k+be)=f(k): {sols}")
    if not (len(sols) == 1 and sp.simplify(sols[0][al]-1) == 0 and sp.simplify(sols[0][be]) == 0):
        ok = False
    # Oracle B
    n = 2*l+1
    def comp(p, q):  # (p*q)(i) = p(q(i))
        return tuple(p[q[i]] for i in range(n))
    def ctype(p):
        seen, t = set(), []
        for i in range(n):
            if i in seen: continue
            j, c = i, 0
            while j not in seen:
                seen.add(j); j = p[j]; c += 1
            t.append(c)
        return sorted(t)
    perms = list(itertools.permutations(range(n)))
    cyc = [p for p in perms if ctype(p) == sorted([l+1]+[1]*l)]
    maxcent = 0; npairs = 0
    for a in cyc:
        for bb in cyc:
            if ctype(comp(a, bb)) != [n]:
                continue
            npairs += 1
            cent = [c for c in perms if comp(c, a) == comp(a, c) and comp(c, bb) == comp(bb, c)]
            maxcent = max(maxcent, len(cent))
    print(f"l={l}: {npairs} branch pairs in S_{n}; max |centralizer of <a,b>| = {maxcent}")
    if npairs == 0 or maxcent != 1:
        ok = False
print("ALL PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)

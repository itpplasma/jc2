"""Independent reviewer oracle (Fox calculus + brute-force permutation reps, no GAP).
Knot group of y^a = x^b: <x_1..x_a | x_k^-1 beta(x_k)>, beta = (s_1...s_{a-1})^b acting on
the free group (own implementation). For each hom rho with rho(x_1) = fixed m-cycle c (all
x_k are conjugate meridians, so each rho(x_k) is an m-cycle; transitivity is automatic),
build the cellular chain complex of the m-sheeted cover of the presentation complex,
add the 2-cell lifting x_1^m (the one meridian cycle), and read H_1 of the branched cover:
coker(d2) = H_1 + Z^(m-1).  Usage: python3 oracle_fox.py a b m [cyclic]"""
import sys, itertools
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import invariant_factors

def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return out
def inv(w): return [-g for g in reversed(w)]
def subst(w, imgs):  # imgs[j] = word for generator j+1
    out = []
    for g in w: out += imgs[g-1] if g > 0 else inv(imgs[-g-1])
    return red(out)
def artin(a, b):
    imgs = [[j] for j in range(1, a+1)]
    for _ in range(b):
        for i in range(1, a):
            s = [[j] for j in range(1, a+1)]
            s[i-1] = [i, i+1, -i]; s[i] = [i]
            imgs = [subst(w, s) for w in imgs]   # imgs := imgs o sigma_i (substitution)
    return imgs
def act(p, perms, w):  # right action, word read left to right
    for g in w:
        if g > 0: p = perms[g-1][p]
        else:
            q = perms[-g-1]; p = q.index(p)
    return p
def cycles_m(m):
    for rest in itertools.permutations(range(1, m)):
        c = (0,) + rest; p = [0]*m
        for i in range(m): p[c[i]] = c[(i+1) % m]
        yield tuple(p)
def lift_row(w, s, perms, a, m):
    row = [0]*(a*m); p = s
    for g in w:
        if g > 0: row[(g-1)*m + p] += 1; p = perms[g-1][p]
        else:
            q = perms[-g-1]; p = q.index(p); row[(-g-1)*m + p] -= 1
    assert p == s
    return row
def h1(a, m, rels, perms):
    rows = [lift_row(r, s, perms, a, m) for r in rels for s in range(m)]
    rows.append(lift_row([1]*m, 0, perms, a, m))
    M = Matrix(rows)
    rk = M.rank(); inv_f = [int(abs(x)) for x in invariant_factors(M, domain=ZZ) if x != 0]
    free = a*m - rk - (m-1)
    return tuple(sorted([0]*free + [x for x in inv_f if x > 1]))
def main():
    a, b, m = map(int, sys.argv[1:4]); cyc_only = len(sys.argv) > 4
    imgs = artin(a, b); rels = [red([-(k+1)] + imgs[k]) for k in range(a)]
    c = tuple((i+1) % m for i in range(m)); res = {}
    cands = [c] if cyc_only else list(cycles_m(m))
    for tup in itertools.product(cands, repeat=a-1):
        perms = [c] + list(tup)
        if all(act(s, perms, r) == s for r in rels for s in range(m)):
            G = set(); frontier = [tuple(range(m))]   # image order (to label actions)
            while frontier:
                g = frontier.pop()
                if g in G: continue
                G.add(g); frontier += [tuple(p[g[i]] for i in range(m)) for p in perms]
            key = (len(G), h1(a, m, rels, perms)); res[key] = res.get(key, 0) + 1
    print(f"FOX a={a} b={b} m={m} {'cyclic' if cyc_only else 'all'}: " +
          "; ".join(f"|img|={k[0]} H1={list(k[1])} x{v}" for k, v in sorted(res.items())))
main()

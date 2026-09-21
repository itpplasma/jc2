#!/usr/bin/env python3
"""Abstract boundary-tree scan for the cycle-linking bridge (evidence only).

Enumerates SNC boundary trees E of completions S of A2 obtained from P2 by
<= N point blowups over the line at infinity (all such trees, up to
isomorphism fixing the strict transform Lt of the source line), together with
  weights w_i = E_i^2, K_S coefficients k_i (K_S = sum k_i E_i), and L^tot
  multiplicities m_i.
For every choice of two distinct exceptional leaves Z_1, Z_2 (the dicritical
strict transforms of the missing primes over C_1, C_2, d_Z = 0, a_Z = 1 + k_Z)
and every horizontal set H (components mapping onto the target line at
infinity) the pole-order vector d is solved from the NUMERICAL constraints of a
Keller map (ramification divisor R = K_S + 3 phi^*L supported on E):
  horizontal i:  r_i = d_i - 1  =>  d_i = (-1 - k_i)/2,   (Qd)_i = delta_i >= 1
  contracted i:  (Qd)_i = 0,  d_i >= 0 (0 = contracted to a finite point),  r_i = k_i + 3 d_i >= 1
  leaves Z_j:    d = 0,  a_Z = 1 + k_Z >= 1,  (Qd)_Z = n_j >= 1 (deg C_j)
  mu = d^T Q d > 1,  ledger a_{Z_1} + a_{Z_2} = mu - 1  (exactly two primes).
For each admissible datum the linking form nu^T Q^{-1} nu' is scanned over
small incidence vectors nu(Gamma), nu(Gamma') obeying Theorem S bookkeeping
(d^T nu = d_Gamma n_1, nu on Z_2 = eps_1 + eps_2, etc.) to record whether the
values 1 (X-failure) and 2 (X) are both numerically admissible.
NOT modelled: which contracted components map to the common point at infinity
of D, Chau's common-slope condition, the actual Puiseux data of Gamma. This is
a degrees-of-freedom exhibit, not a proof of anything.
"""
import sys, itertools
from fractions import Fraction
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6
NU_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3

def blowups(tree):
    verts, edges = tree
    out = []
    for i in range(len(verts)):
        w, k, m = verts[i]
        nv = list(verts); nv[i] = (w - 1, k, m); nv.append((-1, k + 1, m))
        out.append((tuple(nv), tuple(sorted(edges + ((i, len(verts)),)))))
    for (i, j) in edges:
        wi, ki, mi = verts[i]; wj, kj, mj = verts[j]
        nv = list(verts); nv[i] = (wi - 1, ki, mi); nv[j] = (wj - 1, kj, mj)
        nv.append((-1, ki + kj + 1, mi + mj))
        ne = [e for e in edges if e != (i, j)] + [(i, len(verts)), (j, len(verts))]
        out.append((tuple(nv), tuple(sorted(ne))))
    return out

def canon(tree):
    verts, edges = tree
    adj = {i: [] for i in range(len(verts))}
    for i, j in edges: adj[i].append(j); adj[j].append(i)
    def rec(v, parent):
        return (verts[v], tuple(sorted(rec(u, v) for u in adj[v] if u != parent)))
    return rec(0, -1)

root = (((1, -3, 1),), ())

def validate_automorphism():
    # (x, y + x^2): blow up (0:1:0) on Lt, then the crossing Lt n E_1, then a
    # smooth point of E_2.  Tree Lt - E_2 - E_1, E_3 on E_2; E_3 horizontal.
    t = root
    t = blowups(t)[0]                      # smooth point of Lt -> E_1
    t = [b for b in blowups(t) if len(b[1]) == 2 and (0, 2) in b[1] and (1, 2) in b[1]][0]  # crossing Lt n E_1 -> E_2
    t = [b for b in blowups(t) if (2, 3) in b[1] and len(b[1]) == 3][0]   # smooth point of E_2 -> E_3
    verts, edges = t
    assert [v[0] for v in verts] == [-1, -2, -2, -1] and [v[1] for v in verts] == [-3, -2, -4, -3], t
    Q = Qmat(t)
    d3 = (-1 - verts[3][1]) // 2
    d0, d1, d2 = sp.symbols('d0 d1 d2')
    sol = sp.solve([Q[0][0]*d0 + d2, Q[1][1]*d1 + d2, Q[2][2]*d2 + d0 + d1 + d3], [d0, d1, d2])
    d = [sol[d0], sol[d1], sol[d2], d3]
    Qd = [sum(Q[i][j]*d[j] for j in range(4)) for i in range(4)]
    mu = sum(d[i]*Qd[i] for i in range(4))
    r = [verts[i][1] + 3*d[i] for i in range(4)]
    print('validation (x, y+x^2): d =', d, ' Qd =', Qd, ' mu =', mu, ' r =', r)
    assert d == [2, 1, 2, 1] and mu == 1 and r == [3, 1, 2, 0], (d, mu, r)
trees = {canon(root): root}
frontier = list(trees.values())
for step in range(N):
    new = []
    for t in frontier:
        for t2 in blowups(t):
            c = canon(t2)
            if c not in trees:
                trees[c] = t2; new.append(t2)
    frontier = new
print('trees with <=', N, 'blowups:', len(trees))

def Qmat(tree):
    verts, edges = tree
    n = len(verts)
    Q = [[0] * n for _ in range(n)]
    for i in range(n): Q[i][i] = verts[i][0]
    for i, j in edges: Q[i][j] = Q[j][i] = 1
    return Q

validate_automorphism()
data = []
for tree in trees.values():
    verts, edges = tree
    n = len(verts)
    if n < 4: continue
    Q = Qmat(tree)
    deg = [0] * n
    for i, j in edges: deg[i] += 1; deg[j] += 1
    leaves = [i for i in range(1, n) if deg[i] == 1 and verts[i][1] >= 0]
    for Z1, Z2 in itertools.permutations(leaves, 2):
        rest = [i for i in range(n) if i not in (Z1, Z2)]
        cand_h = [i for i in rest if i != 0 and (-1 - verts[i][1]) % 2 == 0 and (-1 - verts[i][1]) // 2 >= 1]
        for hsize in range(1, len(cand_h) + 1):
            for H in itertools.combinations(cand_h, hsize):
                contracted = [i for i in rest if i not in H]
                d = [None] * n
                for z in (Z1, Z2): d[z] = 0
                for i in H: d[i] = (-1 - verts[i][1]) // 2
                syms = sp.symbols('d0:%d' % n)
                eqs = []
                for i in contracted:
                    eqs.append(sum((Q[i][j] * (syms[j] if d[j] is None else d[j])) for j in range(n)))
                unknown = [syms[i] for i in contracted]
                sol = sp.linsolve(eqs, unknown) if unknown else {()}
                if not sol or sol == sp.EmptySet: continue
                sol = list(sol)[0]
                if any(s.free_symbols for s in sol): continue  # underdetermined: skip
                ok = True
                for i, s in zip(contracted, sol):
                    if not s.is_integer or s < 0 or verts[i][1] + 3 * s < 1: ok = False; break
                    d[i] = int(s)
                if not ok: continue
                Qd = [sum(Q[i][j] * d[j] for j in range(n)) for i in range(n)]
                if any(Qd[i] < 1 for i in H): continue
                if Qd[Z1] < 1 or Qd[Z2] < 1: continue
                mu = sum(d[i] * Qd[i] for i in range(n))
                a1, a2 = 1 + verts[Z1][1], 1 + verts[Z2][1]
                if mu <= 1 or a1 + a2 != mu - 1: continue
                data.append((mu, tree, Z1, Z2, tuple(H), tuple(d), Qd, a1, a2))
print('admissible (tree, d) data with two dicritical leaves:', len(data))
data.sort(key=lambda r: (r[0], len(r[1][0])))
def show(r):
    mu, tree, Z1, Z2, H, d, Qd, a1, a2 = r
    verts, edges = tree
    return (f'mu={mu} n={len(verts)} w={[v[0] for v in verts]} k={[v[1] for v in verts]} edges={list(edges)} '
            f'Z1={Z1}(a={a1},n_1={Qd[Z1]}) Z2={Z2}(a={a2},n_2={Qd[Z2]}) H={list(H)} d={list(d)}')
for r in data[:8]:
    print(show(r))

# linking-form scan on the smallest data
def link_scan(r):
    mu, tree, Z1, Z2, H, d, Qd, a1, a2 = r
    verts, edges = tree; n = len(verts)
    Q = sp.Matrix(Qmat(tree)); Qi = Q.inv()
    assert abs(Q.det()) == 1
    n1, n2 = Qd[Z1], Qd[Z2]
    infinity = [i for i in range(n) if i not in (Z1, Z2)]
    found = {}
    # Gamma (over C_1): places on Z_2 (0,1,2) and on E_infinity; X-failure needs a2 == 1
    cases_G = []
    for e1 in (0, 1):
        for e2 in (0, 1):
            dG = 1 + e1 * a2
            p2 = dG - e2 * a2
            if p2 in (0, 1): cases_G.append((e1 + e2, dG, p2))
    cases_Gp = []
    for e1 in (0, 1):
        for e2 in (0, 1):
            dGp = 1 + e1 * a1
            p2 = dGp - e2 * a1
            if p2 in (0, 1): cases_Gp.append((e1 + e2, dGp, p2))
    rng = range(NU_MAX + 1)
    for (nz2, dG, p2G) in cases_G:
        for (nz1, dGp, p2Gp) in cases_Gp:
            target = 1 + (p2G and p2Gp)
            if p2G != p2Gp: continue  # both must agree on whether p_2 in Gamma n Gamma' (p_2 is a source point of both fibres)
            for nuG_inf in itertools.product(rng, repeat=len(infinity)):
                nu = [0] * n; nu[Z2] = nz2
                for i, v in zip(infinity, nuG_inf): nu[i] = v
                if sum(d[i] * nu[i] for i in range(n)) != dG * n1: continue
                for nuGp_inf in itertools.product(rng, repeat=len(infinity)):
                    nup = [0] * n; nup[Z1] = nz1
                    for i, v in zip(infinity, nuGp_inf): nup[i] = v
                    if sum(d[i] * nup[i] for i in range(n)) != dGp * n2: continue
                    lk = (sp.Matrix(nu).T * Qi * sp.Matrix(nup))[0]
                    if lk == target:
                        found.setdefault(target, (nu, nup, dG, dGp)); break
                if target in found: break
            if target in found: break
    return found

for r in data[:4]:
    f = link_scan(r)
    print('link scan:', show(r))
    for tgt, (nu, nup, dG, dGp) in sorted(f.items()):
        print(f'   lk = {tgt} realized: nu(Gamma)={nu} (d_Gamma={dG}), nu(Gamma\')={nup} (d_Gamma\'={dGp})')
    if not f: print('   no small nu pair realizes either value (NU_MAX =', NU_MAX, ')')

"""Independent oracle (reviewer-written): H_1 of the filled end Sigma for an
N=1 end constellation, by Fox calculus on the Seifert presentation of the
exterior of h regular fibres in S^3 = M(0; (r,b1), (s,b2)), s*b1 + r*b2 = 1.
Generators x, y, c_1..c_h, f.  Relators: [f,g], x^r f^b1, y^s f^b2, x y c_1..c_h.
Meridian of K_j is c_j (section boundary).  rho(f) = 1.  Sheets act on the
right: sheet i --g--> P[g][i].  Fillings: for each <c_j>-cycle of length l,
the lift of c_j^l.  Missing knots (cores over cycles of length >= 2) are
homologous to the f-lift at a sheet of that cycle.  Also recomputes the
constellation conditions with its own code (no reuse of the author's)."""
import sys
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def from_cycles(D, cycles):
    p = list(range(D))
    for c in cycles:
        for k in range(len(c)):
            p[c[k]] = c[(k + 1) % len(c)]
    return p

def cyc(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            c, j = [], i
            while j not in seen:
                seen.add(j); c.append(j); j = p[j]
            out.append(c)
    return out

def invariants(rows, ncols):
    M = Matrix(rows) if rows else Matrix.zeros(1, ncols)
    S = smith_normal_form(M, domain=ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape))]
    rank_def = ncols - sum(1 for v in d if v != 0)
    return [v for v in d if v not in (0, 1)], rank_def

def run(r, s, D, xc, yc, acs, b1=1, b2=-1):
    assert s * b1 + r * b2 == 1
    h = len(acs)
    P = {'x': from_cycles(D, xc), 'y': from_cycles(D, yc), 'f': list(range(D))}
    for j, a in enumerate(acs):
        P['c%d' % j] = from_cycles(D, a)
    gens = list(P)
    col = {(g, i): k for k, (g, i) in enumerate((g, i) for g in gens for i in range(D))}
    n = len(col)
    def lift(word, i):  # word: list of (gen, +-1); returns chain vector, end sheet
        v = [0] * n
        for g, e in word:
            if e == 1:
                v[col[(g, i)]] += 1; i = P[g][i]
            else:
                j = P[g].index(i); v[col[(g, j)]] -= 1; i = j
        return v, i
    comm = lambda g: [('f', 1), (g, 1), ('f', -1), (g, -1)]
    rels = [comm(g) for g in gens if g != 'f']
    rels.append([('x', 1)] * r + [('f', 1 if b1 > 0 else -1)] * abs(b1))
    rels.append([('y', 1)] * s + [('f', 1 if b2 > 0 else -1)] * abs(b2))
    rels.append([('x', 1), ('y', 1)] + [('c%d' % j, 1) for j in range(h)])
    rows = []
    for w in rels:
        for i in range(D):
            v, e = lift(w, i); assert e == i, "relator does not lift to a loop"
            rows.append(v)
    # spanning tree edges (BFS) set to zero -> coker = H_1
    seen, fr = {0}, [0]
    while fr:
        i = fr.pop()
        for g in gens:
            j = P[g][i]
            if j not in seen:
                seen.add(j); fr.append(j)
                t = [0] * n; t[col[(g, i)]] = 1; rows.append(t)
    assert len(seen) == D, "not transitive"
    missing = []
    for j in range(h):
        for c in cyc(P['c%d' % j]):
            v, e = lift([('c%d' % j, 1)] * len(c), c[0]); assert e == c[0]
            rows.append(v)
            if len(c) >= 2:
                missing.append(lift([('f', 1)], c[0])[0])
    tors, free = invariants(rows, n)
    tors2, free2 = invariants(rows + missing, n)
    # constellation data, own code
    X, Y = P['x'], P['y']; A = [P['c%d' % j] for j in range(h)]
    prod = list(range(D))
    for p in [X, Y] + A:
        prod = [p[k] for k in prod]
    rh = sum(D - len(cyc(p)) for p in [X, Y] + A)
    cones = [r // len(c) for c in cyc(X) if len(c) < r] + [s // len(c) for c in cyc(Y) if len(c) < s]
    supp = sum(len(c) for p in A for c in cyc(p) if len(c) > 1)
    print(f"(r,s)=({r},{s}) D={D} h={h}: prod=id {prod == list(range(D))}, "
          f"x^r=1 {all(r % len(c) == 0 for c in cyc(X))}, y^s=1 {all(s % len(c) == 0 for c in cyc(Y))}, "
          f"RH {rh} vs {2*D-2}, cones {cones}, supp {supp}<= {D-1}")
    print(f"   H_1(Sigma): b_1={free}, torsion {tors};  mod missing knots: b_1={free2}, torsion {tors2}")

if __name__ == "__main__":
    # sanity: double cover of S^3 over trefoil (fibre of S^3 over S^2(2,3)) = L(3,1)
    run(2, 3, 2, [[0, 1]], [], [[[0, 1]]])
    run(3, 4, 10, [[0, 7, 2], [1, 8, 3], [4, 5, 6]], [[0, 1, 6, 5], [2, 3, 8, 9], [4, 7]],
        [[[0, 4]], [[1, 2, 9], [3, 7, 6]]])
    run(2, 3, 12, [[0, 8], [1, 2], [3, 11], [4, 9], [5, 6], [7, 10]],
        [[0, 7, 4], [1, 11, 9], [2, 10, 8], [3, 5, 6]],
        [[[0, 9, 3, 5, 11, 2]], [[1, 4, 10]], [[7, 8]]])
    # alternative presentation (other beta solution) as a presentation-independence check
    run(3, 4, 10, [[0, 7, 2], [1, 8, 3], [4, 5, 6]], [[0, 1, 6, 5], [2, 3, 8, 9], [4, 7]],
        [[[0, 4]], [[1, 2, 9], [3, 7, 6]]], b1=-2, b2=3)

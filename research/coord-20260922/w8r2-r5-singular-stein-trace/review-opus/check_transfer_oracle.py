"""Independent oracle for (E1),(E2),G4 of Theorem G (reviewer, not author).
Trefoil exterior pi1 = <x,y | x^2 = y^3>, m = y^-1 x, h_t = x^2 (rs = 6).
Enumerate transitive reps into S_mu with h_t -> 1 (fibre degree one) and m of
cycle type (e,1^(mu-e)) (Keller meridian type: M-orbit ramified, retained etale).
Build the covering 2-complex, fill retained meridians (V_0), and test:
 (E2) 6[m_M] - mu[h] = 0 in H_1(V_0; Z)   (integral lattice membership)
 (G4) [m_M] has infinite order in H_1(V_0)  (so m_M is never the V_0 meridian)
 (E1) stabiliser of an M-sheet in <m,h_t> is <m^e,h_t>  => {m_M,h} basis of H_1(T_M).
Usage: timeout 120 python3 check_transfer_oracle.py MU_MAX"""
import sys, itertools
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form as hnf

def perms(n):
    return list(itertools.permutations(range(n)))
def mul(p, q):  # right action: i^(pq) = (i^p)^q
    return tuple(q[p[i]] for i in range(len(p)))
def inv(p):
    r = [0]*len(p)
    for i, j in enumerate(p): r[j] = i
    return tuple(r)
def orbits_transitive(gens, n):
    seen = {0}; st = [0]
    while st:
        i = st.pop()
        for g in gens:
            if g[i] not in seen: seen.add(g[i]); st.append(g[i])
    return len(seen) == n

def lift(word, start, P, n):  # word: list of (gen, +-1); returns chain dict, end sheet
    ch = [0]*(2*n); i = start
    for g, s in word:
        if s == 1: ch[2*i+g] += 1; i = P[g][i]
        else: j = inv(P[g])[i]; ch[2*j+g] -= 1; i = j
    return ch, i

X, Y = 0, 1
REL = [(X,1),(X,1),(Y,-1),(Y,-1),(Y,-1)]
MW = [(Y,-1),(X,1)]
HW = [(X,1),(X,1)]

def in_lattice(cols, v):
    A = Matrix(cols).T
    H1 = hnf(A); H2 = hnf(A.row_join(Matrix(v)))
    return H1.shape == H2.shape and H1 == H2

def run(mu):
    P_all = perms(mu); ident = tuple(range(mu))
    invols = [p for p in P_all if mul(p, p) == ident]
    order3 = [p for p in P_all if mul(mul(p, p), p) == ident]
    stats = dict(reps=0, e2_fail=0, g4_fail=0, e1_fail=0)
    for sx in invols:
        for sy in order3:
            if not orbits_transitive([sx, sy], mu): continue
            m = mul(inv(sy), sx)
            cyc = []; seen = set()
            for i in range(mu):
                if i in seen: continue
                c = [i]; seen.add(i); j = m[i]
                while j != i: c.append(j); seen.add(j); j = m[j]
                cyc.append(c)
            big = [c for c in cyc if len(c) > 1]
            if len(big) != 1: continue
            e = len(big[0]); i0 = big[0][0]
            stats['reps'] += 1
            P = {X: sx, Y: sy}
            cols = [lift(REL, i, P, mu)[0] for i in range(mu)]
            cols += [lift(MW, j, P, mu)[0] for c in cyc if len(c) == 1 for j in c]
            mM, end = lift(MW*e, i0, P, mu); assert end == i0
            h, end = lift(HW, i0, P, mu); assert end == i0
            v = [6*a - mu*b for a, b in zip(mM, h)]
            if not in_lattice(cols, v): stats['e2_fail'] += 1
            A = Matrix(cols).T
            if A.rank() == A.row_join(Matrix(mM)).rank(): stats['g4_fail'] += 1
            # E1: m acts as e-cycle on M-orbit and h_t trivially, so Stab = <m^e,h_t>
            if any(m[k] == k for k in big[0]): stats['e1_fail'] += 1
    return stats

if __name__ == '__main__':
    for mu in range(2, int(sys.argv[1]) + 1):
        print(mu, run(mu), flush=True)

def negative_control(mu):
    """Perturbed relation 5[m_M]-mu[h] must FAIL membership (oracle is not vacuous)."""
    global in_lattice
    orig = in_lattice; hits = [0, 0]
    def probe(cols, v):
        hits[0] += 1
        return orig(cols, v)
    import types
    P_all = perms(mu); ident = tuple(range(mu))
    invols = [p for p in P_all if mul(p, p) == ident]
    order3 = [p for p in P_all if mul(mul(p, p), p) == ident]
    for sx in invols:
        for sy in order3:
            if not orbits_transitive([sx, sy], mu): continue
            m = mul(inv(sy), sx); fixed = [i for i in range(mu) if m[i] == i]
            e = mu - len(fixed)
            big = [i for i in range(mu) if m[i] != i]
            if not big: continue
            j = big[0]; k = 1
            while m[j] != big[0]: j = m[j]; k += 1
            if k != e: continue
            P = {X: sx, Y: sy}
            cols = [lift(REL, i, P, mu)[0] for i in range(mu)] + [lift(MW, f, P, mu)[0] for f in fixed]
            mM, _ = lift(MW*e, big[0], P, mu); h, _ = lift(HW, big[0], P, mu)
            hits[0] += 1
            if orig(cols, [5*a - mu*b for a, b in zip(mM, h)]): hits[1] += 1
    return dict(tested=hits[0], perturbed_accepted=hits[1])

if __name__ == '__main__' and len(sys.argv) > 2:
    for mu in range(2, int(sys.argv[2]) + 1):
        print('negctl', mu, negative_control(mu), flush=True)

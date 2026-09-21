#!/usr/bin/env python3
"""q=1 torsor model: Diophantine/intersection system on F~ = Bl(F_m) for the
one-bad equality sector (mu = 2e, one missing prime M of index e and residue
degree 1, Y = F_m \\ S, S ~ S_inf + k f, S^2 = 2k-m = e+1, M = f_inf \\ S).

Unknowns: n0 (fibre degree of a generic target line pulled back), base-point
tree p_1..p_t on S (with proximity), multiplicities mu_i, e, D_C = deg C.
Constraints (all derived in 02-result.md, Part B):
 E1  n0^2 (e+1) - sum mu_i^2 = 2e                 ((Pi*L)^2 = deg Pi)
 E2  n0 (e+1) - sum s_i mu_i = 0                  (S~ contracted, Keller leading forms)
 E3  n0 - sum phi_i mu_i = D_C >= 2e-1            (Pi*L . f~_inf = deg C, residue degree 1)
 E4  d_i := mu_i - sum_{j>i prox} mu_j >= 0       (nef)
 E5  c_i := n0 s_i - mu_i + sum_{i prox i'} c_i' >= 1   (every E_i maps into L_inf)
 E6  r_i := (e-1) phi_i + (3 n0 - 2) s_i + 1 - 3 mu_i + sum_{i prox i'} r_i' >= 0,
     r_i >= 1 if d_i = 0, and c_i = r_i + 1 if d_i > 0   (ramification divisor)
 E7  sum_i c_i d_i = 2e                            (degree of Pi over L_inf)
 PROX mu_i >= sum_{j prox i} mu_j.
Trees: p_1 on S (s_1=1); phi_1 = 1 iff p_1 = s_inf.  Each later point lies on
the last exceptional curve of its parent and optionally on one earlier
exceptional curve (satellite), encoded by proximity sets.
"""
import itertools, sys

def trees(t):
    """enumerate proximity structures: prox[j] = set of i<j with p_j on E_i.
    p_j's parent is prox-maximal; satellite adds one more earlier index that
    is a proximity ancestor chain member.  We enumerate all subsets of size
    1 or 2 subject to: parent = max(prox[j]); if satellite i2 in prox[j] then
    i2 in prox[parent] (E_i2 passes through p_parent's neighbourhood chain)."""
    if t == 1:
        yield [set()]
        return
    for sub in trees(t - 1):
        j = t - 1
        for parent in range(j):
            yield sub + [{parent}]
            for i2 in sub[parent]:
                yield sub + [{parent, i2}]

def solve(e, tmax, n0max):
    sols = []
    for t in range(1, tmax + 1):
        for prox in trees(t):
            # s_i, phi_i assignments: s_1=1; s_j=1 allowed only if s_parent=1 and unique per E_parent
            # phi_1 in {0,1}; phi_j = 1 only if phi_parent = 1 (f_inf smooth), unique per parent,
            # and s_j = phi_j = 1 impossible for j>1 (S, f_inf separated after the first blowup)
            def assigns(kind_root):
                for vec in itertools.product([0, 1], repeat=t - 1):
                    v = [kind_root] + list(vec)
                    ok = True
                    for j in range(1, t):
                        if v[j] == 1:
                            par = max(prox[j])
                            if v[par] != 1 or len(prox[j]) != 1:
                                ok = False; break
                            # unique per parent
                            if any(v[jj] == 1 and max(prox[jj]) == par and jj != j for jj in range(1, t)):
                                ok = False; break
                    if ok:
                        yield v
            for s in assigns(1):
                for phi in list(assigns(1)) + list(assigns(0)):
                    if any(s[j] == 1 and phi[j] == 1 for j in range(1, t)):
                        continue
                    for n0 in range(1, n0max + 1):
                        for mu in itertools.product(range(0, n0 + 1), repeat=t):
                            if any(mu[i] < sum(mu[j] for j in range(t) if i in prox[j]) for i in range(t)):
                                continue
                            if n0 * n0 * (e + 1) - sum(m * m for m in mu) != 2 * e:
                                continue
                            if n0 * (e + 1) - sum(s[i] * mu[i] for i in range(t)) != 0:
                                continue
                            DC = n0 - sum(phi[i] * mu[i] for i in range(t))
                            if DC < 2 * e - 1:
                                continue
                            d = [mu[i] - sum(mu[j] for j in range(t) if i in prox[j]) for i in range(t)]
                            if min(d) < 0:
                                continue
                            c = [0] * t; r = [0] * t; ok = True
                            for i in range(t):
                                c[i] = n0 * s[i] - mu[i] + sum(c[ip] for ip in prox[i])
                                r[i] = (e - 1) * phi[i] + (3 * n0 - 2) * s[i] + 1 - 3 * mu[i] + sum(r[ip] for ip in prox[i])
                                if c[i] < 1 or r[i] < 0: ok = False; break
                                if d[i] == 0 and r[i] < 1: ok = False; break
                                if d[i] > 0 and c[i] != r[i] + 1: ok = False; break
                            if not ok:
                                continue
                            if sum(c[i] * d[i] for i in range(t)) != 2 * e:
                                continue
                            sols.append(dict(e=e, t=t, prox=[sorted(p) for p in prox], s=s, phi=phi,
                                             n0=n0, mu=list(mu), DC=DC, d=d, c=c, r=r))
    return sols

if __name__ == '__main__':
    tmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    n0max = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    for e in (2, 3, 4, 5):
        S = solve(e, tmax, n0max)
        print(f"e={e}: {len(S)} solutions with t<={tmax}, n0<={n0max}")
        for sol in S[:12]:
            print("  ", sol)

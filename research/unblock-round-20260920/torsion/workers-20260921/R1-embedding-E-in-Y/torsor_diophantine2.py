#!/usr/bin/env python3
"""Same system as torsor_diophantine.py, pruned: for each tree and (s,phi) the
vector mu must satisfy E1 (sum of squares) and E2 (weighted sum) exactly, so we
enumerate mu recursively with residual bounds.  Also reports the weakest
sub-system that is already infeasible (diagnostic), and a RELAXED run without
the two Keller-specific constraints (E2 and the r/c coupling) to show where
the contradiction comes from."""
import itertools, sys
from torsor_diophantine import trees

def mu_vectors(t, n0, sumsq, wsum, s, prox):
    # recursive enumeration of mu_1..mu_t in [0,n0] with sum mu^2 = sumsq, sum s_i mu_i = wsum
    out = []
    def rec(i, vec, ss, ws):
        if i == t:
            if ss == sumsq and ws == wsum:
                out.append(list(vec))
            return
        for m in range(0, n0 + 1):
            if ss + m * m > sumsq: break
            if ws + s[i] * m > wsum: break
            # PROX: mu_i >= sum over children already fixed? children come later; check parent bound instead:
            # for each earlier i' in prox[i], the children sum bound is checked at the end
            vec.append(m); rec(i + 1, vec, ss + m * m, ws + s[i] * m); vec.pop()
    rec(0, [], 0, 0)
    return [v for v in out if all(v[i] >= sum(v[j] for j in range(t) if i in prox[j]) for i in range(t))]

def assigns(t, prox, root):
    for vec in itertools.product([0, 1], repeat=t - 1):
        v = [root] + list(vec); ok = True
        for j in range(1, t):
            if v[j] == 1:
                par = max(prox[j])
                if v[par] != 1 or len(prox[j]) != 1: ok = False; break
                if any(v[jj] == 1 and max(prox[jj]) == par and jj != j for jj in range(1, t)): ok = False; break
        if ok: yield v

def run(e, tmax, n0max, keller=True):
    sols = []; near = 0
    for t in range(1, tmax + 1):
        for prox in trees(t):
            for s in assigns(t, prox, 1):
                for phi in list(assigns(t, prox, 1)) + list(assigns(t, prox, 0)):
                    if any(s[j] == 1 and phi[j] == 1 for j in range(1, t)): continue
                    for n0 in range(1, n0max + 1):
                        sumsq = n0 * n0 * (e + 1) - 2 * e
                        if keller:
                            vecs = mu_vectors(t, n0, sumsq, n0 * (e + 1), s, prox)
                        else:
                            vecs = [v for w in range(0, n0 * (e + 1) + 1) for v in mu_vectors(t, n0, sumsq, w, s, prox)]
                        for mu in vecs:
                            DC = n0 - sum(phi[i] * mu[i] for i in range(t))
                            if DC < 2 * e - 1: continue
                            d = [mu[i] - sum(mu[j] for j in range(t) if i in prox[j]) for i in range(t)]
                            c = [0] * t; r = [0] * t; ok = True
                            for i in range(t):
                                c[i] = n0 * s[i] - mu[i] + sum(c[ip] for ip in prox[i])
                                r[i] = (e - 1) * phi[i] + (3 * n0 - 2) * s[i] + 1 - 3 * mu[i] + sum(r[ip] for ip in prox[i])
                                if c[i] < 1: ok = False; break
                                if keller:
                                    if r[i] < 0 or (d[i] == 0 and r[i] < 1) or (d[i] > 0 and c[i] != r[i] + 1): ok = False; break
                            if not ok: continue
                            near += 1
                            if sum(c[i] * d[i] for i in range(t)) != 2 * e: continue
                            sols.append(dict(e=e, t=t, prox=[sorted(p) for p in prox], s=s, phi=phi, n0=n0, mu=mu, DC=DC, d=d, c=c, r=r))
    return sols, near

if __name__ == '__main__':
    tmax = int(sys.argv[1]); n0max = int(sys.argv[2]); keller = (sys.argv[3] != 'relaxed') if len(sys.argv) > 3 else True
    for e in (2, 3, 4, 5, 6):
        S, near = run(e, tmax, n0max, keller)
        print(f"e={e} keller={keller}: {len(S)} solutions, {near} vectors passing E1-E6 before E7; t<={tmax}, n0<={n0max}")
        for sol in S[:6]: print("  ", sol)

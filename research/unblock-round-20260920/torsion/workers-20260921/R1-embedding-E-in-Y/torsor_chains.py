#!/usr/bin/env python3
"""Structured search of the q=1 torsor system (02-result.md Part B) over
satellite-free base-point trees: each root p on S carries an S~-chain
p=p0 <- p1 <- ... (all on the proper transform of S, s=1) and any chain point
may carry free side branches (points on the last exceptional curve only,
s=phi=0), of length <= LMAX.  At most one root is s_inf (phi=1 on its chain
start; an f~_inf-chain hangs off it: points on f~_inf, phi=1).  Leaves are
automatically horizontal (d = mu > 0).

Invariants per point i (derived in 02-result.md Part B):
  rho_i = 1 - 2 s_i + (e-1) phi_i + sum_{i' in prox(i)} rho_i'    (order of dx^dy)
  c_i   = n0 s_i - mu_i + sum_{prox} c_i'                           (coeff in Pi*L_inf) >= 1
  d_i   = mu_i - sum_{children} mu                                  (degree over L_inf) >= 0
  horizontal (d_i>0): rho_i odd <= -3 and c_i = (-rho_i-1)/2
  contracted (d_i=0): 3 c_i + rho_i >= 1
Global: E1 sum mu^2 = n0^2(e+1)-2e ; E2 sum_{s=1} mu = n0(e+1) ;
        E3 D_C = n0 - sum_{phi=1} mu >= 2e-1 ; E7 sum_hor c d = 2e.
"""
import sys, itertools
from functools import lru_cache

def branch_structures(rho_par, c_par, mu_par_avail, LMAX):
    """free branches off a point with (rho_par, c_par); yields (mu_list, sumsq, cd, ok).
    A free chain f1<-f2<-...<-fk: rho_fj = rho_par + j, c_fj = c_par - sum_{i<=j} mu_fi,
    mu nonincreasing, leaf horizontal, inner points contracted (d=0 => equal mu)."""
    out = [([], 0, 0)]
    for k in range(1, LMAX + 1):
        rho_leaf = rho_par + k
        if rho_leaf > -3 or rho_leaf % 2 == 0:
            continue
        c_leaf = (-rho_leaf - 1) // 2
        # inner points contracted with d=0 => mu_f1 = ... = mu_fk = m ; c_fj = c_par - j m
        # leaf: c_leaf = c_par - k m  => m = (c_par - c_leaf)/k ; need m>=1 integer, <= mu_par_avail
        if (c_par - c_leaf) % k:
            continue
        m = (c_par - c_leaf) // k
        if m < 1 or m > mu_par_avail:
            continue
        # inner contracted: 3 c_fj + rho_fj >= 1 for j<k
        if any(3 * (c_par - j * m) + rho_par + j < 1 for j in range(1, k)):
            continue
        out.append(([m] * k, k * m * m, c_leaf * m))
    return out

def root_structures(e, n0, is_sinf, LCH, LMAX, BR):
    """yield (sum_s_mu, sum_phi_mu, sumsq, cd, t) for one root."""
    res = set()
    rho0 = -1 + (e - 1) * (1 if is_sinf else 0)
    for L in range(1, LCH + 1):
        for mu in itertools.product(range(1, n0), repeat=L):
            if any(mu[j] < mu[j + 1] for j in range(L - 1)):
                continue
            # chain invariants
            rho = [rho0 - j for j in range(L)]          # each chain point: s=1 (phi only at root)
            c = []
            acc = 0
            for j in range(L):
                acc += n0 - mu[j]; c.append(acc)
            # side branches: choose for each chain point up to BR branches
            # enumerate branch choices per point (including none)
            choices = []
            for j in range(L):
                avail = mu[j] - (mu[j + 1] if j + 1 < L else 0)   # mu left for children
                opts = branch_structures(rho[j], c[j], avail, LMAX)
                # allow up to BR branches at this point: combine
                combos = [([], 0, 0, 0)]
                for _ in range(BR):
                    new = []
                    for (ml, sq, cd, used) in combos:
                        for (ml2, sq2, cd2) in opts:
                            if not ml2: continue
                            if used + ml2[0] > avail: continue
                            new.append((ml + ml2, sq + sq2, cd + cd2, used + ml2[0]))
                    combos += new
                choices.append(combos)
            for combo in itertools.product(*choices):
                ok = True; sumsq = sum(m * m for m in mu); cd = 0; t = L
                for j in range(L):
                    used = combo[j][3]
                    dj = mu[j] - (mu[j + 1] if j + 1 < L else 0) - used
                    if dj < 0: ok = False; break
                    if dj > 0:   # horizontal chain point
                        if rho[j] > -3 or rho[j] % 2 == 0 or c[j] != (-rho[j] - 1) // 2: ok = False; break
                        cd += c[j] * dj
                    else:
                        if 3 * c[j] + rho[j] < 1: ok = False; break
                    sumsq += combo[j][1]; cd += combo[j][2]; t += len(combo[j][0])
                if ok:
                    res.add((sum(mu), (mu[0] if is_sinf else 0), sumsq, cd, t))
    return sorted(res)

def search(e, n0max, LCH, LMAX, BR, RMAX):
    sols = []
    for n0 in range(2, n0max + 1):
        target_sq = n0 * n0 * (e + 1) - 2 * e
        target_s = n0 * (e + 1)
        R0 = root_structures(e, n0, False, LCH, LMAX, BR)
        R1 = root_structures(e, n0, True, LCH, LMAX, BR)
        # combine: optional one s_inf root + up to RMAX ordinary roots (multiset)
        for sinf in [None] + R1:
            base = [sinf] if sinf else []
            for k in range(0, RMAX + 1):
                for combo in itertools.combinations_with_replacement(R0, k):
                    allr = base + list(combo)
                    if not allr: continue
                    S = sum(r[0] for r in allr); F = sum(r[1] for r in allr)
                    SQ = sum(r[2] for r in allr); CD = sum(r[3] for r in allr)
                    if S == target_s and SQ == target_sq and CD == 2 * e and n0 - F >= 2 * e - 1:
                        sols.append(dict(e=e, n0=n0, DC=n0 - F, roots=allr))
    return sols

if __name__ == '__main__':
    n0max, LCH, LMAX, BR, RMAX = [int(a) for a in sys.argv[1:6]]
    for e in (2, 3, 4, 5):
        S = search(e, n0max, LCH, LMAX, BR, RMAX)
        print(f"e={e}: {len(S)} solutions (n0<={n0max}, chains<={LCH}, branches<={LMAX}, <= {BR} branches/point, <= {RMAX} ordinary roots)")
        for s in S[:8]:
            print("   ", s)

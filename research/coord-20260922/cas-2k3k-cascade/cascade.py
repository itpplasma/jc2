import sys, json, random
from gfp import jac, conv, sub, basis_vec, rref_solve

C_FIXED = 1  # fix kappa=1 (WLOG by rescaling B) to exclude the trivial c=0 solution

def binom_powers_top(k, p):
    # S = y^3 (y-x)^(k-3) mod p ; returns Atop (deg 2k), Btop (deg 3k) as arrays
    q = k - 3
    if q < 0:
        return None, None
    # build (y-x)^q as array of length q+1 in variable pair, homogeneous degree q
    # (y - x)^q = sum_{i=0}^q C(q,i) (-x)^i y^{q-i}  -> coeff of x^i y^{q-i}
    from math import comb
    ymx = [ (comb(q, i) * ((-1) ** i)) % p for i in range(q+1) ]
    # S = y^3 * ymx, degree k = 3+q ; multiply by x^0 y^3 means shift: S[i] (coeff x^i y^{k-i})
    # y^3 * (sum c_i x^i y^{q-i}) = sum c_i x^i y^{q-i+3} ; total degree k=q+3, y exponent q-i+3 = k-i -> consistent
    # y^3*(y-x)^q: x-exponents unchanged (0..q), y-exponents shift up by 3; total degree k=q+3,
    # so the length-(k+1) array must be zero-padded for x-exponents q+1..k
    S = ymx[:] + [0]*(k - q)
    dS = k
    # S2 = S*S (degree 2k), S3 = S*S*S (degree 3k)
    S2 = conv(S, S, p)
    S3 = conv(S2, S, p)
    return S2, S3

def run_k(k, p, seed=0, verbose=False, stop_after_round=None, forced_free=None, fill='zero',
          random_rounds=None):
    # forced_free: dict round_index(0-based) -> dict{free_col_local_index: value}, only used
    # for the FIRST linear solve encountered in that round (deterministic reconstruction mode)
    rnd_gen = random.Random(seed)
    round_idx_counter = [0]
    Atop, Btop = binom_powers_top(k, p)
    if Atop is None:
        return {'k': k, 'status': 'infeasible: p_exp=3 fixed requires k>=3'}
    dA, dB = 2*k, 3*k
    knownA = {dA: Atop}
    knownB = {dB: Btop}
    nextA, nextB = dA-1, dB-1
    prev_Lmin = dA+dB-2
    c_val = None
    report = []

    def concrete_get(deg, side):
        d = knownA if side == 'A' else knownB
        return d[deg]

    while nextA >= 0 or nextB >= 0:
        newA_deg = nextA if nextA >= 0 else None
        newB_deg = nextB if nextB >= 0 else None
        A_degs = list(knownA.keys()) + ([newA_deg] if newA_deg is not None else [])
        B_degs = list(knownB.keys()) + ([newB_deg] if newB_deg is not None else [])
        Lmin_new = min(A_degs) + min(B_degs) - 2
        Ls = list(range(prev_Lmin-1, Lmin_new-1, -1))

        Anew_vals = None; Bnew_vals = None
        both_new = (newA_deg is not None and newB_deg is not None)

        for L in Ls:
            if L < 0:
                continue
            is_last_in_round = (L == Lmin_new)
            if is_last_in_round and both_new:
                # force concretization of any side not yet touched by an earlier L this round
                if Anew_vals is None:
                    Anew_vals = [rnd_gen.randrange(1, p) for _ in range(newA_deg+1)]
                if Bnew_vals is None:
                    Bnew_vals = [rnd_gen.randrange(1, p) for _ in range(newB_deg+1)]
            fixed = [0]*(L+1)
            MA = None; MB = None
            need_A_unknown = (newA_deg is not None and Anew_vals is None)
            need_B_unknown = (newB_deg is not None and Bnew_vals is None)
            if need_A_unknown:
                MA = [[0]*(newA_deg+1) for _ in range(L+1)]
            if need_B_unknown:
                MB = [[0]*(newB_deg+1) for _ in range(L+1)]

            for d1 in A_degs:
                d2 = L+2-d1
                if d2 not in B_degs:
                    continue
                Pknown_unknown = (d1 == newA_deg and Anew_vals is None)
                Qknown_unknown = (d2 == newB_deg and Bnew_vals is None)
                if not Pknown_unknown and not Qknown_unknown:
                    Pv = knownA[d1] if d1 in knownA else Anew_vals
                    Qv = knownB[d2] if d2 in knownB else Bnew_vals
                    contrib = jac(Pv, d1, Qv, d2, p)
                    for i, val in enumerate(contrib):
                        fixed[i] = (fixed[i] + val) % p
                elif Pknown_unknown and not Qknown_unknown:
                    Qv = knownB[d2] if d2 in knownB else Bnew_vals
                    for m in range(d1+1):
                        e = basis_vec(m, d1+1, p)
                        col = jac(e, d1, Qv, d2, p)
                        for i, val in enumerate(col):
                            MA[i][m] = (MA[i][m] + val) % p
                elif Qknown_unknown and not Pknown_unknown:
                    Pv = knownA[d1] if d1 in knownA else Anew_vals
                    for m in range(d2+1):
                        e = basis_vec(m, d2+1, p)
                        col = jac(Pv, d1, e, d2, p)
                        for i, val in enumerate(col):
                            MB[i][m] = (MB[i][m] + val) % p
                else:
                    # both unknown -> should only happen when is_last_in_round and not yet concretized;
                    # handled by forcing concretization before this point (see below)
                    raise RuntimeError('unexpected double-unknown pairing')

            target = [0]*(L+1)
            if L == 1:
                target[1] = C_FIXED % p
            c_is_unknown = False
            ncols = 0
            colmap = []
            Mcols = []
            if need_A_unknown:
                for m in range(newA_deg+1):
                    Mcols.append(('A', m))
                    col = [MA[i][m] for i in range(L+1)]
                    ncols += 1
            if need_B_unknown:
                for m in range(newB_deg+1):
                    Mcols.append(('B', m))
                    ncols += 1
            if c_is_unknown:
                Mcols.append(('c', 0))
                ncols += 1

            if ncols == 0:
                # pure numeric check
                resid = [(fixed[i] - target[i]) % p for i in range(L+1)]
                if any(v % p != 0 for v in resid):
                    report.append({'round_L': L, 'result': 'INCONSISTENT (no free unknowns left)', 'residual': resid})
                    return {'k': k, 'status': 'inconsistent', 'fail_L': L, 'report': report, 'residual': resid}
                report.append({'round_L': L, 'result': 'ok-check', 'nunknowns': 0})
                continue

            Mrows = []
            for i in range(L+1):
                row = []
                for kind, m in Mcols:
                    if kind == 'A':
                        row.append(MA[i][m])
                    elif kind == 'B':
                        row.append(MB[i][m])
                    else:
                        row.append((-1) % p)  # coefficient of c: eq is fixed... - c*[x^1] = 0 -> -c at index1
                Mrows.append(row)
            b = [(target[i] - fixed[i]) % p for i in range(L+1)]

            sol_res = rref_solve(Mrows, b, p, ncols)
            if sol_res is None:
                report.append({'round_L': L, 'result': 'INCONSISTENT (linear system)', 'nunknowns': ncols})
                return {'k': k, 'status': 'inconsistent', 'fail_L': L, 'report': report}
            sol, free_cols, rows, pivots = sol_res
            forced = (forced_free or {}).get(round_idx_counter[0])
            free_cols_sorted = sorted(free_cols)
            for fi, fc in enumerate(free_cols_sorted):
                use_random = (random_rounds is not None and round_idx_counter[0] in random_rounds)
                if forced is not None and fi in forced:
                    sol[fc] = forced[fi] % p
                elif fill == 'zero' and not use_random:
                    sol[fc] = 0
                else:
                    sol[fc] = rnd_gen.randrange(1, p)  # random nonzero fill for free vars
            # unpack
            if need_A_unknown:
                Anew_vals = [0]*(newA_deg+1)
            if need_B_unknown:
                Bnew_vals = [0]*(newB_deg+1)
            for idx, (kind, m) in enumerate(Mcols):
                if kind == 'A':
                    Anew_vals[m] = sol[idx] % p
                elif kind == 'B':
                    Bnew_vals[m] = sol[idx] % p
                else:
                    c_val = sol[idx] % p
            report.append({'round_L': L, 'result': 'ok', 'nunknowns': ncols, 'free': len(free_cols),
                            'round': round_idx_counter[0]})

        if newA_deg is not None:
            knownA[newA_deg] = Anew_vals
            nextA -= 1
        if newB_deg is not None:
            knownB[newB_deg] = Bnew_vals
            nextB -= 1
        prev_Lmin = Lmin_new
        if verbose:
            print(f'k={k} done layer down to Lmin={Lmin_new}, nextA={nextA}, nextB={nextB}')
        round_idx_counter[0] += 1
        if stop_after_round is not None and round_idx_counter[0] > stop_after_round:
            return {'k': k, 'status': 'stopped', 'report': report}

    return {'k': k, 'status': 'consistent-full-descent', 'c_val': c_val, 'dA': dA, 'dB': dB,
            'nrounds': len(report)}

if __name__ == '__main__':
    k = int(sys.argv[1])
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 2000003
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    res = run_k(k, p, seed=seed, verbose=('-v' in sys.argv))
    print(json.dumps({kk: vv for kk, vv in res.items() if kk != 'report'}, indent=2))

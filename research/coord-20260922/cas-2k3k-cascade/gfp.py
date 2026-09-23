import random

def deriv_x(a, d):
    # a: list len d+1, coeff of x^i y^(d-i). returns deriv wrt x, len d
    if d == 0:
        return []
    out = [0]*d
    for i in range(1, d+1):
        out[i-1] = a[i]*i
    return out

def deriv_y(a, d):
    if d == 0:
        return []
    out = [0]*d
    for i in range(0, d):
        out[i] = a[i]*(d-i)
    return out

def conv(u, v, p):
    lu, lv = len(u), len(v)
    if lu == 0 or lv == 0:
        return []
    out = [0]*(lu+lv-1)
    for i, ui in enumerate(u):
        if ui % p == 0:
            continue
        for j, vj in enumerate(v):
            if vj:
                out[i+j] = (out[i+j] + ui*vj) % p
    return out

def sub(u, v, p):
    n = max(len(u), len(v))
    u = u + [0]*(n-len(u))
    v = v + [0]*(n-len(v))
    return [(a-b) % p for a, b in zip(u, v)]

def jac(P, dP, Q, dQ, p):
    # P degree dP array (len dP+1), Q degree dQ array (len dQ+1)
    # returns array len dP+dQ-1 (degree dP+dQ-2), or [] if dP+dQ-2<0
    if dP == 0 or dQ == 0:
        return [0]*max(dP+dQ-1, 0)
    Px = deriv_x(P, dP); Py = deriv_y(P, dP)
    Qx = deriv_x(Q, dQ); Qy = deriv_y(Q, dQ)
    t1 = conv(Px, Qy, p)
    t2 = conv(Py, Qx, p)
    return sub(t1, t2, p)

def basis_vec(idx, length, p):
    v = [0]*length
    v[idx] = 1 % p
    return v

def rref_solve(M, b, p, nvars):
    # M: list of rows (each list length nvars), b: list of same length as M
    # returns (particular_solution list length nvars, pivot_cols set) or None if inconsistent
    rows = [row[:] + [bb] for row, bb in zip(M, b)]
    nrows = len(rows)
    ncols = nvars + 1
    pivot_cols = []
    r = 0
    for col in range(nvars):
        piv = None
        for rr in range(r, nrows):
            if rows[rr][col] % p != 0:
                piv = rr
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][col], p-2, p)
        rows[r] = [(x*inv) % p for x in rows[r]]
        for rr in range(nrows):
            if rr != r and rows[rr][col] % p != 0:
                f = rows[rr][col]
                rows[rr] = [(x - f*y) % p for x, y in zip(rows[rr], rows[r])]
        pivot_cols.append(col)
        r += 1
        if r == nrows:
            break
    # check consistency: any row with all-zero coeffs but nonzero rhs
    for rr in range(nrows):
        if all(x % p == 0 for x in rows[rr][:nvars]) and rows[rr][nvars] % p != 0:
            return None
    sol = [0]*nvars
    free_cols = [c for c in range(nvars) if c not in pivot_cols]
    for i, col in enumerate(pivot_cols):
        sol[col] = rows[i][nvars] % p
    return sol, set(free_cols), rows, pivot_cols

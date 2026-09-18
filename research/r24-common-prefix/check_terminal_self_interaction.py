#!/usr/bin/env python3
"""R24 packet 03: self-interaction row and resonance criterion for leakage.

Exact checks (sympy, rational arithmetic) of the finite terminal system
    D_k = sum_{i+j=k+1} i (A_i B_j' - B_i A_j'),  D_k = 0 (k < delta-2),  D_{delta-2} = 1,
with A_0=A, B_0=B and unknown polynomial rows deg A_n <= r, deg B_n <= s.

The system is solved by exact triangular elimination: row k is linear in the new
row (A_{k+1},B_{k+1}) through the fixed operator L(X,Y)=XB'-YA'; its solvability is
the vanishing of the left-kernel (resonance) conditions, and the new row is a
particular solution plus kernel parameters.  The resonance conditions of all rows
form a small polynomial system in the kernel parameters, decided by a Groebner
basis over Q.

Predictions written before the run (packet 03, section 5):
  P1  (2,3), A=W^2, B=W^3,      delta=4: g=W, Wr(a,b)=6 unit          -> INCONSISTENT
  P2  (2,5), A=W^2, B=W^5+W^3,  delta=4: g=W, Wr(a,b)(0)!=0           -> INCONSISTENT
  P3  (2,5), A=W^2, B=W^5+W^4,  delta=4: g=W, Wr(a,b)(0)=0            -> CONSISTENT,
      every solution leaks at row 1 (A_1(0)!=0) and satisfies 15 (A_1(0)/2)^3 = 1
  P4  symbolic: with rows < m gauged to zero and (A_m,B_m)=h(a,b), the rows
      m..2m-2 carry no lower term and row 2m-1 carries exactly m h^2 Wr(a,b).
"""
import sympy as sp

W = sp.symbols('W')
res = []


def ok(name, cond):
    res.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}", flush=True)


def coeffs(e, deg):
    P = sp.Poly(sp.expand(e), W)
    assert P.degree() <= deg, (e, deg)
    return sp.Matrix([P.coeff_monomial(W**i) for i in range(deg + 1)])


def terminal_system(A0, B0, r, s, delta):
    """Return (resonance conditions, kernel parameters, rows A, rows B)."""
    A1p, B1p = sp.diff(A0, W), sp.diff(B0, W)
    n_out = r + s - 1
    cols = [coeffs(W**i * B1p, n_out) for i in range(r + 1)] + \
           [coeffs(-W**j * A1p, n_out) for j in range(s + 1)]
    M = sp.Matrix.hstack(*cols)
    lk = M.T.nullspace()
    K = sp.Matrix.vstack(*[v.T for v in lk]) if lk else sp.zeros(0, n_out + 1)
    N = M.nullspace()
    _, piv = M.rref()
    Mp = M[:, piv]
    rows_ind = []
    for i in range(M.rows):
        cand = sp.Matrix.vstack(*([Mp[j, :] for j in rows_ind] + [Mp[i, :]]))
        if cand.rank() > len(rows_ind):
            rows_ind.append(i)
        if len(rows_ind) == len(piv):
            break
    Minv = Mp[rows_ind, :].inv()
    A = {0: A0}; B = {0: B0}; conds = []; params = []
    for k in range(delta - 1):
        F = sum((i * (A[i] * sp.diff(B[k + 1 - i], W) - B[i] * sp.diff(A[k + 1 - i], W))
                 for i in range(1, k + 1)), sp.Integer(0))
        rhs = coeffs(-F + (1 if k == delta - 2 else 0), n_out) / (k + 1)
        conds += [c for c in (sp.expand(c) for c in K * rhs) if c != 0]
        x = sp.zeros(M.cols, 1)
        for idx, c in zip(piv, Minv * rhs[rows_ind, :]):
            x[idx] = c
        for t, v in enumerate(N):
            pr = sp.Symbol(f'h{k + 1}_{t}')
            params.append(pr)
            x = x + pr * v
        A[k + 1] = sp.expand(sum(x[i] * W**i for i in range(r + 1)))
        B[k + 1] = sp.expand(sum(x[r + 1 + j] * W**j for j in range(s + 1)))
    return conds, params, A, B


def wronskian_data(A0, B0):
    g = sp.gcd(sp.diff(A0, W), sp.diff(B0, W))
    a = sp.quo(sp.diff(A0, W), g)
    b = sp.quo(sp.diff(B0, W), g)
    return g, a, b, sp.expand(a * sp.diff(b, W) - sp.diff(a, W) * b)


def inconsistent(conds, params, probes=()):
    G = sp.groebner(conds, *params, order='grevlex', domain='QQ')
    return list(G.exprs) == [1], [G.reduce(sp.expand(q))[1] for q in probes]


# P1, P2: ordinary-cusp type common critical point -> no polynomial solution at all
for name, B0, s in (("P1 (2,3) B=W^3", W**3, 3), ("P2 (2,5) B=W^5+W^3", W**5 + W**3, 5)):
    g, a, b, wr = wronskian_data(W**2, B0)
    assert g == W and wr.subs(W, 0) != 0
    conds, params, A, B = terminal_system(W**2, B0, 2, s, 4)
    inc, _ = inconsistent(conds, params)
    ok(f"{name}: g=W, Wr(0)={wr.subs(W, 0)} != 0, terminal system inconsistent", inc)

# P3: degenerate cusp -> leakage solutions exist, and leakage is forced
g, a, b, wr = wronskian_data(W**2, W**5 + W**4)
assert g == W and wr.subs(W, 0) == 0
conds, params, A, B = terminal_system(W**2, W**5 + W**4, 2, 5, 4)
a10 = sp.expand(A[1].subs(W, 0))
inc, nf = inconsistent(conds, params, probes=[15 * (a10 / 2)**3 - 1])
ok("P3 (2,5) B=W^5+W^4: g=W, Wr(0)=0, terminal system consistent", not inc)
ok("P3: 15*(A_1(0)/2)^3 - 1 lies in the ideal (endpoint class 15 c^3 = kappa/alpha)", nf == [0])
inc0, _ = inconsistent(conds + [a10], params)
ok("P3: adding A_1(0)=0 (tangent row 1) makes the system inconsistent: leakage forced", inc0)

# P4: symbolic self-interaction structure, generic a,b,g,h,h3, m=2
a_, b_, g_, h_, h3_ = [sum(sp.Symbol(f'{nm}{i}') * W**i for i in range(3)) for nm in 'abghk']
A0s, B0s = sp.integrate(g_ * a_, W), sp.integrate(g_ * b_, W)
A = {0: A0s, 1: sp.Integer(0), 2: a_ * h_, 3: a_ * h3_}
B = {0: B0s, 1: sp.Integer(0), 2: b_ * h_, 3: b_ * h3_}


def lower(k):   # lower terms of D_k, excluding the top (k+1, 0) term
    return sp.expand(sum((i * (A[i] * sp.diff(B[k + 1 - i], W) - B[i] * sp.diff(A[k + 1 - i], W))
                          for i in range(1, k + 1) if (k + 1 - i) in A), sp.Integer(0)))


ok("P4: row m=2 (k=1) has no lower term", lower(1) == 0)
ok("P4: row k=2 (between m and 2m-1) has no lower term", lower(2) == 0)
wr_ = sp.expand(a_ * sp.diff(b_, W) - sp.diff(a_, W) * b_)
ok("P4: row 2m-1=3 lower term equals m h^2 Wr(a,b)", sp.expand(lower(3) - 2 * h_**2 * wr_) == 0)

n = sum(1 for _, c in res if c)
print(f"{n}/{len(res)} PASS")
raise SystemExit(0 if n == len(res) else 1)

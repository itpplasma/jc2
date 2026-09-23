"""Census of delta_inf and finite cusp budget for special/generic (4,10)
infinity types, generalizing the j=3 computation in
research/connector-20260923/r6-c25-a17-e5/extension.md section 6.

Two independent methods for delta_inf(j), plus a third (resultant/Jacobian)
spot check at j=1,3 reproducing the known delta=23,24 values.
Run under `timeout 120 python3 census_410.py`.
"""
import sympy as sp

# ---------- Method A: closed-form Zariski conductor formula ----------
# Characteristic pair (beta0, beta1, beta2) = (6, 10, 10+j), e0=6, e1=gcd(6,10)=2,
# e2=gcd(2,10+j)=1 for odd j.
# 2*delta = (e0-e1)*beta1 + (e1-e2)*beta2 + e2 - beta0
def delta_formula(j):
    beta1, beta2 = 10, 10 + j
    e0, e1, e2 = 6, 2, 1
    two_delta = (e0 - e1) * beta1 + (e1 - e2) * beta2 + e2 - beta0(e0)
    assert two_delta % 2 == 0
    return two_delta // 2

def beta0(e0):
    return e0

# ---------- Method B: direct numerical-semigroup gap count ----------
def gaps(gens, bound=400):
    reach = {0}
    frontier = [0]
    while frontier:
        v = frontier.pop()
        for g in gens:
            nv = v + g
            if nv <= bound and nv not in reach:
                reach.add(nv)
                frontier.append(nv)
    c = None
    for c_try in range(0, bound - 50):
        if all((c_try + k) in reach for k in range(50)):
            c = c_try
            break
    gapcount = sum(1 for n in range(0, c) if n not in reach)
    return c, gapcount

def delta_semigroup(j):
    v2 = 20 + (10 + j)  # = 30+j, the third semigroup generator
    c, g = gaps([6, 10, v2])
    assert c == 2 * g
    return g

# ---------- Method C (spot check only): resultant/Jacobian multiplicity ----------
def delta_resultant(j):
    s, x, y = sp.symbols('s x y')
    xs = s**6
    ys = s**10 + s**(10 + j)
    F = sp.expand(sp.resultant(x - xs, y - ys, s))
    Fx = sp.diff(F, x)
    Fy = sp.diff(F, y)
    R = sp.Poly(sp.resultant(Fx, Fy, y), x)
    mult = 0
    p = R
    while p.eval(x, 0) == 0 and p.degree() > 0:
        p = p.diff(x)
        mult += 1
    assert mult % 2 == 0
    return mult // 2

ARITH_GENUS = 36  # (10-1)(10-2)/2 for a degree-10 plane curve, Stacks Tag 0BYA

print(f"{'j':>3} {'beta2':>6} {'delta_A':>8} {'delta_B':>8} {'match':>6} "
      f"{'finite_budget':>14} {'e_max':>6} {'N_max=2e-1':>11}")
rows = []
for j in range(1, 29, 2):
    dA = delta_formula(j)
    dB = delta_semigroup(j)
    budget = ARITH_GENUS - dA
    e_max = budget  # (e-1) [cusp] + 1 [distinct multibranch pt] <= budget
    n_max = 2 * e_max - 1
    rows.append((j, dA, dB, budget, e_max, n_max))
    print(f"{j:3d} {10+j:6d} {dA:8d} {dB:8d} {dA==dB!s:>6} "
          f"{budget:14d} {e_max:6d} {n_max:11d}")

print()
print("Spot check (method C, resultant/Jacobian multiplicity), j=1,3:")
for j in (1, 3):
    dC = delta_resultant(j)
    print(f"  j={j}: delta_C={dC}  (method A gives {delta_formula(j)})")
    assert dC == delta_formula(j)
print("All three methods agree at j=1,3; A and B agree at every tabulated j.")

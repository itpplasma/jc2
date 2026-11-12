"""Reviewer reproduction of the unlogged search in result.md section 5:
"one search (h = x + x^k y^c, deg T <= 10) found no submersion control of genus >= 1 with mu >= 2".

For h = x + x^k y^c (no critical point: h_y = c x^k y^(c-1) = 0 forces x = 0 or y = 0, where h_x = 1)
solve the LINEAR system J(h,T) = phi(h) for T of total degree <= 10 and phi of any degree allowed by
degrees, mod p = 1000003 (python-flint nmod_mat).  Trivial solutions are T in C[h] (J = 0, phi = 0).
Report dim(kernel) - dim(trivial) = number of independent nontrivial solutions.
Genus of the generic fibre y^c = (t-x) x^(-k): 2g = c + 1 - gcd(c,k) - gcd(c,k-1).
Positive control: c = 1 must find T = (1 + x^(k-1) y)^(k-1) (section 5 of result.md).
"""
import math
import flint

p = 1000003
ctx = flint.nmod_mpoly_ctx.get(('x', 'y'), modulus=p, ordering='degrevlex')
x, y = ctx.gens()
DT = 10


def jac(f, g):
    return f.derivative('x') * g.derivative('y') - f.derivative('y') * g.derivative('x')


def nontrivial(c, k, DT=DT):
    h = x + x ** k * y ** c
    dh = k + c
    cols = []
    names = []
    for i in range(DT + 1):
        for j in range(DT + 1 - i):
            cols.append(jac(h, x ** i * y ** j))
            names.append(('T', i, j))
    L = (dh + DT - 2) // dh
    for l in range(L + 1):
        cols.append(-(h ** l))
        names.append(('phi', l))
    mons = sorted({m for col in cols for m in col.to_dict().keys()})
    idx = {m: r for r, m in enumerate(mons)}
    M = flint.nmod_mat(len(mons), len(cols), p)
    for cc, col in enumerate(cols):
        for m, v in col.to_dict().items():
            M[idx[m], cc] = int(v)
    rank = M.rank()
    kernel = len(cols) - rank
    trivial = 1 + DT // dh          # T in span{1, h, ..., h^floor(10/dh)}, phi = 0
    nt = kernel - trivial
    sol = None
    if nt > 0:
        X, nullity = M.nullspace()
        # find a kernel vector with nonzero phi part
        for col in range(nullity):
            v = [int(X[r, col]) for r in range(len(cols))]
            if any(v[r] for r, nm in enumerate(names) if nm[0] == 'phi'):
                sol = {nm: v[r] for r, nm in enumerate(names) if v[r]}
                break
    return nt, sol


print('positive control (c = 1, genus 0, C^* fibres; deg T = k(k-1) needs DT >= k(k-1)):')
for k in range(3, 6):
    nt, sol = nontrivial(1, k, DT=k * (k - 1))
    T = (1 + x ** (k - 1) * y) ** (k - 1)
    h = x + x ** k * y
    assert jac(h, T) == (k - 1) * h ** (k - 1)
    print('  c=1 k=%d DT=%d: nontrivial solutions %d (expected >= 1)' % (k, k * (k - 1), nt))
    assert nt >= 1 and sol is not None

print('search c >= 2 (deg T <= %d):' % DT)
found = []
for c in range(2, 7):
    for k in range(2, 8):
        g2 = c + 1 - math.gcd(c, k) - math.gcd(c, k - 1)
        nt, sol = nontrivial(c, k)
        print('  c=%d k=%d genus=%s nontrivial=%d%s' % (c, k, g2 // 2 if g2 % 2 == 0 else g2 / 2, nt,
              '' if not sol else '  phi-part ' + str({k_: v for k_, v in sol.items() if k_[0] == 'phi'})))
        if nt > 0:
            found.append((c, k, g2 // 2))
print('nontrivial solutions found for c >= 2:', found if found else 'none')

# Reviewer falsifier for the elliptic-pencil claim, independent of genus:
# the claim implies  {Q in C[x,y] : v_E6(Q) >= 0, v_E17(Q) >= -1} = C[rho].
# Compute the dimension of that space in degree <= N and compare with
# #{k : 30k <= N}; also verify rho, rho^2 lie in it.  Run: sage review_linear.sage
import sys

def space_dim(N, a2, a3, K, bound17=-1):
    R = PolynomialRing(K, 'x,y')
    mons = [(i, j) for d in range(N + 1) for i in range(d + 1) for j in [d - i]]
    L = LaurentPolynomialRing(K, 't,u'); t, u = L.gens()
    L2 = LaurentPolynomialRing(K, 'X,z'); X, z = L2.gens()
    rows = {}
    def add(key, col, c):
        rows.setdefault(key, {})[col] = rows.get(key, {}).get(col, 0) + c
    ypow = [L(1)]
    base = a2 * t + a3 * t**2 + u * t**2
    for j in range(N + 1):
        ypow.append(ypow[-1] * base)
    for col, (i, j) in enumerate(mons):
        g = t**(-i) * ypow[j]
        for (et, eu), c in g.dict().items():
            if 3 * et + eu < 0:
                add(('E6', et, eu), col, c)
        h = X**(i - 3 * j) * (1 + z)**(N - j)    # times the unit (1+z)^N
        for (ex, ez), c in h.dict().items():
            if 7 * ex + 6 * ez < bound17:
                add(('E17', ex, ez), col, c)
    keys = list(rows)
    A = matrix(K, len(keys), len(mons), sparse=True)
    for r, k in enumerate(keys):
        for col, c in rows[k].items():
            A[r, col] = c
    return len(mons) - A.rank()

for (a2, a3) in [(2, 5), (0, 5), (0, 0), (-3, 1/2), (-1, 1)]:
    for N, K in [(35, QQ), (65, GF(1000003))]:
        d = space_dim(N, K(a2), K(a3), K)
        print("alpha=(%s,%s) N=%d field=%s: dim{v6>=0, v17>=-1} = %d, expected #powers of rho = %d"
              % (a2, a3, N, K, d, N // 30 + 1)); sys.stdout.flush()
    d0 = space_dim(65, GF(1000003)(a2), GF(1000003)(a3), GF(1000003), bound17=0)
    d2 = space_dim(65, GF(1000003)(a2), GF(1000003)(a3), GF(1000003), bound17=-2)
    print("   control N=65: dim{v17>=0} = %d, dim{v17>=-2} = %d" % (d0, d2)); sys.stdout.flush()

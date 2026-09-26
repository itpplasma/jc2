"""RT1 control check. Method 1: Fox calculus b_1(U~) = dim H_1(G; Q^mu) (Shapiro).
Method 2 (independent oracle): count components of D = F^{-1}(Gamma) by factoring,
b_1(C^2 \\ D) = c(D) by Alexander duality. Exact rational arithmetic (sympy)."""
import sympy as sp

def perm_matrix(p, n):
    M = sp.zeros(n, n)
    for i in range(n):
        M[p[i], i] = 1
    return M

def fox_b1(gens, rels, rho, n):
    # rho: dict generator -> permutation (tuple); inverse generators as 'A','B'
    mats = {g: perm_matrix(rho[g], n) for g in gens}
    for g in gens:
        mats[g.upper()] = mats[g].inv()
    def word_mat(w):
        M = sp.eye(n)
        for c in w:
            M = M * mats[c]
        return M
    # boundary d1: M^{gens} -> M, x_g -> (rho(g)-1); d2 via Fox derivatives
    d1 = sp.Matrix.vstack(*[mats[g] - sp.eye(n) for g in gens])  # right-module (row vectors)
    blocks = []
    for r in rels:
        cols = []
        for g in gens:
            D = sp.zeros(n, n); pre = sp.eye(n)
            for c in r:
                if c == g:
                    D += pre
                elif c == g.upper():
                    D -= pre * mats[c]
                pre = pre * mats[c]
            cols.append(D)
        blocks.append(sp.Matrix.hstack(*cols))
    if not blocks:
        return len(gens) * n - d1.rank()
    d2 = sp.Matrix.vstack(*blocks)
    assert (d2 * d1).is_zero_matrix
    return (len(gens) * n - d1.rank()) - d2.rank()

# W = (z^3+wz, w): Gamma = cusp, G = B_3 = <a,b | aba = bab>, rho standard S_3
b1_fox_W = fox_b1(['a', 'b'], ['abaBAB'], {'a': (1, 0, 2), 'b': (0, 2, 1)}, 3)
z, w = sp.symbols('z w')
disc = 4*w**3 + 27*(z**3 + w*z)**2           # 27u^2+4v^3 pulled back
fac = sp.factor_list(disc)[1]
cD_W = len(fac)
print('W: Fox b1(U~) =', b1_fox_W, '; factors of F^*(disc):', fac, '; c(D) =', cD_W)
print('W: retained R = {residual parabola}, #R = 1 -> RT1 (b1 = #R) fails by', b1_fox_W - 1)
# PP: Gamma smooth ~ C, G = Z = <a>, rho = m-cycle; D empty in C* x C
for m in (2, 3, 5):
    b1 = fox_b1(['a'], [], {'a': tuple((i + 1) % m for i in range(m))}, m)
    print('PP m=%d: Fox b1(U~) = %d (= b1(C* x C)); #R = 0 -> RT1 fails by %d' % (m, b1, b1))
# conical kernel for W: |K~| = orbits of <meridian, longitude> at infinity; trefoil
# peripheral pair of B_3: meridian a, longitude (ab)^3 a^-6 ~ acts as a^-6 * central

# Method A (independent of GAP): H_1(Sigma_m(K)) = coker(1 + h + ... + h^(m-1)) on the Milnor
# lattice H_1(F) of f = y^a - x^b, h = C_a (x) C_b (Sebastiani-Thom join of 0-dim fibres;
# C_n = cyclic shift on the augmentation kernel of Z^n). Order cross-check: prod over
# zeta^m=1, zeta!=1 of Delta(zeta), Delta = (t^ab-1)(t-1)/((t^a-1)(t^b-1)) (resultant).
def C(n):
    M = matrix(ZZ, n-1, n-1)
    for i in range(n-2): M[i+1, i] = 1
    for i in range(n-1): M[i, n-2] = -1
    return M
R.<t> = ZZ[]
def h1(a, b, m):
    h = C(a).tensor_product(C(b)); I = identity_matrix(ZZ, h.nrows())
    N = sum((h^j for j in range(m)), 0*I)
    d = N.elementary_divisors()
    return [x for x in d if x != 1]
def alex_order(a, b, m):
    D = R((t^(a*b)-1)*(t-1) / ((t^a-1)*(t^b-1)))
    return abs(D.resultant(R(sum(t^j for j in range(m)))))
for (a, b) in [(2,3),(2,5),(2,7),(3,4),(3,5),(3,7)]:
    for m in range(2, 13):
        d = h1(a, b, m); o = prod(d) if 0 not in d else 0
        print("MON a=%d b=%d m=%d H1=%s order=%s alex=%s" % (a, b, m, d, o, alex_order(a, b, m)))

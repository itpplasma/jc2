# H_1 of the link of z1^a1+z2^a2+z3^a3 = coker of Milnor-fibre intersection form
# (Seifert form by Sebastiani-Thom: tensor of 1-variable forms). Calibrated on A_n, D_4, E_6, E_8.
def L1(a):
    M = matrix(ZZ, a-1, a-1)
    for i in range(a-1):
        M[i,i] = 1
        if i+1 < a-1: M[i,i+1] = -1
    return M
def h1(*a):
    S = L1(a[0])
    for b in a[1:]: S = S.tensor_product(L1(b))
    Q = S + (-1)^len(a) * S.transpose() if False else S + S.transpose()
    Q2 = S - S.transpose()
    d = [x for x in Q.elementary_divisors() if x != 1]
    return d
for a in [(2,2,5),(2,3,3),(2,3,4),(2,3,5),(3,3,3),(3,3,4),(2,2,2)]:
    print(a, 'coker divisors', h1(*a))

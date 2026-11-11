# 2-adic tropical prevariety of the coefficient equations (E_m), m = 1..2d, of (III):
#   3[k1^2]_m + 3 k_m - 3[m=1] = (m+2)[Y^2]_m + 2(m+1) y_m,   k1 = K-1, Y = U-1.
# Unknowns: a_j = v2(k_j), b_j = v2(y_j), j = 1..d (all coefficients assumed nonzero).
# Each term has valuation c + <e, x>; an equation is satisfied tropically if the minimum is attained twice.
import numpy as np
def v2(n):
    v=0
    while n%2==0: n//=2; v+=1
    return v
def terms(d,m):
    T=[]   # (const, vector) ; x = (a_1..a_d, b_1..b_d)
    def vec(pairs):
        e=np.zeros(2*d)
        for idx in pairs: e[idx]+=1
        return e
    A=lambda j: j-1
    B=lambda j: d+j-1
    if m%2==0 and m//2<=d:
        l=m//2
        T.append((0, vec([A(l),A(l)]), 'k%d^2'%l))
        T.append((v2(m+2), vec([B(l),B(l)]), 'y%d^2'%l))
    for i in range(1,m):
        j=m-i
        if i<j and j<=d:
            T.append((1, vec([A(i),A(j)]), 'k%dk%d'%(i,j)))
            T.append((1+v2(m+2), vec([B(i),B(j)]), 'y%dy%d'%(i,j)))
    if m<=d:
        T.append((0, vec([A(m)]), 'k%d'%m))
        T.append((1+v2(m+1), vec([B(m)]), 'y%d'%m))
    if m==1: T.append((0, vec([]), '1'))
    return T

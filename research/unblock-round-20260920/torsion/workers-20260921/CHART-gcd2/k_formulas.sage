# k_formulas.sage -- symbolic [Z^{-j}] coefficients of Theta = sum_k c_k A^{k/4}, A = (Z^2+q)^2 + a1 Z + r,
# for (d,N) = (4,6); also the gradient/Hankel structure and the Jacobian det(P1,P2,P3) w.r.t. (a2,a1,a0).
from sage.all import *
R = PolynomialRing(QQ, ['q', 'a1', 'r', 'c5', 'c4', 'c3', 'c2', 'c1'])
q, a1, r, c5, c4, c3, c2, c1 = R.gens()
prec = 12
PT = PowerSeriesRing(R, 'T', default_prec=prec); T = PT.gen()
# A = Z^4 (1 + a2 T^2 + a1 T^3 + a0 T^4), a2 = 2q, a0 = q^2 + r
a2 = 2 * q; a0 = q**2 + r
x = a2 * T**2 + a1 * T**3 + a0 * T**4
def fpow(e):
    res = PT(1); term = PT(1)
    for n in range(1, prec):
        term = term * x * (e - n + 1) / n
        res += term
    return res
cs = {6: R(1), 5: c5, 4: c4, 3: c3, 2: c2, 1: c1}
def K(j):   # [Z^{-j}] Theta
    return sum(cs[k] * fpow(QQ(k) / 4)[k + j] for k in cs)
K1, K2, K3 = K(1), K(2), K(3)
print("K1 = [Z^-1]Theta =", K1)
print("K2 = [Z^-2]Theta =", K2)
print("K3 = [Z^-3]Theta =", K3)
# gradients w.r.t. (a2, a1, a0): chain rule through q = a2/2, r = a0 - a2^2/4
def grad(F):
    dq = F.derivative(q); da1 = F.derivative(a1); dr = F.derivative(r)
    return (dq / 2 - dr * a2 / 2, da1, dr)   # d/da2 = (1/2) d/dq - (a2/2) d/dr ; d/da0 = d/dr
G1, G2, G3 = grad(K1), grad(K2), grad(K3)
M = matrix(R, [list(G1), list(G2), list(G3)])
D = M.det()
print("det(grad K1, grad K2, grad K3) =", factor(D))
# check Hankel structure: grad K_j = (m_{j+1}, m_j, m_{j-1}) with m_k = [Z^{-k-1}] dTheta/dA
print("Hankel check:", G1[1] == G2[2], G1[0] == G2[1], G2[1] == G3[2], G2[0] == G3[1])

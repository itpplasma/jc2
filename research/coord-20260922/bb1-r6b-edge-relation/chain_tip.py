# Free-point chain completions of A^2: P^2 > L, blow up j times at general points of the last exceptional curve.
# Boundary chain L(0), E1..E_{j-1}(-2), E_j(-1); canonical orders k(L)=-3, k(E_i)=-3+i.
# Tip M=E_j: e-1=k(E_j)  ->  e=j-2.  n=(Q^{-1})_{MM} (dual class of M orthogonal to B).
from fractions import Fraction as F
import sympy as sp
for j in range(1,9):
    k=j+1
    Q=sp.zeros(k,k)
    diag=[0]+[-2]*(j-1)+[-1]
    for i in range(k):
        Q[i,i]=diag[i]
        if i+1<k: Q[i,i+1]=Q[i+1,i]=1
    d=Q.det(); Qi=Q.inv()
    n=Qi[k-1,k-1]
    # oracle: dual class Sigma solves Q*x = unit vector at M; n = x_M ; check integrality + Sigma^2
    x=Q.LUsolve(sp.Matrix([0]*(k-1)+[1]))
    sig2=(x.T*Q*x)[0]
    e=j-2
    print(f"j={j} chain={diag} det={d} n={n} Sigma^2={sig2} e={e} n+e={n+e}")

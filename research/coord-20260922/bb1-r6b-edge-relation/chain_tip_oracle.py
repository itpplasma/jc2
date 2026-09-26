# Independent checks for the free-chain completions V_j of A^2 (see chain_tip.py):
# (1) canonical orders k by adjunction alone: solve K.C = -2 - C^2 for K supported on the boundary (unique: Q unimodular);
# (2) n by cofactor det(Q_B)/det(Q);  (3) affineness of Y=V\B: find Z>0 on B with Z.C>0 for all B-components and Z^2>0.
import sympy as sp
def chain(j):
    k=j+1; Q=sp.zeros(k,k); dg=[0]+[-2]*(j-1)+[-1]
    for i in range(k):
        Q[i,i]=dg[i]
        if i+1<k: Q[i,i+1]=Q[i+1,i]=1
    return Q
for j in range(3,9):
    Q=chain(j); k=Q.shape[0]
    rhs=sp.Matrix([-2-Q[i,i] for i in range(k)])
    K=Q.LUsolve(rhs)                     # K.C_i = -2 - C_i^2
    e=K[k-1]+1
    QB=Q[:k-1,:k-1]; n=QB.det()/Q.det()
    # Z on B: build from the tail z_{last}=1, z_{i-1}=2 z_i - z_{i+1} + 1, then first coefficient
    z=[0]*(k-1); z[k-2]=1
    if k-1>=2: z[k-3]=2*z[k-2]+1
    for i in range(k-4,-1,-1): z[i]=2*z[i+1]-z[i+2]+1
    Z=sp.Matrix(z); ZC=QB*Z; Z2=(Z.T*QB*Z)[0]
    print(f"j={j} K={list(K)} e={e} n={n} Z={z} Z.C={list(ZC)} Z^2={Z2} affine_ok={all(c>0 for c in ZC) and Z2>0}")

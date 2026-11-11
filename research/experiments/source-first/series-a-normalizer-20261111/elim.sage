# Series A reduced system, elimination form.
# For beta = b1 r + ... + bn r^n the equation
#     U (U - 1 - 2 r U' - 6 r beta^2) = 3 r (1 - beta^2 - r beta^4),  U(0)=1
# has a unique power series solution U = sum u_k r^k with u_k in QQ[b1..bn].
# A polynomial solution exists iff u_k = 0 for 2n+2 <= k <= 4n+2 (then all later u_k vanish).
import sys, time
n = int(sys.argv[1]); p = int(sys.argv[2]) if len(sys.argv)>2 else 0
F = QQ if p==0 else GF(p)
S = PolynomialRing(F, ['b%d'%i for i in range(1,n+1)], order='degrevlex')
b = [S(0)] + list(S.gens())
N = 4*n+2
def mul(f,g,N):
    h=[S(0)]*(N+1)
    for i,x in enumerate(f):
        if x==0: continue
        for j,y in enumerate(g):
            if i+j>N: break
            if y!=0: h[i+j]+=x*y
    return h
be = b + [S(0)]*(N+1-len(b))
be2 = mul(be,be,N); be4 = mul(be2,be2,N)
g = [S(0)]+be2[:N]                      # g = r beta^2
g2 = mul(g,g,N)
# equation: (1-theta)(U^2) = U(1+6g) - 3g - 3g^2 + 3r ; coefficient of r^k, k>=1:
#   (1-k) sum_{i+j=k} u_i u_j = u_k + 6 sum_{i+j=k} g_i u_j - 3 g_k - 3 g2_k + 3 [k==1]
#   with u_0 = 1:  (1-k)(2u_k + S_k) = u_k + 6(g_k + G_k) ...  => (1-2k) u_k = ...
u=[S(1)]
t0=time.time()
for k in range(1,N+1):
    Sk = sum(u[i]*u[k-i] for i in range(1,k))
    Gk = sum(g[i]*u[k-i] for i in range(1,k+1))      # includes g_k*u_0
    rhs = 6*Gk - 3*g[k] - 3*g2[k] + (3 if k==1 else 0) - (1-k)*Sk
    u.append(rhs/F(2*(1-k)-1))
gens = [u[k] for k in range(2*n+2, N+1)]
I = S.ideal(gens)
G = I.groebner_basis()
print('n=%d R=%d field=%s: %d conditions in %d unknowns, max degree %d, GB=%s, inconsistent=%s, %.1fs'%(n,2*n+1,'QQ' if p==0 else 'GF(%d)'%p,len(gens),n,max(f.degree() for f in gens),[str(x) for x in G][:3], G==[S(1)], time.time()-t0))

# Second kind of GGV's normal form (mu3 != 0): equation (3.8) of GGV 2013 with (3.9),
#   6 (A - q^2/4 + (mu3/4) q - (mu2/6) y)^2 = 4 y A A' + 6 ((mu3/4) q - (mu2/6) y)^2 - mu2 y q^2 + 3 mu1 y^2 q - 6 mu0 y^3,
# normalised mu3 = 2 (torus). Then A(0) = -1, A'(0) = mu2, a2 = -3 mu1/2, q = 2 + c3 y^3 + ... (q'(0) = q''(0) = 0),
# mu0 = -mu1 mu2/2 (order y^3, the residue relation), a3 free, and a_k for k >= 4 is determined
# (the coefficient of a_k at order y^k is 4(k-3), up to sign).  A polynomial solution with deg q = n+1 has deg A = 2n+2,
# so the conditions are a_k = 0 for 2n+3 <= k <= 4n+4.  Keller-relevant: mu0 != 0, i.e. mu1 mu2 != 0.
import sys, time
n=int(sys.argv[1]); N=4*n+4
names=['mu2','mu1','a3']+['c%d'%i for i in range(3,n+2)]+['inv']
S=PolynomialRing(QQ,names,order='degrevlex'); g=S.gens_dict()
mu2,mu1,a3=g['mu2'],g['mu1'],g['a3']; mu3=S(2); mu0=-mu1*mu2/2
q=[S(2),S(0),S(0)]+[g['c%d'%i] for i in range(3,n+2)]+[S(0)]*(N+2)
a=[S(-1),mu2,-3*mu1/2,a3]
def conv(f,h,k): return sum(f[i]*h[k-i] for i in range(0,k+1) if i<len(f) and k-i<len(h))
def coeff_k(k,ak):
    A=a+[ak]
    # W = A - q^2/4 + (mu3/4) q - (mu2/6) y ; T = (mu3/4) q - (mu2/6) y
    def Wc(i): return (A[i] if i<len(A) else 0) - conv(q,q,i)/4 + mu3*q[i]/4 - (mu2/6 if i==1 else 0)
    def Tc(i): return mu3*q[i]/4 - (mu2/6 if i==1 else 0)
    lhs=6*sum(Wc(i)*Wc(k-i) for i in range(0,k+1))
    # 4 y A A' : coefficient of y^k = 4 sum_{i+j=k} j A_i A_j
    yaa=4*sum((A[i] if i<len(A) else 0)*(k-i)*(A[k-i] if k-i<len(A) else 0) for i in range(0,k+1))
    rhs=yaa+6*sum(Tc(i)*Tc(k-i) for i in range(0,k+1)) - mu2*conv(q,q,k-1) + (3*mu1*q[k-2] if k>=2 else 0) - (6*mu0 if k==3 else 0)
    return lhs-rhs
for k in range(0,4):
    assert coeff_k(k,S(0))==0 or k==99, (k, coeff_k(k,S(0)))
T.<Z>=PolynomialRing(S)
for k in range(4,N+1):
    e0=coeff_k(k,S(0)); e1=coeff_k(k,S(1))-e0      # linear in a_k
    assert e1==4*(k-3), (k,e1)
    a.append(-e0/e1)
conds=[a[k] for k in range(2*n+3,N+1)]
t0=time.time()
I=S.ideal(conds+[mu1*mu2*g['inv']-1])
G=I.groebner_basis()
print('n=%d: %d conditions in %d unknowns; solutions with mu1*mu2 != 0 exist: %s  (%.1fs)'%(n,len(conds),len(names)-1,G!=[S(1)],time.time()-t0)); sys.stdout.flush()
I2=S.ideal(conds+[g['inv']])
print('   all polynomial solutions: dim %s; mu-part of radical contains mu1: %s, mu2: %s'%(I2.dimension(), mu1 in I2.radical(), mu2 in I2.radical()))

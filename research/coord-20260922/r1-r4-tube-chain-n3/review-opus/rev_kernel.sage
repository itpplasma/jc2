# direction vectors h in A_{s,tau} (Puiseux jet conditions), printed high-first, for the stabilization test
load('rev_exact.sage')
set_random_seed(11)
for (kp,km,s) in [(1,1,5),(2,2,8),(3,1,8),(3,0,7)]:
    A = PolynomialRing(QQ, ['a%d'%j for j in range(s+1)]); a = A.gens(); eqs=[]
    for c,k in ((1,kp),(-1,km)):
        Wc = W[c].change_ring(A); Q = sum(a[j]*(c+Wc)^j for j in range(s+1)); eqs += [Q[e] for e in range(1,2*k,2)]
    M = matrix(QQ, [[e.monomial_coefficient(aj) for aj in a] for e in eqs]); K = M.right_kernel().basis()
    h = sum(ComplexField(53)(QQ.random_element(5,5), QQ.random_element(5,5))*vector(CC,b) for b in K)
    print((kp,km,s), [ [float(h[j].real()), float(h[j].imag())] for j in range(s,-1,-1)])

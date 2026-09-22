# Scope probe: k_-=0 side with an ordinary node THROUGH the smooth vertical tangency (q(-1)=q(2)).
load('rev_exact.sage')
set_random_seed(7)
def probe(kp, s):
    A = PolynomialRing(QQ, ['a%d'%j for j in range(s+1)]); a = A.gens()
    Wc = W[1].change_ring(A); Q = sum(a[j]*(1+Wc)^j for j in range(s+1))
    eqs = [Q[e] for e in range(1, 2*kp, 2)] + [sum(a[j]*((-1)^j - 2^j) for j in range(s+1))]
    M = matrix(QQ, [[e.monomial_coefficient(aj) for aj in a] for e in eqs]); K = M.right_kernel().basis()
    for _ in range(20):
        c = sum(ZZ.random_element(-4,5)*b for b in K)
        if c[s]==0: continue
        q = sum(c[j]*t^j for j in range(s+1))
        V = P.ideal([t^2+t*u+u^2-3, P((q-q.subs(t=u))/(t-u))]).variety(QQbar)
        pr = {frozenset([v[t],v[u]]) for v in V if v[t]!=v[u]}
        dp=3*t^2-3; dq=q.derivative(t)
        f = lambda g,z: g.univariate_polynomial()(z)
        tv = all(f(dp,min(n))*f(dq,max(n))-f(dp,max(n))*f(dq,min(n))!=0 for n in [tuple(sorted(x,key=lambda z:(z.real(),z.imag()))) for x in pr])
        xs = [(n, [z^3-3*z for z in n][0]) for n in pr]
        print('q =',q,'| types',(cusp_k(q,1),cusp_k(q,-1)),'| node pairs',len(pr),'all transversal',tv,
              '| node x-values',sorted(set(QQbar(x).radical_expression() if x in QQ else CC(x) for _,x in xs), key=str),
              '| delta check s-1 =',s-1,'= k+ + nodes:',cusp_k(q,1)+len(pr))
        return
probe(1,4); probe(0,4)

# Reviewer oracle (independent code path): Puiseux odd exponents, node variety over QQbar,
# transversality, (R) via exact real algebraic numbers, minimality via symbolic Puiseux conditions.
P.<t,u> = QQ[]
S.<sg> = PowerSeriesRing(QQ, default_prec=24)
def wseries(c):
    w = sg
    for _ in range(12):
        w = (sg*(1 + w/(3*c))^(-1/2)).add_bigoh(22)
    return w
W = {1: wseries(1), -1: wseries(-1)}
def cusp_k(q, c):
    Q = sum(q.monomial_coefficient(t^j)*(c+W[c])^j for j in range(q.degree()+1))
    for e in range(1, 21, 2):
        if Q[e] != 0: return (e-1)//2
    return None
p = t^3-3*t
def analyse(name, qt):
    q = P(qt); s = q.degree(t)
    kp, km = cusp_k(q.subs(u=0), 1), cusp_k(q.subs(u=0), -1)
    qu = q.subs(t=u)
    Dp = t^2+t*u+u^2-3; Dq = P((q-qu)/(t-u))
    V = P.ideal([Dp, Dq]).variety(QQbar)
    pairs = [(v[t], v[u]) for v in V if v[t] != v[u]]
    nodes = {}
    for a,b in pairs:
        key = frozenset([a,b]); nodes[key] = (a,b)
    xs = [p.subs(t=a,u=0) for a,b in nodes.values()]
    dp = p.derivative(t); dq = q.derivative(t)
    ev = lambda f,z: f.univariate_polynomial()(z) if f.degree()>0 else f.constant_coefficient()
    transv = all(ev(dp,a)*ev(dq,b) - ev(dp,b)*ev(dq,a) != 0 for a,b in nodes.values())
    distinctx = len(set(xs)) == len(xs) and all(x not in (2,-2) for x in xs)
    third = q.subs(t=1)!=q.subs(t=-2) and q.subs(t=-1)!=q.subs(t=2)
    N = s-1-kp-km
    Rbad = [a for a,b in pairs if a.imag()==0 and -1 < a.real() < 1]
    ok = len(nodes)==N and transv and distinctx and third and gcd(s,3)==1
    print(name, 's',s,'type',(kp,km),'nodes',len(nodes),'N',N,'transv',transv,'distinct-x',distinctx,
          'no-third-branch',third,'CLASS',ok,'(R)',len(Rbad)==0)
    return (kp,km), ok, len(Rbad)==0
def minimal(kp, km, st):
    res = []
    for s in range(1, st):
        if gcd(s,3)!=1: continue
        A = PolynomialRing(QQ, ['a%d'%j for j in range(s+1)]); a = A.gens()
        eqs = []
        for c,k in ((1,kp),(-1,km)):
            Wc = W[c].change_ring(A)
            Q = sum(a[j]*(c+Wc)^j for j in range(s+1))
            eqs += [Q[e] for e in range(1, 2*k, 2)]
        if not eqs: res.append((s, False)); continue
        M = matrix(QQ, [[e.monomial_coefficient(aj) for aj in a] for e in eqs])
        B = M.right_kernel().basis_matrix()
        res.append((s, all(B[i,s]==0 for i in range(B.nrows()))))
    return res

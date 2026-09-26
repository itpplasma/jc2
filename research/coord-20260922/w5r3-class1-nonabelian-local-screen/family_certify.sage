R.<t> = QQ[]

def make(a,b,r,c0,c1):
    p = (a*t*(t+1)*(t-2)).integral() + c0
    q = (b*t*(t+1)*(t-2)*(t-r)).integral() + c1
    return p,q

def node_count(p,q,cusp_roots):
    U.<t1,t2> = QQ[]
    Dp = (p(t1)-p(t2))
    Dq = (q(t1)-q(t2))
    # both divisible by (t1-t2); strip it
    Dp2 = Dp // (t1-t2)
    Dq2 = Dq // (t1-t2)
    res = Dp2.resultant(Dq2, t2)
    resu = res.univariate_polynomial(R)
    # cusp points t1=t2=c are spurious double roots (p',q' both vanish there); strip them
    genuine = resu
    for c in cusp_roots:
        genuine = genuine // (t - c)^2
    roots = genuine.roots(QQbar, multiplicities=True)
    total_mult = sum(m for _,m in roots)
    assert total_mult % 2 == 0
    return resu, genuine, total_mult

def certify(name,a,b,r,c0,c1):
    p,q = make(a,b,r,c0,c1)
    pd=p.derivative(); qd=q.derivative()
    cusp_roots = sorted((pd.gcd(qd)).roots(QQ, multiplicities=False))
    k = len(cusp_roots)
    resu, genuine, tm = node_count(p,q,cusp_roots)
    N = tm//2
    S.<x,y> = QQ[]
    T.<tt,xx,yy> = QQ[]
    f = (p(tt)-xx).resultant(q(tt)-yy, tt)
    f = S(str(f).replace('xx','x').replace('yy','y'))
    mu = f.total_degree()
    delta = N+k
    genus_check = (mu-1)*(mu-2)/2
    print(f"{name}: p={p}")
    print(f"      q={q}")
    print(f"      k(cusps)={k} roots={cusp_roots}  N(nodes,exact resultant)={N}  mu(deg f)={mu}")
    print(f"      delta=N+k={delta}  (mu-1)(mu-2)/2={genus_check}  MATCH={delta==genus_check}")
    return dict(name=name,p=p,q=q,k=k,N=N,mu=mu,match=(delta==genus_check),f=f)

data=[]
for i,(a,b,r,c0,c1) in enumerate([
    (1, 1, Rational(3)/2, 0, 0),
    (1, 2, Rational(-1)/3, 1, 0),
    (2, 1, Rational(5)/2, 0, 2),
    (1, 3, Rational(7)/3, -1, 1),
    (3, 1, Rational(-2), 0, 0),
    (1, 1, Rational(11)/4, 2, -1),
]):
    data.append(certify(f"M{i}", a,b,r,c0,c1))

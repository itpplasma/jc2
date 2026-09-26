from math import comb
from time import perf_counter

# Sparse polynomials: dict exponent -> integer coefficient.
def add(a, b):
    c = dict(a)
    for e, v in b.items():
        c[e] = c.get(e, 0) + v
        if c[e] == 0:
            del c[e]
    return c

def scale(a, k):
    return {e: k*v for e, v in a.items() if k*v}

def mul(a, b):
    c = {}
    for i, u in a.items():
        for j, v in b.items():
            c[i+j] = c.get(i+j, 0) + u*v
    return {e:v for e,v in c.items() if v}

def power(a, k):
    z = {0: 1}
    for _ in range(k):
        z = mul(z, a)
    return z

# q, e, beta; distinct q, finite beta in t*C[t].
charts = [(2, 1, {1: 1, 2: 2}), (3, 2, {2: 1, 4: 1})]
# F(x,y)=sum_j f_j(x)y^j, D=3; coefficient dictionaries by x-degree.
f = {0:{0:1, 1:3}, 1:{0:2, 1:1}, 2:{0:1, 2:1}, 3:{0:1, 1:2}}
D = 3
start = perf_counter()
checks = 0
for q, e, beta in charts:
    n = q+e
    for ell in range(D+1):
        # Direct sparse substitution into H_(ell,F)(t).
        H = {}
        for j in range(ell, D+1):
            term = {}
            for b, coeff in f[j].items():
                for k, beta_coeff in power(beta,j-ell).items():
                    exponent = q*b+k+n*(D-j)
                    term[exponent] = term.get(exponent,0) + coeff*comb(j,ell)*((-1)**(j-ell))*beta_coeff
            H = add(H, term)
        max_exp = max(H, default=0)
        # Independent formula (3) coefficient extraction for every indexed exponent.
        for m in range(max_exp+1):
            delta = m - n*(D-ell)
            a, s = divmod(delta, q)
            C = 0
            for r in range(1, D-ell+1):
                betar = power(beta, r)
                for b, fb in f[ell+r].items():
                    k = n*r + q*a + s - q*b
                    C += ((-1)**r)*comb(ell+r,ell)*fb*betar.get(k,0)
            predicted = C
            if s == 0 and a >= 0:
                predicted += f[ell].get(a,0)
            assert H.get(m,0) == predicted, (q,e,ell,m,a,s,H.get(m,0),predicted)
            checks += 1
        # Tail coefficient identities (4) and off-residue conditions, including
        # indices beyond the support where both sides are zero.
        for a in range(0, 12):
            for s in range(q):
                m = n*(D-ell)+q*a+s
                if m <= n*D:
                    continue
                C = 0
                for r in range(1,D-ell+1):
                    betar = power(beta,r)
                    for b,fb in f[ell+r].items():
                        C += ((-1)**r)*comb(ell+r,ell)*fb*betar.get(n*r+q*a+s-q*b,0)
                predicted = C + (f[ell].get(a,0) if s==0 else 0)
                assert H.get(m,0) == predicted, (q,e,ell,a,s,H.get(m,0),predicted)
                checks += 1
# Cross-chart diagonal formula: at every shared active a, f_(ell,a)=-C_i(a,0)
# iff the two chart right sides agree; compute and report mismatches explicitly.
diagonal = []
for ell in range(D+1):
    q1,e1,beta1=charts[0]; q2,e2,beta2=charts[1]
    n1,n2=q1+e1,q2+e2
    for a in range(0,12):
        if q1*a > n1*ell and q2*a > n2*ell:
            def conv(q,n,beta):
                total=0
                for r in range(1,D-ell+1):
                    br=power(beta,r)
                    for b,fb in f[ell+r].items():
                        total += ((-1)**r)*comb(ell+r,ell)*fb*br.get(n*r+q*a-q*b,0)
                return total
            c1,c2=conv(q1,n1,beta1),conv(q2,n2,beta2)
            # Direct H coefficients differ by exactly the convolution difference,
            # since both contain the same source coefficient f_(ell,a).
            def direct_coeff(q,n,beta):
                m=n*(D-ell)+q*a
                hcoef=0
                for j in range(ell,D+1):
                    br=power(beta,j-ell)
                    for b,fb in f[j].items():
                        hcoef += comb(j,ell)*((-1)**(j-ell))*fb*br.get(m-n*(D-j)-q*b,0)
                return hcoef
            assert direct_coeff(q1,n1,beta1)-direct_coeff(q2,n2,beta2) == c1-c2
            assert direct_coeff(q1,n1,beta1) == f[ell].get(a,0)+c1
            assert direct_coeff(q2,n2,beta2) == f[ell].get(a,0)+c2
            checks += 3
            diagonal.append((ell,a,c1,c2))
print('charts: (q,e,n,beta)=(2,1,3,t+2t^2),(3,2,5,t^2+t^4)')
print('F coefficients f0=1+3x, f1=2+x, f2=1+x^2, f3=1+2x')
print('coefficient assertions:', checks, 'passed')
print('shared active diagonal indices:', len(diagonal))
print('first diagonal entries (ell,a,C1,C2):', diagonal[:8])
print('elapsed_seconds:', round(perf_counter()-start,6))

# Independent (non-GAP) oracle: enumerate index-mu sublattices H of Z^2 via
# the standard column-HNF bijection: H = span{(a,0),(b,d)} (columns of the
# HNF matrix), a*d=mu, 0<=b<a (count = sum_{a|mu} a = sigma(mu)). Verified
# by hand for mu=2 (recovers all 3 index-2 sublattices: x even, y even,
# x+y even) before trusting the mu<=8 run. Cross-checks GAP's
# LowIndexSubgroupsFpGroup by pure linear algebra, a different method.
def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]

def order_of(v, a, b, d, mu):
    vx, vy = v
    for t in range(1, mu+1):
        tx, ty = vx*t, vy*t
        if ty % d != 0:
            continue
        q = ty // d
        rem = tx - q*b
        if rem % a == 0:
            return t
    return None

results = {}
for mu in range(1, 9):
    lst = []
    for a in divisors(mu):
        d = mu // a
        for b in range(a):
            oa = order_of((1,0), a, b, d, mu)
            ob = order_of((0,1), a, b, d, mu)
            lst.append((oa, ob))
    results[mu] = lst
    print(f"mu={mu}: count={len(lst)} orders={sorted(lst)}")

print()
for m in [2,3,4]:
    print(f"--- candidate m_i={m} ---")
    for mu in range(1,9):
        surv = [p for p in results[mu] if p[0]==m and p[1]==m]
        print(f"mu={mu}: {len(surv)} of {len(results[mu])} survive ord(a)=ord(b)={m}")

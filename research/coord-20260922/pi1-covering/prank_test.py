"""Theorem 5 test (p-rank inequality) on the B_4 covers of the swallowtail
section h = {disc(t^4 + c t^2 + a t + b) = 0}, c != 0 fixed: 2 cusps (triple
roots), 1 node (two double roots), link at infinity T(3,4), meridian s1.
Local groups: cusp -> conjugate of <s1,s2> (three roots collide), node ->
conjugate of <s1,s3> (two disjoint pairs collide).
  d_p H_1(Sigma) <= s + sum_x d_p H_1(L_x)        (Theorem 5)
with s bounded by the peripheral orbits at infinity and identity (B).
Reads full_end_perms.txt (written by full_end_gap.g)."""
from cp0_fox import word_img, parse, cycles
from full_end_fox import branched_H1, orbits
from sympy import primefactors

def restrict(P, O):
    O = sorted(O); idx = {v: k for k, v in enumerate(O)}
    return [tuple(idx[p[v]] for v in O) for p in P]
def dp(inv, p):          # inv: list of prime powers and zeros (GAP style)
    return sum(1 for t in inv if t != 0 and t % p == 0)
TREF = ([parse('x0*x0*x1^-1*x1^-1*x1^-1')], [[(1, -1), (0, 1)]])
HOPF = ([parse('x0*x1*x0^-1*x1^-1')], [[(0, 1)], [(1, 1)]])
def local_links(P2, kind):
    out = []
    for O in orbits(P2, range(len(P2[0]))):
        if len(O) < 2: continue
        a, b = restrict(P2, O)
        if kind == 'cusp':
            from cp0_fox import comp
            Q = [comp(comp(a, b), a), comp(a, b)]; rels, mers = TREF
        else:
            Q = [a, b]; rels, mers = HOPF
        out.append(branched_H1(Q, rels, mers))
    return out
viol = 0; rows = 0
for L in open('full_end_perms.txt'):
    t = L.replace('[', ' ').replace(']', ' ').replace(',', ' ').split()
    n, mu = int(t[0]), int(t[1]); v = [int(a)-1 for a in t[2:]]
    X, Y, s1, s2, s3 = [tuple(v[k*mu:(k+1)*mu]) for k in range(5)]
    sig = branched_H1([X, Y], [parse('x0*x0*x0*x1^-1*x1^-1*x1^-1*x1^-1')],
                      [[(1, -1), (0, 1)]])
    D2 = word_img([(0, 1)]*4, [Y])
    per = orbits([s1, D2], range(mu))
    es = []
    for O in per:
        i = min(O); L_ = 1; j = s1[i]
        while j != i: j = s1[j]; L_ += 1
        es.append(L_)
    smin = sum(1 for e in es if e >= 2)
    slack = mu - 1 - sum(e for e in es if e >= 2)
    smax = min(len(es), smin + max(slack, 0))
    cusp = local_links([s1, s2], 'cusp'); node = local_links([s1, s3], 'node')
    tors = [x for x in sig if x] + [x for h in cusp + node for x in h if x]
    bad = []
    for p in sorted(set(q for x in tors for q in primefactors(x))):
        lhs = dp(sig, p); rhs = smax + 2*sum(dp(h, p) for h in cusp) + sum(dp(h, p) for h in node)
        if lhs > rhs: bad.append((p, lhs, rhs))
    budget_fail = slack < 0
    rows += 1; viol += bool(bad) or budget_fail
    print(f"cover {n} mu={mu} s1={cycles(s1)} H1(Sigma)={sig} periph e={sorted(es)} "
          f"s in [{smin},{smax}] cusp L_x={cusp} node L_x={node} "
          f"budget_fail={budget_fail} prank_violations={bad}")
print(f"covers {rows}; excluded by Theorem 5 or budget: {viol}")

# Note 45: union escape levels. Two components of the same type (r,s) with p_1 = p_2 = p = xi^r - 1 (roots omega^i), q_i = xi^s + lower.
# Escape level k: the top k coefficients (below the leading one) of q_1 and q_2 agree. Joint slice: q_1 -> q_1 + t m_1, q_2 -> q_2 + t m_2 with
# m_1 = xi^a, m_2 = xi^a + lam xi^a2 (a2 below the constrained range), intercepts with generic shifts. Check: all 2r slopes distinct, no three
# of the 2r lines concurrent (exact, QQbar). Also the deepest level (q_2 - q_1 constant): slopes forced equal -> fails, as it must.
K = QQbar; S.<xi> = QQ[]
def check(r, s, k, a, a2, b1, b2, lam=3, g1=2, g2=5, c=7):
    roots = [z for z, _ in (xi^r - 1).roots(K)]
    # constrained exponents: s-1, ..., s-k must agree between q_1 and q_2; directions and intercept shifts avoid them (or agree there)
    constrained = set(range(s - k, s))
    if a in constrained or a2 in constrained or b1 in constrained or b2 in constrained: return "exponent in constrained range"
    m1 = xi^a; m2 = xi^a + lam * xi^a2; q1 = xi^s + g1 * xi^b1; q2 = xi^s + g2 * xi^b2 + c
    lines = [(K(m1(z)), K(q1(z))) for z in roots] + [(K(m2(z)), K(q2(z))) for z in roots]
    slopes = [m for m, _ in lines]
    if len(set(slopes)) < 2 * r: return "slopes coincide"
    n = 2 * r
    ok = all(matrix(K, [[1, lines[i][0], lines[i][1]], [1, lines[j][0], lines[j][1]], [1, lines[l][0], lines[l][1]]]).det() != 0 for i in range(n) for j in range(i+1, n) for l in range(j+1, n))
    return "OK" if ok else "collinear triple"
for (r, s) in [(3,5), (3,7), (4,5), (4,7), (5,7)]:
    res = []
    for k in range(0, s - 1):   # level k: k agreeing top coefficients; k = s-1 is the deepest (q_2 - q_1 constant)
        free = [e for e in range(1, s - k) if gcd(e, r) == 1]
        found = None
        for a in free:
            for a2 in [e for e in range(1, s - k) if e != a]:
                for b1 in range(1, s - k):
                    for b2 in range(1, s - k):
                        if check(r, s, k, a, a2, b1, b2) == "OK": found = (a, a2, b1, b2); break
                    if found: break
                if found: break
            if found: break
        res.append((k, found))
    print(f"({r},{s}): levels 0..{s-2}: witnesses {res}; deepest level (k = {s-1}) has no free direction: slopes equal, no certificate")

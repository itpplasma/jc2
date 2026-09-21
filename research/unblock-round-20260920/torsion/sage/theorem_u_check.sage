# Note 34, Theorem U check: single-point jet strata at 0 with q-conditions of jet order <= K. Witness p = xi^r - 1, m = xi^k, q_0 = xi^s + gamma xi^k'
# with K < k < s, gcd(k, r) = 1, k' = 2k or -k mod r in (K, s]. Verified: distinct slopes and all triple determinants nonzero (exact, QQbar).
K_ = QQbar; S.<xi> = QQ[]
def witness(r, s, Kj):
    ks = [k for k in range(Kj+1, s) if gcd(k, r) == 1]
    for k in ks:
        for kp in range(Kj+1, s+1):
            if kp != k and ((kp - 2*k) % r == 0 or (kp + k) % r == 0):
                return k, kp
    return None
def check(r, s, Kj):
    w = witness(r, s, Kj)
    if w is None: return "no (k,k')"
    k, kp = w; gamma = 0 if kp == s else 3
    roots = [z for z, _ in (xi^r - 1).roots(K_)]
    Bv = [z^k for z in roots]; Av = [z^s + gamma*z^kp for z in roots]
    if len(set(Bv)) < r: return "slopes coincide"
    ok = all(matrix(K_, [[1,Bv[i],Av[i]],[1,Bv[j],Av[j]],[1,Bv[l],Av[l]]]).det() != 0 for i in range(r) for j in range(i+1,r) for l in range(j+1,r))
    return "OK" if ok else "collinear triple"
for Kj in [2, 3, 4, 5]:
    fails = []; n = 0
    for r in range(3, 10):
        for s in range(r + Kj + 1, r + Kj + 7):
            n += 1; res = check(r, s, Kj)
            if res != "OK": fails.append((r, s, res))
    print(f"jet order K={Kj}: {n} cells with s >= r+K+1 checked, failures: {fails}")
# below the bound: which (r,s) with r < s <= r+K still have a witness
for Kj in [2, 3]:
    print(f"K={Kj}, s <= r+K:", [(r, s, check(r, s, Kj)) for r in range(3, 8) for s in range(r+1, r+Kj+1)])

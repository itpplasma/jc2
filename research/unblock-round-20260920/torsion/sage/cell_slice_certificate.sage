# Exact certificate that pi_1(Y^(r,s,c)) = Z for a cusp cell (note 27 section 5): find (w, a, b_0, m) with p' = w a, q' = w b,
# such that along b_t = b_0 + t m the r punctures v_j(t) = A_j + t B_j (roots xi_j of p) form r affine lines in general position.
# Then Lemma S gives pi_1(Y^(r,s,c)) = Z. Search: small integer coefficients, exact arithmetic in QQbar. Output: one certificate per cell.
import sys, random
random.seed(int(1))
S.<xi> = QQ[]; K = QQbar
def cert(r, s, c, tries=60):
    for _ in range(tries):
        w = prod([xi - t for t in random.sample(range(-3, 4), c)], S(1))
        a = S([random.randint(-3, 3) for _ in range(r - 1 - c)] + [1]); p = (w * a).integral()
        if not p.is_squarefree(): continue
        roots = [z for z, _ in p.roots(K)]
        degb = s - 1 - c
        for k in range(1, degb):                      # direction m = xi^k, k >= 1 (k = 0 gives parallel lines)
            m = xi^k; B = -(w * m).integral(); Bv = [K(B(z)) for z in roots]
            if len(set(Bv)) < r: continue
            b0 = xi^degb + S([random.randint(-3, 3) for _ in range(degb)])
            if b0.degree() != degb: continue
            A = -(w * b0).integral(); Av = [K(A(z)) for z in roots]
            ok = all(matrix(K, [[1, Bv[i], Av[i]], [1, Bv[j], Av[j]], [1, Bv[l], Av[l]]]).det() != 0
                     for i in range(r) for j in range(i+1, r) for l in range(j+1, r))
            if ok: return f"w={w} a={a} b0={b0} m={m}"
    return None
rmax, smax = int(sys.argv[1]), int(sys.argv[2])
for r in range(3, rmax + 1):
    for s in range(r + 1, smax + 1):
        if gcd(r, s) != 1: continue
        for c in range(1, r):
            if s - c < 3: print(f"({r},{s},{c}): graph dual, B_{r+1}"); continue
            res = cert(r, s, c)
            print(f"({r},{s},{c}): {'CERTIFIED Z: ' + res if res else 'no certificate found'}", flush=True)

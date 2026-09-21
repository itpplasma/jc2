# Note 28: uniform witness for every cusp cell (r,s,c) with (c,s) != (r-1,r+1): w = xi^c, a = r xi^(r-1-c) (p = xi^r - 1),
# direction m = xi^k and b_0 = xi^e + gamma xi^k' chosen by the case analysis; check distinct slopes and all triple determinants.
K = QQbar; S.<xi> = QQ[]
def witness(r, s, c):
    e = s - 1 - c
    if c == r - 1:                      # maximal: alpha = r+1 (k = 1), beta = r+2 (leading term if s = r+2, else gamma xi^2)
        k = 1; kp = 1 if s == r + 2 else 2; gamma = 0 if s == r + 2 else 3
    else:                               # sub-maximal: alpha = r-1 (k = r-2-c), beta = r+1 (leading term if s = r+1, else gamma xi^(r-c))
        k = r - 2 - c; kp = r - c; gamma = 0 if s == r + 1 else 3
    if k > e - 1 or (gamma != 0 and kp > e - 1): return None
    w = xi^c; m = xi^k; b0 = xi^e + gamma * xi^kp
    p = xi^r - 1; roots = [z for z, _ in p.roots(K)]
    B = -(w*m).integral(); A = -(w*b0).integral()
    Bv = [K(B(z)) for z in roots]; Av = [K(A(z)) for z in roots]
    if len(set(Bv)) < r: return False
    return all(matrix(K, [[1,Bv[i],Av[i]],[1,Bv[j],Av[j]],[1,Bv[l],Av[l]]]).det() != 0 for i in range(r) for j in range(i+1,r) for l in range(j+1,r))
bad = []; n = 0
for r in range(2, 10):
    for s in range(r + 1, 16):
        for c in range(0, r):
            if (c, s) == (r - 1, r + 1): continue
            ok = witness(r, s, c); n += 1
            if ok is not True: bad.append((r, s, c, ok))
print(f"cells checked: {n}; failures: {bad}")

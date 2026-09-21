# Note 37: enumerate vertical singular configurations (branch types at the critical points of p) for small coprime (r, s) and test the
# exact criterion (note 34) and rigidity (L_0 = C[p]_{<= s-1}) of the fixed-p stratum. At a critical point c of p of multiplicity mu
# (p - p(c) = t^(mu+1) with branch parameter t), q(xi(t)) = sum_j b_j t^j; the type is fixed by the first K indices j not divisible by
# mu+1 with b_j = 0 (K = number of imposed conditions). b_j is linear in the Taylor coefficients of q at c. Configurations: a partition of
# r-1 into critical multiplicities with rational critical points, and a number K_i >= 0 of conditions at each critical point (K_i = 1: cusp
# for mu = 1; K_i = 2: A_4 for mu = 1, E_6 for mu = 2; ...). Ordinary nodes are free. Output: dim L_0, criterion verdict, rigidity, weight.
import itertools, sys
S.<xi> = QQ[]; K_ = QQbar
R.<t> = PowerSeriesRing(QQ, default_prec=40)
def branch_coeffs_linear(p, c, mu, jmax):
    # returns for each j <= jmax the linear functional on q (as list of (i, coeff) meaning coeff * q^(i)(c)/i!) giving b_j
    # solve p(c + y) - p(c) = t^(mu+1) for y as a series in t: p(c+y) - p(c) = a y^(mu+1) (1 + ...), so y = t * a^(-1/(mu+1)) * (...)
    P = S(p(xi + c) - p(c)); coeffs = P.list()   # P = sum_{i >= mu+1} coeffs[i] y^i
    a = coeffs[mu + 1]
    if a <= 0 or not QQ(a).is_square() and mu + 1 == 2:  # need a rational (mu+1)-th root for exactness; rescale t instead:
        pass
    # work with u = y and solve P(u) = t^(mu+1) via Newton in the ring of series in t with rational root of a: we avoid roots of a by
    # setting t^(mu+1) := P(u)/a, i.e. use the parameter s = a^(1/(mu+1)) t; the conditions b_j = 0 are invariant under scaling t.
    # So solve P(u)/a = tau^(mu+1), u = tau * (1 + ...): Newton iteration on the series.
    Q = [QQ(x) / a for x in coeffs]                  # P/a = u^(mu+1) + Q[mu+2] u^(mu+2) + ...
    u = t
    for _ in range(8):
        # f(u) = sum Q[i] u^i - t^(mu+1); Newton: u -= f(u)/f'(u)
        f = sum(Q[i] * u^i for i in range(mu + 1, len(Q))) - t^(mu + 1)
        fp = sum(i * Q[i] * u^(i - 1) for i in range(mu + 1, len(Q)))
        u = u - f / fp
    upow = [R(1)]
    for i in range(1, jmax + 1): upow.append(upow[-1] * u)
    funcs = {}
    for j in range(1, jmax + 1):
        funcs[j] = [(i, upow[i][j]) for i in range(1, jmax + 1) if upow[i][j] != 0]   # b_j = sum_i (q^(i)(c)/i!) * [t^j] u^i
    return funcs
def stratum(p, s, config):
    # config: list of (c, mu, K); conditions b_j = 0 for the first K indices j >= 1 with j % (mu+1) != 0
    funcs = []
    for c, mu, Kc in config:
        js = [j for j in range(1, 60) if j % (mu + 1) != 0][:Kc]
        if not js: continue
        bl = branch_coeffs_linear(p, c, mu, max(js))
        for j in js: funcs.append([(i, c, coef / factorial(i)) for i, coef in bl[j]])   # coef * q^(i)(c)/i!
    n = s
    def row(f): return [sum(cf * (xi^k).derivative(i)(x) for i, x, cf in f) for k in range(n)], sum(cf * (xi^s).derivative(i)(x) for i, x, cf in f)
    if not funcs: return S(0), [S(list(e)) for e in identity_matrix(QQ, n)]
    M = matrix(QQ, [row(f)[0] for f in funcs]); rhs = vector(QQ, [-row(f)[1] for f in funcs])
    try: part = M.solve_right(rhs)
    except ValueError: return None
    return S(list(part)), [S(list(k)) for k in M.right_kernel().basis()]
def criterion(p, s, qstar, ker, u0s=(-7, -2, 1/3, 5, 11)):
    r = p.degree()
    for u0 in u0s:
        pu = p - QQ(u0)
        if not pu.is_squarefree(): continue
        roots = [z for z, _ in pu.roots(K_)]
        E = matrix(K_, [[K_(q(z)) for z in roots] for q in [qstar] + [qstar + m for m in ker]])
        E0 = matrix(K_, [[K_(m(z)) for z in roots] for m in ker])   # directions only (separation of pairs)
        sep = all(any(E0[a, i] != E0[a, j] for a in range(E0.nrows())) for i in range(r) for j in range(i+1, r))
        if sep and all(E.matrix_from_columns([i, j, k]).rank() == 3 for i in range(r) for j in range(i+1, r) for k in range(j+1, r)): return True
    return False
def rigid(p, s, ker):
    # L_0 = C[p]_{<= s-1} ?  compare dimensions (C[p]_{<= s-1} subset L_0 always)
    return len(ker) == (s - 1) // p.degree() + 1
if len(sys.argv) > 3:
    # member mode: sage vertical_config_enumerator.sage r s "mus" "Ks" -> build q_* of the stratum, report Tjurina data and the certified group
    import re, time
    r, s = int(sys.argv[1]), int(sys.argv[2]); mus = eval(sys.argv[3]); Ks = eval(sys.argv[4]); cs = [0, 1, -1, 2, -2, 3][:len(mus)]
    p = prod((xi - c)^m for c, m in zip(cs, mus)).integral(); qp, ker = stratum(p, s, list(zip(cs, mus, Ks)))
    # generic member: q_* plus a random combination of directions (to avoid extra coincidences)
    import random; random.seed(int(3)); q = xi^s + qp + sum((random.randint(-3, 3) * m for m in ker), S(0))
    Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]; F = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
    J = Rr.ideal([F, F.derivative(u), F.derivative(v)]); L = J.vector_space_dimension() if J.dimension() == 0 else -1
    print(f"member p={p} q={q}; deg F={F.degree()} squarefree={F.is_squarefree()} Tjurina={L} local={sorted(Q.vector_space_dimension() for Q in J.primary_decomposition())}")
    C = Curve(F); t0 = time.time(); G = C.fundamental_group(); print(f"group: {G.ngens()} gens {len(G.relations())} rels, AbelianInvariants {G.gap().AbelianInvariants()}, {time.time()-t0:.0f}s")
    if G.ngens() > 1:
        li = G.gap().LowIndexSubgroupsFpGroup(6); print("subgroup classes of index <= 6:", len(li), "(Z has 6)")
    Gf = C.fundamental_group(simplified=False); name = f"rigid_{r}_{s}_" + "".join(map(str, mus)) + "_" + "".join(map(str, Ks))
    rels = [re.sub(r'x(\d+)', lambda m: 'F.'+str(int(m.group(1))+1), str(rel)) for rel in Gf.relations()]
    open(f"G_{name}_full.g", "w").write(f"F := FreeGroup({Gf.ngens()});;\nrels := [ " + ", ".join(rels) + " ];;\nG := F/rels;;\n"); print("exported", f"G_{name}_full.g")
    sys.exit(0)
rmax, smax = int(sys.argv[1]), int(sys.argv[2])
pts = [0, 1, 3, -2, 5, 7]   # generic (non-symmetric) critical points: p indecomposable with S_r monodromy
for r in range(3, rmax + 1):
    for s in range(r + 1, smax + 1):
        if gcd(r, s) != 1: continue
        delta = (r - 1) * (s - 1) // 2
        for part in Partitions(r - 1):
            mus = list(part); cs = pts[:len(mus)]
            pprime = prod((xi - c)^m for c, m in zip(cs, mus)); p = pprime.integral()
            maxK = [ (s - 1) for _ in mus ]
            for Ks in itertools.product(*[range(0, 6) for _ in mus]):
                if sum(Ks) == 0: continue
                config = list(zip(cs, mus, Ks))
                # skip configurations exceeding the delta budget crudely: each condition costs >= 1 delta beyond the mu(mu+1)/2 ... (not enforced)
                st = stratum(p, s, config)
                if st is None: print(f"({r},{s}) mus={mus} K={Ks}: EMPTY", flush=True); continue
                qp, ker = st; qstar = xi^s + qp
                cr = criterion(p, s, qstar, ker); rg = rigid(p, s, ker)
                D = sum(Kc + 1 for c, mu, Kc in config if Kc > 0)
                tag = "Z (criterion)" if cr else ("RIGID -> candidate nonabelian" if rg else "no certificate, not rigid")
                if not cr or rg: print(f"({r},{s}) crit-mults={mus} conditions K={Ks} dim L_0={len(ker)} D={D} s-r={s-r}: {tag}", flush=True)

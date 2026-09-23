lin = load('lin.sobj')
Efactors_all = load('Efactors_all.sobj')
allpolys = list(Efactors_all) + [lin]
primes = [1009, 2003, 5003]
Q = allpolys[0].parent()  # s,m,k,X
s,m,k,X = Q.gens()
results = []
for idx, f in enumerate(allpolys):
    f = Q(f)
    row = {"idx": idx, "totdeg": f.total_degree(), "deg_smk": [f.degree(v) for v in (s,m,k)]}
    patt = []
    for p in primes:
        R = PolynomialRing(GF(p), 4, 's,m,k,X')
        S,M,Kk,XX = R.gens()
        fp = f.change_ring(GF(p))  # reduce coefficients mod p, same ring structure
        fac = fp.factor()
        degs = sorted([ff.total_degree() for ff,e in fac for _ in range(e)])
        patt.append(degs)
    row["patt_mod_p"] = patt
    results.append(row)
    print(idx, row)
save(results, 'absirr_results.sobj')

E13 = load('E13_final.sobj')
Q = E13[0].parent(); s,m,k,X = Q.gens()
primes = [1009, 2003, 5003, 10007]
results = []
for idx, f in enumerate(E13):
    row = {"idx": idx, "totdeg": f.total_degree(), "deg_smk": [f.degree(v) for v in (s,m,k)]}
    patt = []
    for p in primes:
        fp = f.change_ring(GF(p))
        fac = fp.factor()
        degs = sorted([ff.total_degree() for ff,e in fac for _ in range(e)])
        patt.append(degs)
    row["patt"] = patt
    results.append(row)
    print(idx, row["totdeg"], row["deg_smk"], patt)
save(results, 'E13_absirr.sobj')

Efactors_all = load('Efactors_all.sobj')  # 12 distinct from resultants/discriminants
Q = Efactors_all[0].parent()
s,m,k,X = Q.gens()
lc = 6*s^3 + 6*s*m - k
allpolys = list(Efactors_all) + [lc]
print("total count:", len(allpolys))
# dedupe again up to scalar just in case lc coincides with something
seen = {}
for f in allpolys:
    key = f/f.lc()
    seen[key] = seen.get(key,0)+1
print("distinct up to scalar:", len(seen))
save(list(seen.keys()), 'E13_final.sobj')
for f in seen:
    print([f.degree(v) for v in (s,m,k)], f.total_degree())

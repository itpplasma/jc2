Eparts = load('Eparts.sobj')
allf = []
for name, lst in Eparts.items():
    for f,e in lst:
        allf.append(f)
# normalize sign (make leading coeff by lex positive) and dedupe as sets (up to scalar)
def normal(f):
    f = f/f.lc() if f.lc()!=0 else f
    return f
seen = {}
for f in allf:
    key = f/f.lc()
    seen[key] = seen.get(key,0)+1
print("distinct polys (up to scalar):", len(seen))
for k in seen: print(" mult", seen[k], " deg(s,m,k)=", [k.degree(v) for v in k.parent().gens()[:3]], " nterms", len(k.monomials()))
save(list(seen.keys()), 'Efactors_all.sobj')

import sys, collections, wk_enum as w
d = int(sys.argv[1]); maxc = int(sys.argv[2])
r = w.analyse(d, maxc)
summ = collections.Counter()
for x in r:
    key = (x['lat'], x['o'], tuple(x['cones']), x['H1rank'], tuple(x['tors']), x['lam'], x['q'], x['lam_dot_h1'])
    summ[key] += 1
print("d=%d maxc=%d covers=%d distinct=%d" % (d, maxc, len(r), len(summ)))
for k, v in sorted(summ.items(), key=lambda kv: str(kv[0])):
    lat, o, cones, rk, tors, lam, q, p1 = k
    print("  lat=%s o=%d cones=%s H1=Z^%d+%s lam=%s q=%s q%%13=%s |lam.h1~|=%s  x%d" % (lat, o, list(cones), rk, list(tors), lam, q, (q % 13 if q is not None else None), p1, v))

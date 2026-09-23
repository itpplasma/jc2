# Exceptional set E in the (b,e0) plane: images of the exceptional t-roots (from lc_sage/lc_gp), deduplicated.
from sage.all import *
R = PolynomialRing(QQ,'t'); t = R.gen()
data = {'mt': (-t**2-QQ(4)/3, t**3/2, [t,3*t-2,3*t+2,3*t**2-4,3*t**2-2,3*t**2+1,3*t**2+2,3*t**2+4,9*t**2+4,15*t**2+4]),
        'n1': (-1-t**2, -t*(1+t**2)/2, [t-1,t,t+1,t**2+1,3*t**2-1,3*t**2+1,5*t**2+1,9*t**2+1]),
        'n2': (-2-2*t**2, -t*(1+t**2), [t-1,t,t+1,t**2+1,2*t**2+1,3*t**2-1,3*t**2+1,3*t**2+2])}
pts = {}
for nm,(b,e,fs) in data.items():
    for p in fs:
        for r,_ in p.roots(QQbar):
            P = (b(r), e(r)); pts.setdefault(P, set()).add(nm)
    print(nm, "number of E points:", len({P for P in pts if nm in pts[P]}))
print("union size:", len(pts))
for P,s in sorted(pts.items(), key=lambda kv: (float(kv[0][0].real()), str(kv[1]))):
    if len(s) > 1: print("shared", sorted(s), "b =", P[0].radical_expression() if P[0] in QQ else P[0], "e0^2 =", (P[1]**2).radical_expression())
# control: which E points lie on b=-2/3, and their 27 e0^2
print("b=-2/3 points:", sorted({str((27*P[1]**2).radical_expression()) + str(sorted(s)) for P,s in pts.items() if P[0] == -QQ(2)/3}))

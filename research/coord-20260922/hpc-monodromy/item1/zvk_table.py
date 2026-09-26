# Point table shared by zvk_points.sage and localbm_points.sage (Sage objects).
from sage.all import *

def points():
    R = PolynomialRing(QQ, 't'); t = R.gen()
    data = {'mt': (-t**2-QQ(4)/3, t**3/2, [t,3*t-2,3*t+2,3*t**2-4,3*t**2-2,3*t**2+1,3*t**2+2,3*t**2+4,9*t**2+4,15*t**2+4]),
            'n1': (-1-t**2, -t*(1+t**2)/2, [t-1,t,t+1,t**2+1,3*t**2-1,3*t**2+1,5*t**2+1,9*t**2+1]),
            'n2': (-2-2*t**2, -t*(1+t**2), [t-1,t,t+1,t**2+1,2*t**2+1,3*t**2-1,3*t**2+1,3*t**2+2])}
    pts = {}
    for nm in sorted(data):
        b, e, fs = data[nm]
        for p in fs:
            for r, _ in p.roots(QQbar):
                P = (QQbar(b(r)), QQbar(e(r)))
                pts.setdefault(P, set()).add(nm)
    L = sorted(pts.items(), key=lambda kv: (float(kv[0][0].real()), float(kv[0][0].imag()),
                                              float(kv[0][1].real()), float(kv[0][1].imag())))
    L = [(P, '+'.join(sorted(s))) for P, s in L if not (P[0] == 0 and P[1] == 0)]
    L.append(((QQbar(-5), QQbar(5)), 'Z2pt'))
    L.append(((QQbar(-16)/3, QQbar(4)), 'Z2pt'))
    return L


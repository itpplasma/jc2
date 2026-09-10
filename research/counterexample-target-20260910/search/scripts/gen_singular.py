"""Emit a Singular script computing a comprehensive Groebner system (grobcov)
for the ideal (P_x,P_y) with the interior coefficients as parameters."""
import sys, sympy as sp
from sector import build

def emit(alpha, beta, p, out):
    d = build(alpha, beta, p)
    x, y, P = d['x'], d['y'], d['P']
    Px = sp.expand(sp.diff(P, x)); Py = sp.expand(sp.diff(P, y))
    pars = ",".join(str(d['cs'][k]) for k in d['free'])
    def s(e):
        return str(e).replace('**','^')
    L = []
    L.append('LIB "grobcov.lib";')
    L.append('option(redSB);')
    L.append('ring R = (0,%s),(x,y),dp;' % pars)
    L.append('poly Px = %s;' % s(Px))
    L.append('poly Py = %s;' % s(Py))
    L.append('ideal I = Px,Py;')
    L.append('def G = grobcov(I);')
    L.append('"NSEGMENTS: "+string(size(G));')
    L.append('int k;')
    L.append('for(k=1;k<=size(G);k++){ "=== SEGMENT "+string(k); "BASIS:"; G[k][1]; "LPP:"; G[k][2]; "SET:"; G[k][3]; }')
    L.append('"DONE";')
    L.append('exit;')
    open(out,'w').write("\n".join(L)+"\n")
    print("wrote", out, "ambient", d['N'])
    print("Px =", Px)
    print("Py =", Py)

if __name__ == '__main__':
    a,b,p = int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    emit(a,b,p, sys.argv[4])

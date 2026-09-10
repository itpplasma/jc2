"""Variant of gen_decomp: choose characteristic, and optionally only dimension.
Also allows extra equations (branch conditions) and extra saturations."""
import sys
import sympy as sp
from gen_decomp import Rcoeffs, sing


def emit(alpha, beta, p, k, out, char=0, dimonly=False, extra=(), extranz=()):
    A, B, names, co, Px, Py = Rcoeffs(alpha, beta, p)
    ms = sorted(co)
    L = ['LIB "primdec.lib";', 'option(redSB);',
         'ring RR = %d,(%s),dp;' % (char, ','.join(names))]
    gens = ['(%s)' % sing(co[m]) for m in ms if m != k] + ['(%s)' % sing(e) for e in extra]
    L.append('ideal J = %s;' % ','.join(gens))
    L.append('poly h = %s;' % sing(co[k]))
    for i, e in enumerate(extranz):
        L.append('poly hx%d = %s;' % (i, sing(e)))
    L.append('list ss = sat(J,h);')
    L.append('ideal Js = ss[1];')
    for i in range(len(extranz)):
        L.append('ss = sat(Js,hx%d);' % i)
        L.append('Js = ss[1];')
    L.append('ideal Jg = std(Js);')
    L.append('"SATDIM: "+string(dim(Jg));')
    if not dimonly:
        L.append('list pr = minAssGTZ(Js);')
        L.append('"NPRIMES: "+string(size(pr));')
        L.append('int i;')
        L.append('for(i=1;i<=size(pr);i++){ "=== PRIME "+string(i)+" dim "+string(dim(std(pr[i]))); pr[i]; }')
    L.append('"DONE"; exit;')
    open(out, 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    a, b, p, k, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    char = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    dimonly = len(sys.argv) > 7 and sys.argv[7] == 'dimonly'
    emit(a, b, p, k, out, char, dimonly)

# Print the class-specific linear relations of lr.py (set s2 or s1) on one class, in echelon form.
# usage: python3 lr_show.py SET e d sign
import sys, mpmath
from wtools import *
from wtools import _gram_spectrum
name, e, d, sg = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
src = open('lr.py').read()
exec(src[src.index('def gens('):src.index('out = {}')].replace("classes(d)['+'][0]", "classes(d)[sg][0]"))
names = {'s2': ['u', 'ub', 'a', 'ab', 'Du', 'Dub', 'Da', 'Dab', 'D2u', 'D2ub', 'D2a', 'D2ab'],
         's1': ['u', 'ub', 'a', 'ab', 'Du', 'Dub', 'Da', 'Dab']}[name]
spec, nr, nc, dr, nul = _gram_spectrum(rows_for(classes(d)[sg]), nunk, vectors=True)
M = [[x for x in v] for v in nul]
rI = 0
for cidx in range(nunk - 1, -1, -1):
    piv = max(range(rI, len(M)), key=lambda i: abs(M[i][cidx]), default=None)
    if piv is None or abs(M[piv][cidx]) < mpmath.mpf(10) ** (-80): continue
    M[rI], M[piv] = M[piv], M[rI]
    p = M[rI][cidx]; M[rI] = [x / p for x in M[rI]]
    for i in range(len(M)):
        if i != rI: f = M[i][cidx]; M[i] = [x - f * y for x, y in zip(M[i], M[rI])]
    rI += 1
    if rI == len(M): break
for v in M:
    terms = []
    for i, nm in enumerate(names):
        cs = [v[i * (e + 1) + m] for m in range(e + 1)]
        if max(abs(x) for x in cs) > mpmath.mpf(10) ** (-60):
            terms.append('[' + ' '.join(mpmath.nstr(x.real, 6) if abs(x.imag) < 1e-50 else mpmath.nstr(x, 6) for x in cs) + '] ' + nm)
    print('  0 = ' + ' + '.join(terms))

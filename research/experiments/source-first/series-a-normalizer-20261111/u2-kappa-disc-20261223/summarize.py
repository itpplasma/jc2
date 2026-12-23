# Per kappa: number of solutions per pattern of zero radii of U (v_2(r), multiplicity) and (U2), from the
# kappa_padic.py logs. usage: python3 summarize.py logs/kappa_*_d7.log
import re, sys
from fractions import Fraction
from collections import Counter
rows = []
for path in sys.argv[1:]:
    head = open(path).readline()
    m = re.search(r"kappa = (\S+) \(v_2 = (-?\d+)\)", head)
    if not m:
        continue
    kap, v = m.group(1), int(m.group(2))
    pat, cur, summ = Counter(), None, ''
    for line in open(path):
        mm = re.search(r"factor of degree (\d+)", line)
        if mm:
            cur = int(mm.group(1)); continue
        mm = re.search(r"zeros \(v\(r\), mult\): U (\[[^\]]*\]).*\(U2\) (\w+)", line)
        if mm and cur:
            z = mm.group(1).replace("'", '').replace('[', '').replace(']', '').replace('), (', ') (')
            pat[(z, mm.group(2))] += cur; cur = None
        if line.startswith('SUMMARY'):
            summ = line
    if not summ:
        continue
    nfail = sum(n for (z, ok), n in pat.items() if ok != 'holds')
    rows.append((v, float(Fraction(kap)), kap, sum(pat.values()), nfail, pat))
rows.sort(key=lambda r: (-r[0], r[1]))
print('| kappa | v_2(kappa) | solutions | (U2) fails on | U zero radii (v_2(r), mult): number of solutions |')
print('|---|---|---|---|---|')
for v, _, kap, n, nf, pat in rows:
    cell = '<br>'.join('%s: %d%s' % (z, c, '' if ok == 'holds' else ' **(U2) fails**')
                       for (z, ok), c in sorted(pat.items(), key=lambda t: -t[1]))
    print('| %s | %d | %d | %d | %s |' % (kap, v, n, nf, cell))

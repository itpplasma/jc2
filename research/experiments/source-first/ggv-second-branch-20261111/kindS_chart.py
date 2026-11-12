# Chart mu1 = 1 of the kind-S conditions (q''(0) free): is the ideal the unit ideal?
# 1 in I + (mu1 - 1)  <=>  mu1^N in I for some N (I weighted homogeneous)  <=>  no solution with mu1 != 0.
# usage: python3 kindS_chart.py n char timeout [ordering: dp|wp] [algorithm: std|slimgb] [extra: 'mu2=1' to add mu2-1]
import sys, subprocess, time
from kindS_conditions import conditions
n = int(sys.argv[1]); char = int(sys.argv[2]); tmo = sys.argv[3]
ordr = sys.argv[4] if len(sys.argv) > 4 else 'dp'; alg = sys.argv[5] if len(sys.argv) > 5 else 'std'
S, names, wts, a, conds = conditions(n)
rest = [v for v in names if v != 'mu1']; rw = [w for v, w in zip(names, wts) if v != 'mu1']
o = 'dp' if ordr == 'dp' else 'wp(%s)' % ','.join(map(str, rw))
prog = 'ring R=%d,(%s),%s;\noption(redSB);\n' % (char, ','.join(rest), o)
prog += 'poly mu1=1;\nideal I=\n' + ',\n'.join(str(f * f.denominator()) for f in conds) + ';\n'
prog += 'ideal G=%s(I);\nprintf("GB size %%s, first element %%s", size(G), G[1]);\nquit;\n' % alg
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d chart mu1=1 over %s, %s, %s: %s (exit %d, %.1fs)' % (n, 'QQ' if char == 0 else 'GF(%d)' % char, o, alg,
      out[:300] or 'no result', pr.returncode, time.time() - t0), flush=True)

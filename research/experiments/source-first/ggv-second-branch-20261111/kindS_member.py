# Is mu1^N in the ideal I of the kind-S conditions (q''(0) free)?  Weighted-homogeneous standard basis in Singular
# up to weight 2N decides membership in weight 2N exactly (char 0) or modulo p (evidence only).
# usage: python3 kindS_member.py n Nmax [char] [timeout] [c2free 1/0] [extra Singular ideal generators]
import sys, subprocess, time
from kindS_conditions import conditions
n = int(sys.argv[1]); Nmax = int(sys.argv[2])
char = int(sys.argv[3]) if len(sys.argv) > 3 else 0
tmo = sys.argv[4] if len(sys.argv) > 4 else '110'
c2free = (sys.argv[5] != '0') if len(sys.argv) > 5 else True
S, names, wts, a, conds = conditions(n, c2free=c2free)
prog = 'ring R=%d,(%s),wp(%s);\noption(redSB); degBound=%d;\n' % (char, ','.join(names), ','.join(map(str, wts)), 2 * Nmax)
prog += 'ideal I=\n' + ',\n'.join(str(f * f.denominator()) for f in conds) + ';\n'
prog += 'ideal G=std(I);\nint N; int found=0;\nfor(N=1;N<=%d;N++){ if(found==0){ if(reduce(mu1^N,G)==0){found=N;} } }\n' % Nmax
prog += 'printf("basis %%s elements; smallest N<=%d with mu1^N in I: %%s", size(G), found);\nquit;\n' % Nmax
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d, q\'\'(0) %s, vars %s weights %s, over %s: %s (exit %d, %.1fs)' % (n, 'free' if c2free else '= 0', names, wts,
      'QQ' if char == 0 else 'GF(%d) [evidence only]' % char, out or 'no result', pr.returncode, time.time() - t0))

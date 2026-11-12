# The locus mu1 = 0 of the kind-S conditions (q''(0) free): minimal associated primes of I + (mu1) (and of I + (mu2)).
# usage: python3 kindS_mu1zero.py n char var timeout
import sys, subprocess, time
from kindS_conditions import conditions
n = int(sys.argv[1]); ch = sys.argv[2]; var = sys.argv[3]; tmo = sys.argv[4]
S, names, wts, a, conds = conditions(n)
gens = ',\n'.join(str(f * f.denominator()) for f in conds)
prog = 'LIB "primdec.lib";\nring R=%s,(%s),wp(%s);\nideal I=%s;\nideal J=std(I+ideal(%s));\n' % (ch, ','.join(names), ','.join(map(str, wts)), gens, var)
prog += 'printf("Krull dim of I+(%s): %%s", dim(J));\nlist L=minAssGTZ(J);\nint i; for(i=1;i<=size(L);i++){printf("prime %%s: %%s", i, string(L[i]));}\nquit;\n' % var
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d, I+(%s) over %s: %s (exit %d, %.1fs)' % (n, var, 'QQ' if ch == '0' else 'GF(%s)' % ch, out[:2500] or 'no result', pr.returncode, time.time() - t0), flush=True)

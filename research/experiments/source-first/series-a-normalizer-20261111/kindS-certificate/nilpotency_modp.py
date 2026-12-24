# Evidence modulo p for a chain of small certificates: for the ideal I of the second-kind conditions
# (kindS_weighted.py) plus the variables of each prefix of CHAIN, Singular's std modulo p gives the Krull
# dimension and, for every remaining variable v, the least k with v^k in the ideal (k * weight(v) <= WMAX).
# v^k in I + (z_1..z_j) over QQ, proved for each step by a Macaulay certificate, gives V(I) in {mu1 = 0}
# with matrices at lower weight and in fewer variables than one certificate for mu1^27 in I.
# usage: sage -python nilpotency_modp.py n p WMAX timeout_seconds [CHAIN, e.g. mu2,c2] [--free-c2]
import sys, os, subprocess, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kindS_weighted import conditions

free_c2 = '--free-c2' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
n, p, wmax, tmo = int(args[0]), int(args[1]), int(args[2]), args[3]
chain = args[4].split(',') if len(args) > 4 and args[4] else []
S, wts, names, conds = conditions(n, free_c2=free_c2)
w = dict(zip(names, wts))
prog = 'ring R=%d,(%s),wp(%s);\noption(redSB);\n' % (p, ','.join(names), ','.join(map(str, wts)))
prog += 'ideal I=\n' + ',\n'.join(str(f * f.denominator()) for f in conds) + ';\nideal G; int k;\n'
for j in range(len(chain) + 1):
    pre = chain[:j]
    prog += 'G=std(I%s);\n' % ''.join('+%s' % z for z in pre)
    prog += 'printf("I + (%s): %%s basis elements, largest weight %%s, Krull dimension %%s", size(G), deg(G[size(G)]), dim(G));\n' % ','.join(pre)
    for v in names:
        if v in pre:
            continue
        K = wmax // w[v]
        prog += 'for (k = 1; k <= %d; k++) { if (reduce(%s^k,G)==0) { break; } }\n' % (K, v)
        prog += 'if (k <= %d) { printf("  least k with %s^k in it: %%s (weight %%s)", k, k*%d); } else { printf("  %s^k not in it for k <= %d"); }\n' % (K, v, w[v], v, K)
prog += 'quit;\n'
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
print('n = %d%s, modulo %d (evidence only), chain %s:' % (n, ', c2 free' if free_c2 else '', p, chain or '-'))
print('\n'.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//')) or 'no result')
print('exit %d, %.0f s' % (pr.returncode, time.time() - t0), flush=True)

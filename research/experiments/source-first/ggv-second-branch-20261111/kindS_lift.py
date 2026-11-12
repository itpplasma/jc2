# Inputs of the lifting criterion (result.md, Proposition L) for the kind-S conditions (q''(0) free).
# Trivial solutions: line L = {mu1 = a3 = c_i = 0} (P = x Q), point z0 = [mu2 = 1];
# line C = {mu1 = mu2 = 0, c_i = 0 (i != 3), a3 = -c3} (q = 2 + c3 y^3, A = -q^2/4, n >= 2), point zeta = [c3 = 1, a3 = -1].
# Steps (one Singular run each; p < 2^29 so that primdec works; the integer generators are reduced mod p):
#  A      (mod p) Krull dimension of the weighted-homogeneous ideal I_p + (mu2, c3) (n >= 2) or I_p + (mu2) (n = 1);
#         0 means: every nonzero solution mod p has mu2 != 0 or c3 != 0.
#  C      (mod p) chart c3 = 1 centred at a3 = -1: every variable nilpotent (support = {zeta}) and m_p(zeta) = vdim.
#  Z      (char p or 0) length of the local ring at z0 (chart mu2 = 1) by Mora's local standard basis, local
#         ordering ws(-6,-2,-2,-3,...,-(n+1)) on (a3, mu1, c2, ..., c_{n+1}).  Over QQ this is m_0(z0) exactly.
#  Tz, Tzeta  (char p or 0) d(M) = dim k[u]/(I + m^(M+1)) at z0 resp. zeta (global ordering dp; the ideal is
#         m-primary).  Over QQ, d(M) <= m_0 (lower bound used in Proposition L).
# usage: python3 kindS_lift.py n step char M timeout
import sys, subprocess, time
from kindS_conditions import conditions
n = int(sys.argv[1]); step = sys.argv[2]; ch = int(sys.argv[3]); M = int(sys.argv[4]); tmo = sys.argv[5]
S, names, wts, a, conds = conditions(n)
if ch:
    assert all(f.denominator() % ch != 0 for f in conds)
gens = ',\n'.join(str(f * f.denominator()) for f in conds)
nil = 'int m=vdim(G); int i; int ok=1;\nfor(i=1;i<=nvars(R);i++){ if(reduce(var(i)^m,G)!=0){ok=0;} }\n'
zrest = ['a3', 'mu1'] + ['c%d' % i for i in range(2, n + 2)]
zw = [6, 2] + list(range(2, n + 2))
crest = [v for v in names if v != 'c3']
cmap = ','.join(('a3-1' if v == 'a3' else v) for v in crest)
chead = 'ring R0=%d,(%s),dp;\npoly c3=1;\nideal I0=%s;\n' % (ch, ','.join(crest), gens)
if step == 'A':
    extra = 'mu2,c3' if n >= 2 else 'mu2'
    prog = 'ring R=%d,(%s),wp(%s);\nideal I=%s;\nideal G=std(I+ideal(%s));\nprintf("Krull dim of I+(%s) = %%s", dim(G));\n' % (
        ch, ','.join(names), ','.join(map(str, wts)), gens, extra, extra)
elif step == 'C':
    prog = chead + 'ring R=%d,(%s),dp;\nmap phi=R0,%s;\nideal G=std(phi(I0));\n' % (ch, ','.join(crest), cmap) + nil
    prog += 'printf("chart c3=1 at a3=-1: vdim = m(zeta) = %s; every variable nilpotent (support = {zeta}): %s", m, ok);\n'
elif step == 'Z':
    prog = 'ring R=%d,(%s),ws(%s);\npoly mu2=1;\nideal I=%s;\nideal G=std(I);\nprintf("length of the local ring at z0: %%s", vdim(G));\n' % (
        ch, ','.join(zrest), ','.join('-%d' % w for w in zw), gens)
elif step == 'Tz':
    prog = 'ring R=%d,(%s),dp;\npoly mu2=1;\nideal I=%s;\nideal G=std(I+maxideal(%d));\nprintf("d(%d) at z0 = %%s", vdim(G));\n' % (
        ch, ','.join(zrest), gens, M + 1, M)
elif step == 'Tzeta':
    prog = chead + 'ring R=%d,(%s),dp;\nmap phi=R0,%s;\nideal G=std(phi(I0)+maxideal(%d));\nprintf("d(%d) at zeta = %%s", vdim(G));\n' % (
        ch, ','.join(crest), cmap, M + 1, M)
prog += 'quit;\n'
t0 = time.time()
pr = subprocess.run(['timeout', tmo, 'Singular', '-q'], input=prog, capture_output=True, text=True)
out = ' | '.join(l for l in pr.stdout.splitlines() if l.strip() and not l.startswith('//'))
print('n=%d step %s over %s: %s (exit %d, %.1fs)' % (n, step, 'QQ' if ch == 0 else 'GF(%d)' % ch, out or 'no result (timeout)',
      pr.returncode, time.time() - t0), flush=True)

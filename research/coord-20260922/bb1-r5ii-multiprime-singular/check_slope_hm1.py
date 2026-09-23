# Test the per-corner lens slope a = beta.h = (g L0 - 1)/e against the w9r1/w9r2 hM=1 survivor lists.
# Tuples are (A, g, D, |x|, r, s, e, mu) with D = |beta.h| (w9r1 s.4). Uses w9r2's own enumeration (runpy).
import runpy, io, contextlib, sys
from fractions import Fraction as F
p = '../w9r2-r5-hm1-exceptional-fibre-lens/check_lens_match.py'
buf = io.StringIO()
G = {}
src = open(p).read().replace('sys.exit(0 if ok else 1)', '')
with contextlib.redirect_stdout(buf):
    exec(compile(src, p, 'exec'), G)
for name in ('surv', 'lens_or', 'fin'):
    L = G[name]
    ok = [z for z in L if z[6] * z[2] == z[1] * (z[4] + z[5]) - 1]
    print(name, len(L), 'satisfy e*D == g*(r+s)-1:', len(ok), ok[:5])
# independent Seifert oracle on the w9r2 tuples: base relation and |H1|=1 hold for them (sanity: they are Seifert-consistent)
bad = 0
for (A, g, D, x, r, s, e, mu) in G['fin']:
    t = 0 if A == 1 else 1
    base = 1 + e - t + (F(1, A) if t else 0) == F(mu * (r + s), r * s)
    E = F(mu, r * s) - F(g, D)
    if not (base and A * D * abs(E) == 1): bad += 1
print('fin tuples failing base/H1 (expect 0):', bad)

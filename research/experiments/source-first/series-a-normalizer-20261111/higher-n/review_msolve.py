# Reviewer's chart test with msolve (own generator review_gen.py; original variables, msolve's grevlex).
# usage: python3 review_msolve.py p n [--planted] [--powers]      output -> review_msolve_*.log
# Unit ideal <=> the reduced Groebner basis printed by `msolve -g 2` is [1].
import sys, os, time, subprocess
from sage.all import GF
from review_gen import conditions
from review_singular import chart_polys, planted

WD = '/var/tmp/ert-claude/claude-1000/-home-ert-proj-jc2/17d64f8f-1676-4cb5-a2d1-5a03da97701c/scratchpad/msolve'
os.makedirs(WD, exist_ok=True)
CAP = '/home/ert/code/prompts/scripts/local-cap.sh'

def ms_unit(names, polys, p, tag, tmo=120):
    fn = os.path.join(WD, tag + '.ms'); out = os.path.join(WD, tag + '.out')
    if os.path.exists(out): os.remove(out)
    with open(fn, 'w') as fh:
        fh.write(','.join(names) + '\n%d\n' % p + ',\n'.join(str(f).replace(' ', '') for f in polys) + '\n')
    t0 = time.time()
    pr = subprocess.run(['timeout', str(tmo), CAP, '--mem', '8G', 'msolve', '-g', '2', '-t', '4', '-f', fn, '-o', out], capture_output=True, text=True)
    dt = time.time() - t0
    if pr.returncode != 0 or not os.path.exists(out):
        return 'FAILED rc=%d' % pr.returncode, dt
    body = [l.strip() for l in open(out) if not l.startswith('#') and l.strip()]
    return ('unit' if body == ['[1]:'] else 'proper (%d basis lines)' % len(body)), dt

if __name__ == '__main__':
    # --powers: replace b_i by b_i^(2i+1) and lam by lam^2 in the chart (a free, hence faithfully flat, ring
    # extension: 1 lies in the ideal before iff after); this only speeds up msolve's grevlex computation.
    p = int(sys.argv[1]); n = int(sys.argv[2]); pl = '--planted' in sys.argv; pw = '--powers' in sys.argv
    F = GF(p); assert p > 8 * n + 3
    R, gens = conditions(n, F, delta=(planted(n)[1] if pl else None))
    z = {x: 0 for x in R.gens()[:n]}
    print('n=%d p=%d%s%s b=0: c_(2n+2) mod p nonzero: %s' % (n, p, ' PLANTED CONTROL' if pl else '',
          ' (variables as powers b_i^(2i+1), lam^2)' if pw else '', gens[0].subs(z) != 0))
    tot = 0.0; ok = True
    for m in (range(1, n + 1) if not pl else [1]):
        names, polys = chart_polys(n, m, F, gens)
        if pw:
            Rm = polys[0].parent()
            ex = [2 * int(s[1:]) + 1 for s in names[:-1]] + [2]
            sub = Rm.hom([x**e for x, e in zip(Rm.gens(), ex)], Rm)
            polys = [sub(f) for f in polys]
        res, dt = ms_unit(names, polys, p, 'chart_n%d_m%d%s%s' % (n, m, '_planted' if pl else '', '_pw' if pw else '')); tot += dt
        ok = ok and res == 'unit'
        print('n=%d p=%d chart m=%d (%d variables): %s (%.1fs)' % (n, p, m, len(names), res, dt)); sys.stdout.flush()
    print('n=%d p=%d all tested charts unit: %s (total %.1fs)' % (n, p, ok, tot))

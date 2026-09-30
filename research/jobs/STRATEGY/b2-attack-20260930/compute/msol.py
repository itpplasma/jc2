import sympy as sp, sys, subprocess, time
from gen import system
def run(d, m3, target):
    eqs, vs = system(d, m3)
    t = sp.Symbol('tt')
    tv = sp.Symbol(target)
    eqs = eqs + [t*tv - 1]
    vs = vs + [t]
    names = ','.join(str(v) for v in vs)
    lines = [names, '0'] + [str(sp.expand(8*e)).replace('**', '^') + ',' for e in eqs]
    lines[-1] = lines[-1].rstrip(',')
    fn = f'ms_d{d}_m{m3}_{target}.in'
    open(fn, 'w').write('\n'.join(lines) + '\n')
    t0 = time.time()
    out = subprocess.run(['msolve', '-f', fn, '-o', fn + '.out', '-t', '4'], capture_output=True, text=True, timeout=3000)
    res = open(fn + '.out').read().strip()
    return res[:60], time.time() - t0
if __name__ == '__main__':
    d = int(sys.argv[1]); m3 = int(sys.argv[2]); target = sys.argv[3]
    print(d, m3, target, *run(d, m3, target), flush=True)

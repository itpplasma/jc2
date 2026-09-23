"""Drive Singular: build a .sing script from the sympy system, compute a
Groebner basis, then test c!=0 solvability via Rabinowitsch (adjoin t,
c*t-1) and report dimension of the c!=0 component."""
import sympy as sp, subprocess, sys, tempfile, os, time
from build_ideal import build_system

def to_singular_poly(expr):
    return sp.sstr(sp.expand(expr)).replace('**','^')

def run(name, k, timeout=115):
    eqs, varlist, S, A, B = build_system(name, k)
    varnames = [str(v) for v in varlist]
    t0 = time.time()
    lines = []
    lines.append(f'ring R = 0, ({",".join(varnames)},t), dp;')
    gens = [to_singular_poly(e) for e in eqs if e != 0]
    lines.append('ideal I = ' + ',\n  '.join(gens) + ';')
    lines.append('ideal G = groebner(I);')
    lines.append('int d0 = dim(G);')
    lines.append(f'ideal J = G, c*t - 1;')
    lines.append('ideal GJ = groebner(J);')
    lines.append('int is_unit = (size(reduce(1,GJ)) == 0);')
    lines.append('int dnz = -2;')
    lines.append('if (is_unit == 0) { dnz = dim(GJ); }')
    lines.append('print("RESULT is_unit=" + string(is_unit) + " dim_c0=" + string(d0) + " dim_cnz=" + string(dnz));')
    lines.append('exit;')
    script = '\n'.join(lines)
    with tempfile.NamedTemporaryFile('w', suffix='.sing', delete=False, dir='.') as f:
        f.write(script)
        fname = f.name
    try:
        out = subprocess.run(['timeout', str(timeout), 'Singular', '-q', fname],
                              capture_output=True, text=True, timeout=timeout+5)
        return out.stdout, out.stderr, time.time()-t0, fname
    except subprocess.TimeoutExpired:
        return '', 'TIMEOUT', time.time()-t0, fname

if __name__ == '__main__':
    name, k = sys.argv[1], int(sys.argv[2])
    out, err, dt, fname = run(name, k)
    print(f"# shape={name} k={k} time={dt:.1f}s script={fname}")
    print(out)
    if err.strip():
        print("STDERR:", err[-2000:])

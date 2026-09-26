import sympy as sp, subprocess, tempfile, time, sys
from cascade_layers import run, x, y, c

def to_sing(e):
    # clear denominators (scaling by a nonzero rational does not change
    # the vanishing locus) to avoid Singular's `poly^int / int` operator
    # precedence trap (x^2/3 parses as x^(2/3), not (x^2)/3).
    e = sp.together(sp.expand(e))
    num, den = sp.fraction(e)
    return sp.sstr(sp.expand(num)).replace('**', '^')

def solve(name, k, timeout=110):
    r = run(name, k, verbose=True)
    fp = r['free_params']
    ec = r['extra_constraints']
    if not ec:
        # no constraints at all beyond the linear layers: c is free (nonzero
        # choice trivially allowed, e.g. set all free params 0, c=1 works
        # iff the linear layers alone already realize any c -- check c is
        # among subs or free)
        return dict(status='SOLVABLE (no extra constraints; c free)', dim=len(fp),
                    free_params=fp, r=r)
    varnames = [str(v) for v in fp] + ['c']
    if not fp:
        # pure numeric constraints on c alone (or contradiction)
        vals = set()
        for e in ec:
            if e.free_symbols <= {c}:
                sol = sp.solve(sp.Eq(e,0), c)
                if not sol:
                    return dict(status='REFUTED (no free params, contradiction)', r=r)
            else:
                return dict(status='ERROR unexpected free symbols', r=r)
        return dict(status='depends', r=r)
    t0=time.time()
    lines=[f'ring R = 0, ({",".join(varnames)},t), dp;']
    gens=[to_sing(e) for e in ec]
    lines.append('ideal I = ' + ',\n '.join(gens) + ';')
    lines.append('ideal G = groebner(I);')
    lines.append('int d0 = dim(G);')
    lines.append('ideal J = G, c*t-1;')
    lines.append('ideal GJ = groebner(J);')
    lines.append('int is_unit = (size(reduce(1,GJ)) == 0);')
    lines.append('int dnz = -2;')
    lines.append('if (is_unit == 0) { dnz = dim(GJ); }')
    lines.append('print("RESULT is_unit=" + string(is_unit) + " dim_all=" + string(d0) + " dim_cnz=" + string(dnz));')
    lines.append('exit;')
    script='\n'.join(lines)
    fn=tempfile.NamedTemporaryFile('w',suffix='.sing',delete=False,dir='.').name
    open(fn,'w').write(script)
    try:
        out=subprocess.run(['timeout',str(timeout),'Singular','-q',fn],capture_output=True,text=True,timeout=timeout+5)
    except subprocess.TimeoutExpired:
        return dict(status='TIMEOUT', r=r, script=fn)
    dt=time.time()-t0
    return dict(status='RAN', stdout=out.stdout, stderr=out.stderr[-1500:], time=dt, script=fn, r=r)

if __name__=='__main__':
    name,k=sys.argv[1],int(sys.argv[2])
    res=solve(name,k)
    print(res.get('status'))
    if 'stdout' in res: print(res['stdout'])
    if res.get('stderr'): print('STDERR', res['stderr'])

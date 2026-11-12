# Independent review (computation lens): kind-S systems regenerated from the stated equations, no author code.
#   form 'E'   : (S) with mu3 = 2, q = 2 + c2 y^2 + ... + c_{n+1} y^{n+1} (c2 = q''(0)/2 FREE), A(0) = -1, A'(0) = mu2,
#                a2 = -3 mu1/2 (order y^2), mu0 = -mu1 mu2/2 (order y^3), a_4..a_{2n+2} eliminated by the linear
#                recursion, conditions = coefficients of y^{2n+3} .. y^{4n+4} of (S) for deg A <= 2n+2.
#   form 'Q'   : same, but a3..a_{2n+2} kept as unknowns, equations = coefficients y^4 .. y^{4n+4} of (S).
#   form 'RAW' : no reduction at all: [P,Q] = x^4 y + 2 x^3 + mu2 x^2 + mu1 x + mu0 with
#                P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y + x q + q0, unknown polynomial coefficients,
#                q(0) = 2, q'(0) and p2(0) unknown, p2'(0) = 0 (P -> P - tQ), p0(0) = q0(0) = 0 (constants drop out),
#                generous degree bounds deg q <= n+1, deg p2 <= n+2, deg p1, q0 <= 2n+3, p0 <= 3n+3.
# usage: python3 review_computation_systems.py FORM n ENGINE CHAR TASK [timeout]
#   ENGINE singular|m2|msolve ; TASK chart_mu1 | chart_mu2 | chart_c3 | member | jacrank | minprimes_mu1 | locz0 | loczeta | trunc_zeta M | trunc_z0 M
import sys, subprocess, time, os, tempfile
import sympy as sp

SCR = os.environ.get('SCR', tempfile.gettempdir())
y = sp.Symbol('y')

def S_poly(A, q, mu2, mu1, mu0, mu3=2):
    F = lambda p: p**4 - mu3*p**3 + mu2*y*p**2 - mu1*y**2*p + mu0*y**3
    p = sp.Symbol('p')
    Fpp = sp.diff(F(p), p, 2).subs(p, q/2)
    return sp.expand(2*y*A*sp.diff(A, y) - 3*A**2 + A/2*Fpp - 3*F(q/2))

def system(form, n):
    mu2, mu1 = sp.symbols('mu2 mu1')
    cs = list(sp.symbols('c2:%d' % (n + 2)))
    q = 2 + sum(c*y**(i + 2) for i, c in enumerate(cs))
    mu0 = -mu1*mu2/2
    if form in ('E', 'Q'):
        a3 = sp.Symbol('a3')
        if form == 'Q':
            ak = list(sp.symbols('a3:%d' % (2*n + 3)))
            A = -1 + mu2*y - sp.Rational(3, 2)*mu1*y**2 + sum(a*y**(i + 3) for i, a in enumerate(ak))
            Sx = sp.Poly(S_poly(A, q, mu2, mu1, mu0), y)
            eqs = [Sx.coeff_monomial(y**k) for k in range(4, 4*n + 5)]
            low = [Sx.coeff_monomial(y**k) for k in range(0, 4)]
            assert all(sp.expand(e) == 0 for e in low), low
            vars_ = [mu2, mu1] + cs + ak
            wts = [1, 2] + list(range(2, n + 2)) + list(range(3, 2*n + 3))
            return vars_, wts, [sp.expand(e) for e in eqs], q, A
        coeffs = {0: -1, 1: mu2, 2: -sp.Rational(3, 2)*mu1, 3: a3}
        for k in range(4, 2*n + 3):
            t = sp.Symbol('t')
            A = sum(coeffs[i]*y**i for i in coeffs) + t*y**k
            ck = sp.expand(S_poly(A, q, mu2, mu1, mu0)).coeff(y, k)
            lin = sp.expand(ck).coeff(t, 1); assert lin == -2*(k - 3), (k, lin)
            coeffs[k] = sp.expand(-(ck.subs(t, 0))/lin)
        A = sum(coeffs[i]*y**i for i in coeffs)
        Sx = sp.Poly(S_poly(A, q, mu2, mu1, mu0), y)
        assert all(sp.expand(Sx.coeff_monomial(y**k)) == 0 for k in range(0, 2*n + 3))
        eqs = [sp.expand(Sx.coeff_monomial(y**k)) for k in range(2*n + 3, 4*n + 5)]
        assert Sx.degree() <= 4*n + 4
        vars_ = [mu2, mu1, a3] + cs
        wts = [1, 2, 3] + list(range(2, n + 2))
        return vars_, wts, eqs, q, A
    # RAW
    x = sp.Symbol('x')
    mu0r = sp.Symbol('mu0')
    def poly(name, lo, hi):
        cf = list(sp.symbols('%s%d:%d' % (name, lo, hi + 1)))
        return cf, sum(c*y**(i + lo) for i, c in enumerate(cf))
    cq, qq = poly('q', 1, n + 1); qq = 2 + qq
    ex = 0 if os.environ.get('TIGHT') else 1       # TIGHT: deg p2 <= n+1, p1, q0 <= 2n+1, p0 <= 3n+1
    cb0 = sp.Symbol('b0'); cb, p2 = poly('b', 2, n + 1 + ex); p2 = cb0 + p2
    cr, p1 = poly('r', 0, 2*n + 1 + 2*ex)
    cs0, q0 = poly('s', 1, 2*n + 1 + 2*ex)
    ct, p0 = poly('t', 1, 3*n + 1 + 2*ex)
    P = x**3*y + x**2*p2 + x*p1 + p0
    Q = x**2*y + x*qq + q0
    j = x**4*y + 2*x**3 + mu2*x**2 + mu1*x + mu0r
    br = sp.Poly(sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x) - j), x, y)
    eqs = [sp.expand(c) for c in br.coeffs()]
    vars_ = [mu2, mu1, mu0r] + cq + [cb0] + cb + cr + cs0 + ct
    return vars_, None, eqs, qq, None

def integral(e):
    e = sp.together(e)
    num, den = sp.fraction(e)
    return sp.expand(num)

def run(cmd, inp, tmo):
    t0 = time.time()
    pr = subprocess.run(['timeout', str(tmo)] + cmd, input=inp, capture_output=True, text=True)
    return pr.stdout, pr.returncode, time.time() - t0

if __name__ == '__main__':
    form, n, eng, char, task = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
    M = int(sys.argv[6]) if task.startswith('trunc') else None
    tmo = int(sys.argv[-1]) if len(sys.argv) > (7 if M is not None else 6) else 110
    vars_, wts, eqs, q, A = system(form, n)
    eqs = [integral(e) for e in eqs if e != 0]
    names = [str(v) for v in vars_]
    if wts is not None:      # weighted homogeneity
        for e in eqs:
            ws = {sum(w*d for w, d in zip(wts, m)) for m in sp.Poly(e, *vars_).monoms()}
            assert len(ws) == 1, ws
    hdr = '%s n=%d %s char=%d %s%s: %d eqs, %d vars' % (form, n, eng, char, task, '' if M is None else ' M=%d' % M, len(eqs), len(vars_))
    extra = {'chart_mu1': ['mu1-1'], 'chart_mu2': ['mu2-1'], 'chart_c3': ['c3-1']}
    if eng == 'msolve':
        assert task.startswith('chart')
        polys = [str(e).replace('**', '^') for e in eqs] + extra[task]
        inp = ','.join(names) + '\n' + str(char) + '\n' + ',\n'.join(polys) + '\n'
        fi = os.path.join(SCR, 'rc_ms_%s_%d_%d_%s.ms' % (form, n, char, task)); fo = fi + '.out'
        open(fi, 'w').write(inp)
        out, rc, dt = run(['msolve', '-g', '2', '-t', '16', '-f', fi, '-o', fo], '', tmo)
        res = open(fo).read() if os.path.exists(fo) and rc == 0 else ''
        lines = [l.strip() for l in res.splitlines() if l.strip() and not l.startswith('#')]
        length = [l for l in res.splitlines() if l.startswith('#length of basis')]
        if not res:
            verdict = 'no result'
        elif lines == ['[1]:']:
            verdict = 'basis = [1] (unit ideal); %s' % (length[0][1:].strip() if length else '')
        else:
            verdict = 'basis NOT unit; %s' % (length[0][1:].strip() if length else '')
        print('%s -> %s (exit %d, %.1fs)' % (hdr, verdict, rc, dt)); sys.stdout.flush()
        sys.exit(0)
    if eng == 'm2':
        R = 'QQ' if char == 0 else 'ZZ/%d' % char
        polys = [str(e).replace('**', '^') for e in eqs]
        prog = 'R = %s[%s, MonomialOrder=>GRevLex];\nI = ideal(%s);\n' % (R, ','.join(names), ',\n'.join(polys))
        if task.startswith('chart'):
            prog += 'J = I + ideal(%s);\nG = gens gb J;\nprint("RESULT gb size " | toString numcols G | " unit " | toString(J == ideal 1_R));\n' % extra[task][0]
        elif task == 'member':
            prog += 'G = gb I;\nk = 1; while k <= 40 and (mu1^k % G) != 0 do k = k + 1;\nprint("RESULT smallest N with mu1^N in I: " | toString k);\n'
        elif task == 'minprimes_mu1':
            prog += 'needsPackage "MinimalPrimes";\nL = minimalPrimes(I + ideal(mu1));\nscan(L, P -> print("RESULT prime " | toString P));\n'
        prog += 'exit 0;\n'
        fm = os.path.join(SCR, 'rc_m2_%s_%d_%d_%s.m2' % (form, n, char, task)); open(fm, 'w').write(prog)
        out, rc, dt = run(['M2', '--script', fm], '', tmo)
        res = ' | '.join(l[7:] for l in out.splitlines() if l.startswith('RESULT'))
        print('%s -> %s (exit %d, %.1fs)' % (hdr, res if res else 'no result', rc, dt)); sys.stdout.flush()
        sys.exit(0)
    # Singular
    if task in ('chart_mu1', 'chart_mu2', 'chart_c3', 'member', 'minprimes_mu1', 'jacrank'):
        ordr = 'dp' if (task.startswith('chart') or wts is None) else 'wp(%s)' % ','.join(map(str, wts))
        prog = 'ring R=%d,(%s),%s;\noption(redSB);\nideal I=\n%s;\n' % (char, ','.join(names), ordr, ',\n'.join(map(str, eqs)).replace('**', '^'))
        if task.startswith('chart') and os.environ.get('VDIM'):
            prog += 'ideal G=std(I+ideal(%s));\nprintf("RESULT GB size %%s, Krull dim %%s, vdim %%s", size(G), dim(G), vdim(G));\n' % extra[task][0]
        elif task.startswith('chart'):
            prog += 'ideal G=std(I+ideal(%s));\nprintf("RESULT GB size %%s, G[1] = %%s", size(G), G[1]);\n' % extra[task][0]
        elif task == 'member':
            prog += 'ideal G=std(I);\nint k=1; while (k<=40 and reduce(mu1^k,G)!=0) {k++;}\nprintf("RESULT smallest N<=40 with mu1^N in I: %s (41 = none); mu2^40 in I: %s", k, reduce(mu2^40,G)==0);\n'
        elif task == 'minprimes_mu1':
            prog += 'LIB "primdec.lib";\nlist L=minAssGTZ(I+ideal(mu1));\nint i; for(i=1;i<=size(L);i++){printf("RESULT prime %s: %s", i, L[i]);}\nprintf("RESULT dim %s", dim(std(I+ideal(mu1))));\n'
        elif task == 'jacrank':
            pt = {'mu2': 1}
            sub = ','.join('%s=%s' % (v, pt.get(v, 0)) for v in names)
            prog += 'matrix Jm=jacob(I);\nmap ev=R,%s;\nprintf("RESULT rank of Jacobian at z0: %%s", rank(ev(Jm)));\n' % ','.join(str(pt.get(v, 0)) for v in names)
        prog += 'quit;\n'
    else:
        # local computations: chart mu2 = 1 centred at z0 (all other coords 0) or chart c3 = 1 centred at zeta (a3 = -1)
        if task in ('locz0', 'trunc_z0'):
            fix, centre = 'mu2', {}
        else:
            fix, centre = 'c3', {'a3': -1}
        loc = [v for v in names if v != fix]
        u = sp.symbols(' '.join('u_' + v for v in loc))
        u = list(u) if isinstance(u, (list, tuple)) else [u]
        subs = {sp.Symbol(fix): 1}
        for v, uu in zip(loc, u):
            subs[sp.Symbol(v)] = uu + centre.get(v, 0)
        leqs = [sp.expand(e.subs(subs, simultaneous=True)) for e in eqs]
        un = [str(v) for v in u]
        if task.startswith('loc'):
            lw = [wts[names.index(v)] for v in loc]
            lo = os.environ.get('LOCORD', '')          # '' -> ws(weights), 'ds', or explicit weights 'w1,w2,..' in loc order
            ordr = 'ds' if lo == 'ds' else 'ws(%s)' % (lo if lo else ','.join(map(str, lw)))
            prog = 'ring R=%d,(%s),%s;\nideal I=\n%s;\nideal G=std(I);\nprintf("RESULT local length (vdim, Mora %s on %s): %%s", vdim(G));\nquit;\n' % (
                char, ','.join(un), ordr, ',\n'.join(map(str, leqs)).replace('**', '^'), ordr, un)
        else:
            prog = 'ring R=%d,(%s),dp;\nideal I=\n%s;\nideal m=maxideal(%d);\nideal G=std(I+m);\nprintf("RESULT dim Q[u]/(I+m^(M+1)) at M=%d: %%s", vdim(G));\nquit;\n' % (
                char, ','.join(un), ',\n'.join(map(str, leqs)).replace('**', '^'), M + 1, M)
    out, rc, dt = run(['Singular', '-q'], prog, tmo)
    res = ' | '.join(l[7:] for l in out.splitlines() if l.startswith('RESULT'))
    print('%s -> %s (exit %d, %.1fs)' % (hdr, res if res else 'no result', rc, dt)); sys.stdout.flush()

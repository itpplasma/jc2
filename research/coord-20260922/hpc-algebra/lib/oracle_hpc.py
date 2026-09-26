"""Behavioural oracle for the HPC code path (hstep.step + dump/load + mk(Lstop)).

(1) Explicit Keller pairs (cex-shape-search/oracle.py list): plug P's
    coefficients, run every layer through hstep.step (square split ON, msolve
    ON); exactly one branch must survive and its J must equal the sympy
    Jacobian [P,Q]/cQ mod p.
(2) Squares: P = F^2 plugged at a control shape must be killed (square split
    or J = 0): zero surviving branches.
(3) cell88: random P = F^2 passes layers 0..12 as the single 'open' branch;
    P + 7 x^3 y^46 is killed by layer 2.
Prints one PASS/FAIL line per check; exit status 1 on any FAIL.
"""
import sys, random
import sympy as sp
import families, hstep, target

X, Y = sp.symbols('x y')
p = families.P_MOD


def modp(q):
    q = sp.Rational(q)
    return int(q.p) * pow(int(q.q), p - 2, p) % p


def plug(S, Pe):
    C = S.C
    co = sp.Poly(Pe, X, Y).as_dict()
    d = {}
    for (a, b), i in C.pv.items():
        n = C.names[i]
        if n not in C.subs:
            d[n] = C.ctx.from_dict({(0,) * len(C.names): modp(co.get((a, b), 0))})
    C.subs.update(d)


def run_plugged(fam, Pe, Lend=None, zero_c=False):
    F = families.family(fam)
    o = {'msolve': True, 'ms_timeout': 60, 'sq_q': F['sq_q']}
    if o['sq_q']:
        o['sq_jmax'] = hstep.sq_info(F['mk'](None), o['sq_q'])[1]
    Lmax = F['mk'](0).last_layer()
    Lend = Lmax if Lend is None else Lend
    st = hstep.new_stats()
    states = [None]
    for L in range(Lend + 1):
        new = []
        for d in states:
            C = F['mk'](L)
            S = hstep.fresh(C, o['sq_q'] is not None) if d is None else hstep.load(d, C)
            plug(S, Pe)
            if zero_c:
                for t, i in C.cv.items():
                    C.subs.setdefault(C.names[i], C.ctx.from_dict({}))
            new += [hstep.dump(K, L) for K in hstep.step(S, L, o, st)]
        states = new
        if not states:
            return L, []
    C = F['mk'](Lend)
    return Lend, [hstep.load(d, F['mk'](Lend)) for d in states]


def check_pair(fam, Pe, Qe, cQ):
    L, S = run_plugged(fam, Pe)
    direct = sp.expand(sp.diff(Pe, X) * sp.diff(Qe, Y) - sp.diff(Pe, Y) * sp.diff(Qe, X))
    want = modp(sp.Rational(direct) / cQ)
    J = None
    if len(S) == 1:
        ne = [S[0].C.apply_subs(h) for h in S[0].ne]
        if S[0].meta.get('jdone') and not S[0].resid and all(h.is_constant() for h in ne):
            # J is constant: recover it from the cascade directly
            Jc = S[0].C.constraints(S[0].C.jlayer())[1]
            J = S[0].C.apply_subs(Jc)
    ok = J is not None and J.is_constant() and int(J.leading_coefficient()) % p == want
    print('%s: branches=%d J_engine=%s J_direct=%s -> %s' % (
        fam, len(S), J, direct, 'PASS' if ok else 'FAIL'))
    return ok


def check_square_control():
    F = (Y + X**2 + 3 * X)                     # top x^2 ; P = F^2 top x^4 (posA shape)
    L, S = run_plugged('ctl_posA_x4_x2', sp.expand(F**2 + 0))
    ok = len(S) == 0
    print('square P=F^2 at posA shape: surviving branches=%d (killed at layer %d) -> %s'
          % (len(S), L, 'PASS' if ok else 'FAIL'))
    return ok


def check_cell88(Lchk=12, seed=1):
    random.seed(seed)
    F = X**11 * Y**33
    for a in range(12):
        for b in range(0, 22 + a):
            if random.random() < 0.5:
                F += random.randint(-5, 5) * X**a * Y**b
    Pe = sp.expand(F**2)
    c65 = sp.Poly(Pe, X, Y).as_dict().get((22, 65), 0)
    Pe = sp.expand(sp.expand(F.subs(Y, Y - sp.Rational(c65, 66)))**2)
    L, S = run_plugged('cell88', Pe, Lend=Lchk, zero_c=True)
    ok1 = len(S) == 1 and S[0].meta['sq'] == 'open'
    print('cell88 square P=F^2, layers 0..%d: branches=%d sq=%s -> %s' % (
        Lchk, len(S), [s.meta['sq'] for s in S], 'PASS' if ok1 else 'FAIL'))
    L2, S2 = run_plugged('cell88', Pe + 7 * X**3 * Y**46, Lend=Lchk, zero_c=True)
    ok2 = len(S2) == 0 and L2 <= 3
    print('cell88 P+7x^3y^46: killed at layer %s, survivors %d -> %s' % (
        L2, len(S2), 'PASS' if ok2 else 'FAIL'))
    return ok1 and ok2


if __name__ == '__main__':
    oks = [check_pair('ctl_posA_x4_x2', X + (Y + X**2)**2, Y + X**2, 1),
           check_pair('ctl_posD_x6_x3', X + (Y + X**3)**2, Y + X**3, 1),
           check_pair('ctl_posE_x8_x4', 3 * X + 2 + (Y + X**4 + 5 * X)**2, Y + X**4 + 5 * X, 1),
           check_pair('ctl_posB_x3_x1', Y + X**3 + 4 * X**2, X, 1),
           check_square_control(), check_cell88()]
    print('ORACLE', 'PASS' if all(oks) else 'FAIL', '%d/%d' % (sum(oks), len(oks)))
    sys.exit(0 if all(oks) else 1)

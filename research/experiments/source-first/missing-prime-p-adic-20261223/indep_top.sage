# Independent check of the top-local unit ideals, without the weight formula, the (Z-1)^m
# membership formula or the elimination of wsys.py.
#   P = (fixed top a^M F_M(a^e b)) + sum of c_ik a^i b^k over all monomials with weight
#       i - e k in [M-K, M-1] and a-degree i <= mP;  Q likewise with N, mQ.
#   Membership in A = K[b, ab, ..., a^e b, a^(e+1) b - a]: f(1/t, t^e + u t^(e+1)) has no
#       negative power of t (linear conditions, computed by substitution).
#   Equations: the coefficients of J_{a,b}(P,Q) - kappa h^(e-1), h = 1 + a^e (a^e b - 1)^(e-1),
#       at all monomials of weight s in [stop-K, stop], stop = M + N + e - 1.  Only components
#       of weight >= M-K (P) and >= N-K (Q) reach these weights, so a solution of the normal
#       form with any b-degrees restricts to a solution of these equations.
# The ideal is tested with msolve over GF(p) (or Singular over QQ for p = 0).
# A symbol c in FM or GN is a free modulus of the top component and becomes the unknown cc.
# usage: sage indep_top.sage name e M N FM GN mP mQ p K
import sys, time, subprocess
name = sys.argv[1]
e, M, N = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
FMs, GNs = sys.argv[5], sys.argv[6]
mP, mQ, p, K = [int(x) for x in sys.argv[7:11]]
F = QQ if p == 0 else GF(p)
Cq = PolynomialRing(QQ, 'c'); cs = Cq.gen()
Zq = PolynomialRing(Cq, 'Z'); Zs = Zq.gen()
FM = Zq(sage_eval(FMs, locals={'Z': Zs, 'c': cs})); GN = Zq(sage_eval(GNs, locals={'Z': Zs, 'c': cs}))
withc = 'c' in FMs or 'c' in GNs
t0 = time.time()

def monos(top, low, mdeg):
    out = []
    for i in range(mdeg + 1):
        for k in range(0, mdeg + 1):
            w = i - e*k
            if low <= w <= top - 1:
                out.append((i, k))
    return out

mp = monos(M, M - K, mP)
mq = monos(N, N - K, mQ)
names = ['p_%d_%d' % ik for ik in mp] + ['q_%d_%d' % ik for ik in mq] + (['cc'] if withc else [])
S = PolynomialRing(F, names + ['a', 'b'], order='degrevlex')
a, b = S('a'), S('b')
gens = dict(zip(names, S.gens()[:len(names)]))
Zab = a**e*b
def cval(co):
    # coefficient (polynomial in c over QQ) as an element of S
    return sum((F(ci)*gens['cc']**i for i, ci in enumerate(co.list())), S(0)) if withc else S(F(co.constant_coefficient()))
P = sum(cval(c)*a**(M + e*k)*b**k for k, c in enumerate(FM.list())) + sum(gens['p_%d_%d' % ik]*a**ik[0]*b**ik[1] for ik in mp)
Q = sum(cval(c)*a**(N + e*k)*b**k for k, c in enumerate(GN.list())) + sum(gens['q_%d_%d' % ik]*a**ik[0]*b**ik[1] for ik in mq)
assert all(M + e*k >= 0 for k in range(len(FM.list()))) and all(N + e*k >= 0 for k in range(len(GN.list())))

def membership(mlist, prefix):
    # f = sum c a^i b^k; f(1/t, t^e(1+u t)) = sum c t^(e k - i) (1+u t)^k
    conds = {}
    for (i, k) in mlist:
        v = gens['%s_%d_%d' % (prefix, i, k)]
        for l in range(k + 1):
            j = e*k - i + l
            if j < 0:
                conds.setdefault((j, l), 0)
                conds[(j, l)] += binomial(k, l)*v
    return [c for c in conds.values() if c != 0]

def membership_fixed(top, Fz):
    # fixed top component: check directly over QQ (linear in c, so c = 0 and c = 1 suffice)
    T = PolynomialRing(QQ, 't,u'); tt, uu = T.gens(); L = FractionField(T)
    ok = True
    for cv in [0, 1]:
        f = sum(c(cv)*(1/tt)**(top + e*k)*(tt**e*(1 + uu*tt))**k for k, c in enumerate(Fz.list()))
        ok = ok and L(f).denominator() == 1
    return ok

assert membership_fixed(M, FM) and membership_fixed(N, GN)
lin = membership(mp, 'p') + membership(mq, 'q')
J = P.derivative(a)*Q.derivative(b) - P.derivative(b)*Q.derivative(a)
h = 1 + a**e*(a**e*b - 1)**(e - 1)
stop = M + N + e - 1
# kappa from the top weight: coefficient comparison at the monomial a^(e(e-1)+e(e-1)^2) b^((e-1)^2)
Rab = PolynomialRing(F, 'a,b'); A_, B_ = Rab.gens()
Jtop = sum(c*A_**ex[-2]*B_**ex[-1] for ex, c in ((tuple(k), v) for k, v in J.dict().items()) if ex[-2] - e*ex[-1] == stop and all(x == 0 for x in ex[:-2]))
htop = sum(c*A_**ex[0]*B_**ex[1] for ex, c in ((tuple(k), v) for k, v in Rab(str(h**(e - 1))).dict().items()) if ex[0] - e*ex[1] == stop)
kappa = Jtop.lc()/htop.lc()
assert Jtop == kappa*htop, 'top weight not proportional'
D = J - kappa*h**(e - 1)
eqs = {}
for ex, c in D.dict().items():
    ex = tuple(ex)
    ia, ib = ex[-2], ex[-1]
    s = ia - e*ib
    if stop - K <= s <= stop:
        key = (ia, ib)
        coeff = c*S.monomial(*(list(ex[:-2]) + [0, 0]))
        eqs[key] = eqs.get(key, 0) + coeff
eqs = [v for v in eqs.values() if v != 0] + lin
U = PolynomialRing(F, names)
eqs = [U(str(q)) for q in eqs]
print('%s e=%d (M,N)=(%d,%d) p=%d K=%d: kappa=%s unknowns=%d equations=%d (build %.1fs)' % (
    name, e, M, N, p, K, kappa, len(names), len(eqs), time.time() - t0))
sys.stdout.flush()
if p > 0:
    used = sorted(set(str(v) for q in eqs for v in q.variables()))
    fn = '/tmp/indep_%s_%d_%d' % (name, p, K)
    with open(fn + '.ms', 'w') as f:
        f.write(','.join(used) + '\n' + str(p) + '\n')
        f.write(',\n'.join(str(q).replace(' ', '') for q in eqs) + '\n')
    subprocess.run(['msolve', '-g', '1', '-t', '4', '-f', fn + '.ms', '-o', fn + '.out'],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=280, check=True)
    out = open(fn + '.out').read()
    body = out[out.index('[', out.index('#---', out.index('#---') + 4)):]
    print('   unit ideal (msolve): %s  (%.1fs)' % (body.strip().startswith('[1]'), time.time() - t0))
else:
    gb = Ideal(eqs).groebner_basis()
    print('   unit ideal (Singular): %s  (%.1fs)' % (list(gb) == [1], time.time() - t0))

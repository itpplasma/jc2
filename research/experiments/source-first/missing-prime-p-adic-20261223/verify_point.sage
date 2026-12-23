# Positive control of the graded solver: where it reports a non-unit ideal, extract a point
# over a finite field, assemble P, Q in K[a,b] and check directly (no weight formula) that
#   J_{a,b}(P,Q) = kappa h^(e-1),  h = 1 + a^e (a^e b - 1)^(e-1),
# that P, Q lie in A (substitution a = 1/t, b = t^e + u t^(e+1)), and the fibre degrees.
# Cases: Wright's ring (e = 2), normal form (3,2), n = 1, over GF(3) and GF(5).
import sys
sys.path.insert(0, '.')
from wsys import solve_normal_form, assemble
Zq = PolynomialRing(QQ, 'Z'); Z = Zq.gen()

def find_point(res, K, tries=40):
    cons = [c for c in res['cons'] if c != 0]
    vs = sorted(set(v for c in cons for v in c.variables()), key=str)
    allv = [res['R'].gen(i) for i in range(res['nparams'])]
    S = PolynomialRing(K, [str(v) for v in allv])
    I = Ideal([S(str(c)) for c in cons]) if cons else Ideal([S(0)])
    d = I.dimension()
    for k in range(1, 7):
        L = GF(K.characteristic()**k, 'g')
        SL = S.change_ring(L)
        for _ in range(tries):
            extra = [SL.gen(i) - L.random_element() for i in range(len(allv))
                     if allv[i] not in vs]
            free = [SL(str(v)) for v in vs]
            # cut the remaining dimension with random affine hyperplanes
            hyp = [sum(L.random_element()*v for v in free) - L.random_element() for _ in range(max(d, 0))]
            J = Ideal([SL(str(c)) for c in cons] + extra + hyp)
            if J.dimension() != 0:
                continue
            V = J.variety()
            if V:
                return L, SL, V[0]
    return None, None, None

for p in [3, 5]:
    K = GF(p)
    res = solve_normal_form(2, K, 1, 0, Z - 1, Z, 3, 2, 4, 3)
    L, SL, pt = find_point(res, K)
    if pt is None:
        print('p=%d: no point found' % p); continue
    Rab = PolynomialRing(L, 'a,b'); a, b = Rab.gens()
    point = {res['R'].gen(i): pt[SL.gen(i)] for i in range(res['nparams'])}
    P, Q = assemble(2, res, point, Rab)
    h = 1 + a**2*(a**2*b - 1)
    J = P.derivative(a)*Q.derivative(b) - P.derivative(b)*Q.derivative(a)
    T = PolynomialRing(L, 't,u'); t, u = T.gens(); FT = FractionField(T)
    inA = lambda f: FT(f(1/t, t**2 + u*t**3)).denominator() == 1
    print('p=%d: point over %s' % (p, L))
    print('  P =', P)
    print('  Q =', Q)
    print('  J - kappa h == 0:', J - L(res['kappa'])*h == 0, ' kappa =', res['kappa'])
    print('  P, Q in A:', inA(P), inA(Q), '  a-degrees:', P.degree(a), Q.degree(a), '  b-degrees:', P.degree(b), Q.degree(b))

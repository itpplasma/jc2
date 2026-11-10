"""Orevkov's one-dicritical family (jci-e.pdf, section 2.4): enumerate the integer
solutions of (8)-(15), rebuild the boundary tree of a hypothetical polynomial
realization, and evaluate the pole-count test on the gcd pencil.

Tree rules (validated against Fig. 17/20 of the paper for the (600,90) solution):
  * at [1:0:0]: branch y = a2 t + ... + c t^(x/a), t=1/x, giving the dicritical D~
    with v(x)=-a and Jacobian order n-1;
  * at [0:1:0]: toric divisor V2=(1,-D2), centre x^D2 y = 1, then the toric divisor
    V1 with weights (D1, Q2~) in (xi, z), z = 1/(x^D2 y) - 1.
Only solutions with m=d1=d2=S1=k2=1 are built (the shape of both known solutions).
"""
import sys
from fractions import Fraction
from math import gcd
import sympy as sp


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def solutions(N):
    out = []
    for m in divisors(N):
        if N % (m * m):
            continue
        for d2 in divisors(N // (m * m)):
            if N % ((m * d2) ** 2):
                continue
            rest = N // (m * d2) ** 2
            for x in divisors(rest):
                for d1 in divisors(rest // x):
                    for R1 in divisors(rest // (x * d1)):
                        S1 = rest // (x * d1 * R1)
                        if R1 < 2:
                            continue
                        m1 = m * x * d1 * d2 * R1
                        n1 = m * d2 * S1
                        k0 = m * x * d1 * d2
                        T = m * x * d2 * R1 - 1
                        if T < 1:
                            continue
                        for Dt1 in divisors(T):
                            k1 = T // Dt1
                            D1 = d1 * Dt1
                            if gcd(D1, R1) != 1:
                                continue
                            m1p = k1 + k0
                            k1p = m1 - m1p
                            if k1p < 0:
                                continue
                            for k2 in range(1, x):
                                for S2 in range(1, x):
                                    n = S2 * (k2 + 1)
                                    a = x - n
                                    if a < 1:
                                        break
                                    num = S1 * m1p
                                    if num % S2:
                                        continue
                                    v = num // S2 - 1
                                    if v <= 0 or v % k2:
                                        continue
                                    Dt2 = v // k2
                                    D2 = d2 * Dt2
                                    m2 = d2 * (1 + k2 * Dt2)
                                    n2 = m * S2
                                    t = S2 * Dt1 * Dt2 - S1
                                    if t <= 0 or t % x:
                                        continue
                                    Qt2 = t // x
                                    if (Qt2 * m2) % n1:
                                        continue
                                    Q2 = Qt2 * m2 // n1
                                    R2 = R1 * D1 * D2 - Q2
                                    if R2 < 2 or gcd(D2, R2) != 1:
                                        continue
                                    degP = k0 * Dt1 * Dt2 + a * D1 * D2
                                    degQ = k1 * Dt1 * Dt2 + Dt2 + a * R1 * D2
                                    out.append(dict(N=N, m=m, d1=d1, d2=d2, x=x, R1=R1, S1=S1, S2=S2,
                                                    D1=D1, Dt1=Dt1, D2=D2, Dt2=Dt2, m1=m1, n1=n1, m2=m2, n2=n2,
                                                    k0=k0, k1=k1, k1p=k1p, k2=k2, n=n, a=a, Qt2=Qt2, Q2=Q2, R2=R2,
                                                    degP=degP, degQ=degQ))
    return out


class Graph:
    def __init__(self):
        self.sq = [1]            # E0 = line at infinity
        self.adj = [set()]
        self.name = ['E0']

    def free(self, i, name):
        k = len(self.sq)
        self.sq[i] -= 1
        self.sq.append(-1)
        self.adj.append({i})
        self.adj[i].add(k)
        self.name.append(name)
        return k

    def corner(self, i, j, name):
        k = len(self.sq)
        self.sq[i] -= 1
        self.sq[j] -= 1
        self.adj[i].discard(j)
        self.adj[j].discard(i)
        self.sq.append(-1)
        self.adj.append({i, j})
        self.adj[i].add(k)
        self.adj[j].add(k)
        self.name.append(name)
        return k

    def toric(self, base, target, tag):
        """Blow up at a free point of curve `base` until the divisor with weights `target`
        (valuations of the local equation of `base` and of a transversal coordinate) appears.
        Returns (id of target curve, id of the curve next to the transversal axis, rays)."""
        p, q = target
        assert gcd(p, q) == 1 and p >= 1 and q >= 1
        rays = [((1, 0), base), ((0, 1), None)]
        while (p, q) not in [r for r, _ in rays]:
            for i in range(len(rays) - 1):
                (a1, b1), i1 = rays[i]
                (a2, b2), i2 = rays[i + 1]
                if a1 * q - b1 * p > 0 and p * b2 - q * a2 > 0:
                    new = (a1 + a2, b1 + b2)
                    nm = f'{tag}{new}'.replace(' ', '')
                    k = self.free(i1, nm) if i2 is None else self.corner(i1, i2, nm)
                    rays.insert(i + 1, (new, k))
                    break
        ids = dict(rays)
        return ids[(p, q)], rays[-2][1], rays

    def matrix(self):
        n = len(self.sq)
        M = sp.zeros(n, n)
        for i in range(n):
            M[i, i] = self.sq[i]
            for j in self.adj[i]:
                M[i, j] = 1
        return M

    def component(self, start, removed):
        seen, todo = {start}, [start]
        while todo:
            i = todo.pop()
            for j in self.adj[i]:
                if j not in seen and j not in removed:
                    seen.add(j)
                    todo.append(j)
        return sorted(seen)


def build(s):
    """Boundary tree for a solution of the simple shape; returns a dict of results."""
    if not (s['m'] == s['d1'] == s['d2'] == s['S1'] == s['k2'] == 1):
        return dict(status='shape not covered')
    a, x, n = s['a'], s['x'], s['n']
    D1, D2, Qt2, R1 = s['D1'], s['D2'], s['Qt2'], s['R1']
    if gcd(a, x) != 1 or gcd(D1, Qt2) != 1:
        return dict(status='non-primitive weights')
    G = Graph()
    # side [1:0:0]
    J = -(-x // a) - 1                     # integer exponents 1..J below x/a
    cur = G.free(0, 'E(-1,0)')
    cur = G.free(cur, 'E(-1,1)')
    for i in range(2, J + 1):
        cur = G.free(cur, f'Efree{i}')
    b = x - J * a
    Dtil, _, _ = G.toric(cur, (a, b), 'T')
    # side [0:1:0]
    f1 = G.free(0, 'E(0,-1)')
    prev = G.free(f1, 'E(1,-1)')
    for i in range(2, D2 + 1):
        prev = G.corner(f1, prev, f'E(1,-{i})')
    V2 = prev
    V1, END, rays = G.toric(V2, (D1, Qt2), 'Z')
    M = G.matrix()
    nn = M.shape[0]
    res = dict(status='ok', ncurves=nn, det=M.det())
    Minv = M.inv()
    arrP = sp.zeros(nn, 1); arrP[V1] = s['k0']; arrP[Dtil] = D1 * D2
    arrQ = sp.zeros(nn, 1); arrQ[V1] = s['k1']; arrQ[END] += 1; arrQ[Dtil] = R1 * D2
    p = Minv * arrP
    q = Minv * arrQ
    res['p0'], res['q0'] = p[0], q[0]
    res['integral'] = all(v.is_integer for v in list(p) + list(q))
    # canonical class
    kk = Minv * sp.Matrix([-2 - G.sq[i] for i in range(nn)])
    res['K_E0'], res['K_Dtil'] = kk[0], kk[Dtil]
    # Orevkov's determinants
    def absdet(idx):
        return abs(M.extract(idx, idx).det()) if idx else 1
    res['S2inf'] = absdet(G.component(0, {V2, Dtil}))
    res['S1inf'] = absdet(G.component(V2, {V1, Dtil}))
    res['x_det'] = absdet(G.component(0, {Dtil}))
    # gcd pencil
    g = gcd(s['degP'], s['degQ'])
    eP, eQ = s['degP'] // g, s['degQ'] // g
    rP = sp.Matrix([max(0, int(p[i]) // eP) for i in range(nn)])
    rQ = sp.Matrix([max(0, int(q[i]) // eQ) for i in range(nn)])
    res['rP_eq_rQ'] = (rP == rQ)
    Fdot = M * rP
    F2 = (rP.T * M * rP)[0]
    KF = sum(rP[i] * (-2 - G.sq[i]) for i in range(nn))
    res.update(g=g, F2=F2, KF=KF, genus=1 + sp.Rational(KF, 2))
    dic = [(G.name[i], int(Fdot[i]), int(p[i]), int(q[i])) for i in range(nn) if Fdot[i] != 0]
    res['dicriticals(name,F.E,p,q)'] = dic
    res['poleP'] = sum(f * pp for _, f, pp, _ in dic)
    res['poleQ'] = sum(f * qq for _, f, _, qq in dic)
    res['graph'] = [(G.name[i], G.sq[i], int(p[i]), int(q[i]), int(rP[i])) for i in range(nn)]
    return res


if __name__ == '__main__':
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    count = dict(total=0, shape=0, nonprim=0, fail=0)
    print('validated solutions (tree reproduces S1inf, S2inf, x, K, degrees):')
    print('N degP degQ gcd | R1 D1 D2 Qt2 a n k0 k1 S2 | genus | rho-dicriticals (curve, F.E, p, q) | poleP poleQ | verdict')
    for N in range(1, Nmax + 1):
        for s in solutions(N):
            count['total'] += 1
            r = build(s)
            if r['status'] == 'shape not covered':
                count['shape'] += 1
                continue
            if r['status'] != 'ok':
                count['nonprim'] += 1
                continue
            checks = (r['det'] in (1, -1) and r['p0'] == s['degP'] and r['q0'] == s['degQ'] and r['integral']
                      and r['K_E0'] == -3 and r['K_Dtil'] == s['n'] - 1 and r['S2inf'] == s['S2']
                      and r['S1inf'] == s['S1'] and r['x_det'] == s['x'] and r['F2'] == 0 and r['rP_eq_rQ'])
            if not checks:
                count['fail'] += 1
                continue
            dic = r['dicriticals(name,F.E,p,q)']
            poles = [(f, pp, qq) for _, f, pp, qq in dic if pp or qq]
            g = r['genus']
            verdict = 'silent'
            if g >= 1 and min(r['poleP'], r['poleQ']) == 1:
                verdict = 'EXCLUDED (simple pole, genus>=1)'
            elif len(poles) == 1 and poles[0][0] == 1 and gcd(poles[0][1], poles[0][2]) == 1 \
                    and g > (poles[0][1] - 1) * (poles[0][2] - 1) // 2:
                verdict = 'EXCLUDED (semigroup)'
            print(N, s['degP'], s['degQ'], r['g'], '|', s['R1'], s['D1'], s['D2'], s['Qt2'], s['a'], s['n'],
                  s['k0'], s['k1'], s['S2'], '|', g, '|', dic, '|', r['poleP'], r['poleQ'], '|', verdict)
    print('counts:', count)

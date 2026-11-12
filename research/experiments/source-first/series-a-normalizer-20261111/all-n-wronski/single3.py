# Leading-term-cancelled polynomials (span.py: k_d = rho u_d, k_(d-1) = (2d+1)/(3 rho) u_(d-1), and a - c u has
# degree <= d-2 with c = a_d/u_d = rho). Test A with deg T <= 2 deg y + 2 (planes of degree <= deg y + 2 through y,
# i.e. degree <= d for the sigma-line f = c u - a) and with deg T <= 2 deg y; test HS likewise.
# usage: python3 single3.py
from wtools import *
for d in range(4, 7):
    for sg in '+-':
        sols = classes(d)[sg]
        fam = {'K - rho U (r)': [], 'S - 2 rho U (r)': [], 'c u - a (s)': [], 'c u(-s) - a(-s) (s)': []}
        for o in sols:
            U, K, rho = o['U'], o['K'], o['rho']
            c = o['a'][d] / o['u'][d]
            trim = lambda p: p.parent()([x if abs(x) > C(10) ** (-300) * p.norm(2) else 0 for x in p.list()])
            fam['K - rho U (r)'].append(trim(K - rho * U))
            fam['S - 2 rho U (r)'].append(trim(2 * K - 1 - 2 * rho * U))
            f = c * o['u'] - o['a']
            f = Ts([x if abs(x) > C(10) ** (-300) * f.norm(2) else 0 for x in f.list()])
            fam['c u - a (s)'].append(f)
            fam['c u(-s) - a(-s) (s)'].append(f(-s))
        out = []
        for nm, ys in fam.items():
            if not ys: continue
            n = ys[0].degree()
            if any(y.degree() != n for y in ys): out.append('%s: degree varies' % nm); continue
            a2 = count_null(test_A(ys, 2 * n + 2)[0]); a0 = count_null(test_A(ys, 2 * n)[0])
            h2 = count_null(test_HS(ys, 2 * n + 2, 2 * n + 1)[0])
            out.append('%s [deg %d]: A(degT %d) %d/%s, A(degT %d) %d/%s, HS %d/%s' % (nm, n, 2 * n + 2, a2[0], a2[1], 2 * n, a0[0], a0[1], h2[0], h2[1]))
        print('d=%d class %s: ' % (d, sg) + '; '.join(out), flush=True)

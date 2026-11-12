# Pluecker tests: is there a plane spanned by two fixed (class-independent) linear combinations of generators
# N_k(s), or more generally a fixed combination sum p_kl Wr(N_k, N_l), whose Wronskian is the same polynomial T for
# every solution s of a sign class? Linear in (p, T); exact null vectors with T != 0 are reported as "genuine".
# Generators that are linearly dependent on earlier ones (for the first solution of the class) are dropped.
# usage: python3 plucker.py SETNAME [dmin dmax]
import sys, time
from wtools import *

half = C(1) / 2
rho_ = r + C(1) / 4

def set_P1(o, top):        # r-line, linear differential expressions in U, K; degree <= top
    U, K = o['U'], o['K']; d = o['d']
    L = [('r^%d' % k, r ** k, 1, 0) for k in range(top + 1)]
    for nm, f in [('U', U), ('K', K)]:
        L += [(nm, f, 0, 0), (nm + "'", f.derivative(), 0, 0), ('r' + nm + "'", r * f.derivative(), 0, 0),
              ('r^2' + nm + "''", r ** 2 * f.derivative(2), 0, 0), ('r^3' + nm + "'''", r ** 3 * f.derivative(3), 0, 0)]
    L += [('V', o['V'], 0, 0), ('(U-1)/r', (U - 1) // r, 0, 0), ('(K-1)/r', (K - 1) // r, 0, 0)]
    if top > d:
        L += [('rU', r * U, 0, 0), ('rK', r * K, 0, 0)]
    return [x for x in L if x[1].degree() <= top]

def set_P2(o, top):        # sigma-line, linear expressions in u(s), a(s), u(-s), a(-s) (odd parity); degree <= top
    L = []
    for nm in ['u', 'ub', 'a', 'ab']:
        f = o[nm]
        L += [(nm, f, 0, 1), (nm + "'", f.derivative(), 0, 1), ('s' + nm + "'", s * f.derivative(), 0, 1),
              ('s^2' + nm + "''", s ** 2 * f.derivative(2), 0, 1)]
    L += [('(a-u)/tau', (o['a'] - o['u']) // (s + half), 0, 1), ('a/(tau-1)', o['a'] // (s - half), 0, 1),
          ('(ab-ub)/(1-tau)', (o['ab'] - o['ub']) // (s - half), 0, 1), ('ab/tau', o['ab'] // (s + half), 0, 1)]
    if top > o['d']:
        L += [('s' + nm, s * o[nm], 0, 1) for nm in ['u', 'ub', 'a', 'ab']]
    return [x for x in L if x[1].degree() <= top]

def set_P3(o, top):        # r-line, entries of the SL2(C[r]) matrix and their r-multiples / derivatives (odd parity)
    L = []
    for nm in ['ue', 'uo', 'ae', 'ao']:
        f = o[nm]
        L += [(nm, f, 0, 1), ('r' + nm, r * f, 0, 1), ('rho' + nm, rho_ * f, 0, 1), (nm + "'", f.derivative(), 0, 1),
              ('r' + nm + "'", r * f.derivative(), 0, 1), ('r^2' + nm, r ** 2 * f, 0, 1)]
    return [x for x in L if x[1].degree() <= top]

def set_P4(o, top):        # r-line, quadratic expressions in the matrix entries (even parity) and fixed powers of r
    e = {k: o[k] for k in ['ue', 'uo', 'ae', 'ao']}
    L = [('r^%d' % k, r ** k, 1, 0) for k in range(2)]       # only 1, r: keeps the run under two minutes
    names = ['ue', 'uo', 'ae', 'ao']
    for i in range(4):
        for j in range(i, 4):
            p = e[names[i]] * e[names[j]]
            for pre, f in [('', R(1)), ('r', r), ('r^2', r ** 2)]:
                L.append((pre + names[i] + '*' + names[j], f * p, 0, 0))
    return [x for x in L if x[1].degree() <= top]

def set_P5(o, top):        # r-line: U, K, H = a a-bar, their derivatives, and the products of P4 combined
    U, K, H = o['U'], o['K'], o['H']
    L = [('r^%d' % k, r ** k, 1, 0) for k in range(top + 1)]
    for nm, f in [('U', U), ('K', K), ('H', H)]:
        L += [(nm, f, 0, 0), (nm + "'", f.derivative(), 0, 0), ('r' + nm + "'", r * f.derivative(), 0, 0)]
    L += [('ue^2', o['ue'] ** 2, 0, 0), ('ae^2', o['ae'] ** 2, 0, 0), ('ue*ae', o['ue'] * o['ae'], 0, 0),
          ('ue*ao', o['ue'] * o['ao'], 0, 0)]
    return [x for x in L if x[1].degree() <= top]

def set_P1r(o, top):       # reduced P1+ (planes of degree <= d+1): fewer fixed powers and derivatives
    U, K = o['U'], o['K']
    L = [('r^%d' % k, r ** k, 1, 0) for k in range(3)]
    for nm, f in [('U', U), ('K', K)]:
        L += [(nm, f, 0, 0), (nm + "'", f.derivative(), 0, 0), ('r' + nm + "'", r * f.derivative(), 0, 0),
              ('r^2' + nm + "''", r ** 2 * f.derivative(2), 0, 0), ('r' + nm, r * f, 0, 0)]
    L += [('V', o['V'], 0, 0), ('(U-1)/r', (U - 1) // r, 0, 0)]
    return [x for x in L if x[1].degree() <= top]

def set_P2r(o, top):       # reduced P2+ (planes of degree <= d+1) on the sigma-line
    L = []
    for nm in ['u', 'ub', 'a', 'ab']:
        f = o[nm]
        L += [(nm, f, 0, 1), ('s' + nm, s * f, 0, 1), (nm + "'", f.derivative(), 0, 1), ('s' + nm + "'", s * f.derivative(), 0, 1)]
    return [x for x in L if x[1].degree() <= top]

SETS = {'P1+r': (set_P1r, 1), 'P2+r': (set_P2r, 1), 'P1': (set_P1, 0), 'P1+': (set_P1, 1), 'P2': (set_P2, 0), 'P2+': (set_P2, 1), 'P3': (set_P3, None),
        'P4': (set_P4, 0), 'P5': (set_P5, 0)}

name = sys.argv[1]
dmin, dmax = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (4, 6)
signs = sys.argv[4] if len(sys.argv) > 4 else '+-'
fn, shift = SETS[name]
t0 = time.time()
for d in range(dmin, dmax + 1):
    top = d + shift if shift is not None else (d + 1) // 2 + 1
    for sg in signs:
        sols = classes(d)[sg]
        gen0 = fn(sols[0], top)
        allg = []
        for o in sols:
            g = fn(o, top)
            assert [x[0] for x in g] == [x[0] for x in gen0]
            allg.append([x[1] for x in g])
        keep = independent(allg)
        labels = [gen0[i][0] for i in keep]
        fixed = [gen0[i][2] for i in keep]; parity = [gen0[i][3] for i in keep]
        gens = [[g[i] for i in keep] for g in allg]
        res = test_C(gens, fixed, parity, 2 * top - 2)
        print('%s d=%d class %s, planes of degree <= %d, %d generators kept of %d [%s]:' % (
            name, d, sg, top, len(keep), len(gen0), ', '.join(labels)))
        print('    ' + fmtC(res), flush=True)
print('time %.0fs' % (time.time() - t0))

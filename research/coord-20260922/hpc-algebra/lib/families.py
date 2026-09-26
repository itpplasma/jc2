"""Shape families for the HPC Lemma-S cascade.

family(name) -> dict(mk=callable(Lstop)->Cascade, sq_q=int|None, note=str)
mk(Lstop) keeps only the unknowns that can enter at layers <= Lstop (a P
variable of rho-deficiency j enters T first at layer j, on a nonnegative
monomial; c_t enters at layer (s-t)*rho(M)); layers <= Lstop are unaffected.

Families
  cell88, cell88e2      : cex-shape-search/target.py (G44, (88,132)), unchanged.
  cell88s4              : ANSATZ (underived): first upper-left edge of slope 4 at
                          (22,66) (GGV chain (11,33)->(19/4,8) read in the chart):
                          supp P in {b <= 4a-22} + top.  Conditional sub-family.
  c48 / c45 / c42       : d=24 chart cells (bn1-chart-d24-cell-list): (96,144),
                          (90,135), (84,126); chart envelope a<=24, b<=48+a,
                          (1,1)-degree <= 2G.  c48 exactly as cell88 (Cor 1.6 face
                          vertex, rho=(-1,1)); c45/c42 use the (2,1)-top x^24 y^(2G-24)
                          (WCascade dw=(2,1)), superset of the cell.
  h_M_N_U_V             : homogeneous two-point-at-infinity shape: deg (M,N), top
                          form of P = (x^U y^V)^(M/(U+V)), full triangle support,
                          translations normalised, constant term 0.
  ctl_<name>            : controls.SHAPES of cex-shape-search (full support).
"""
from math import gcd
import target, controls
from wcascade import WCascade

P_MOD = 1000003


def _smallest_prime(n):
    for q in range(2, n + 1):
        if n % q == 0:
            return q
    return None


def _generic(al, be, r, s, supp, rho, dw, fz, p=P_MOD):
    top = (r * al, r * be)
    vtop = rho[0] * top[0] + rho[1] * top[1]
    vM = rho[0] * al + rho[1] * be
    gw = dw[0] * al + dw[1] * be
    Dstar = dw[0] + dw[1] - r * gw
    tall = [t for t in range(s, -10**6, -1) if t * gw > Dstar]

    def mk(Lstop=None):
        S = list(supp)
        drop = None
        if Lstop is not None:
            S = [(a, b) for (a, b) in S
                 if (a, b) == top or vtop - (rho[0] * a + rho[1] * b) <= Lstop]
            drop = {t for t in tall if (s - t) * vM > Lstop}
        return WCascade(al, be, r, s, S, rho, p=p, fixed_zero=tuple(fz),
                        drop_t=drop, dw=dw)
    return mk


def _chart24(G):
    top = (24, 2 * G - 24)
    supp = [(a, b) for a in range(25) for b in range(49 + a) if a + b <= 2 * G]
    if G == 48:
        # Cor 1.6: slope-one face b-a=48 meets N(P) only in the top vertex
        supp = [(a, b) for (a, b) in supp if not (b == 48 + a and a < 24)]
        return _generic(1, 3, 24, 36, supp, (-1, 1), (1, 1), [(24, 71), (0, 0)])
    if G == 45:
        return _generic(4, 11, 6, 9, supp, (2, 1), (2, 1), [(24, 65), (0, 0)])
    if G == 42:
        return _generic(2, 5, 12, 18, supp, (2, 1), (2, 1), [(24, 59), (0, 0)])
    raise ValueError(G)


def _cell88s4():
    supp = [(a, b) for (a, b) in target.cell88_supp()
            if (a, b) == (22, 66) or b <= 4 * a - 22]
    return _generic(1, 3, 22, 33, supp, (-1, 1), (1, 1), [(22, 65)])


def _homog(M, N, U, V):
    g = U + V
    assert M % g == 0 and N % g == 0 and U != V
    d = gcd(U, V)
    al, be = U // d, V // d
    r, s = (M // g) * d, (N // g) * d
    A, B = r * al, r * be
    supp = [(a, b) for a in range(M + 1) for b in range(M + 1 - a) if a + b < M]
    supp.append((A, B))
    fz = [(A - 1, B), (A, B - 1), (0, 0)]
    return _generic(al, be, r, s, supp, (1, 1), (1, 1), fz), r


def family(name):
    if name == 'cell88':
        mk, r, note = (lambda L=None: target.mk88(Lstop=L)()), 22, 'G44 full cell'
    elif name == 'cell88e2':
        mk, r, note = (lambda L=None: target.mk88_empty_lines(2, Lstop=L)()), 22, \
            'G44 sub-family lines 1,2 empty'
    elif name == 'cell88s4':
        mk, r, note = _cell88s4(), 22, 'G44 ANSATZ slope-4 first edge (underived)'
    elif name in ('c48', 'c45', 'c42'):
        G = int(name[1:])
        mk = _chart24(G)
        r = {48: 24, 45: 6, 42: 12}[G]
        note = 'd=24 chart cell C%d (%d,%d)' % (G, 2 * G, 3 * G)
    elif name.startswith('h_'):
        M, N, U, V = map(int, name[2:].split('_'))
        mk, r = _homog(M, N, U, V)
        note = 'homogeneous shape (%d,%d) top (x^%d y^%d)^%d' % (M, N, U, V, M // (U + V))
    elif name.startswith('ctl_'):
        al, be, r, s, rho, fz = controls.SHAPES[name[4:]]
        top = (r * al, r * be)
        supp = controls.full_supp(r * (al + be), top)
        mk = _generic(al, be, r, s, supp, rho, (1, 1), fz)
        note = 'control ' + name[4:]
    else:
        raise KeyError(name)
    return {'mk': mk, 'sq_q': _smallest_prime(r) if r > 1 else None, 'note': note}

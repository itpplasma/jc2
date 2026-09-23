"""Target cells for the Laurent S-cascade.

cell88: exact common TD/T chart, d=22, G=44, degrees (88,132), x=u, y=f.
  P top x^22 y^66 = (x y^3)^22  (M = x y^3, r=22, s=33).
  Chart envelope (E1 transfer, t_22<=0, t_j<=2): supp P in {a<=22, b<=44+a}.
  GGV16 Cor 1.6 (no slope-one edge, any Keller pair): the face b-a=44 is the
  single vertex (22,66), so (a,44+a), a<22, are dropped.
  y -> y+lam (preserves the envelope) normalises [x^22 y^65]P = 0.
  Cascade order: rho = (-1,1) (lines b-a = 44-L), i.e. down the Newton polygon
  from the slope-one face.
cell36: bb2 chart d=10, G=18, (36,54): top x^10 y^26 = (x^5 y^13)^2, envelope
  b<=18+a (a<=9, (9,27) excluded by the top form), a=10: b<=26; order (1,1).
"""
from lcascade import Cascade

P_MOD = 1000003

def cell88_supp():
    S = [(a, b) for a in range(23) for b in range(45 + a)
         if not (b == 44 + a and a < 22)]
    return S                                   # includes top (22,66)

def mk88(p=P_MOD, Lstop=None):
    """Lstop: keep only variables entering at layers <= Lstop (layers <= Lstop
    are unaffected by the others: a variable of deficiency j enters T only at
    layers > j, and c_t enters at layer 2(33-t))."""
    S = cell88_supp()
    drop = None
    if Lstop is not None:
        S = [(a, b) for (a, b) in S if 44 - (b - a) <= Lstop]
        drop = {t for t in range(-21, 34) if 2 * (33 - t) > Lstop}
    return lambda: Cascade(1, 3, 22, 33, S, (-1, 1), p=p,
                           fixed_zero=((22, 65),), drop_t=drop)

def cell36_supp():
    S = [(a, b) for a in range(10) for b in range(19 + a) if (a, b) != (9, 27)]
    S += [(10, b) for b in range(27)]
    return S

def mk36(p=P_MOD, rho=(1, 1)):
    # translations: y->y+t kills x^10 y^25; x->x+s would create x^9 y^27
    # (outside the envelope) unless compensated, so only y is normalised.
    return lambda: Cascade(5, 13, 2, 3, cell36_supp(), rho, p=p,
                           fixed_zero=((10, 25),))

def mk88_empty_lines(k=2, p=P_MOD, Lstop=None):
    """Sub-family: lines 1..k of P empty (first edge at (22,66) of slope >= (3... )),
    the support ansatz suggested (not derived) by the GGV chain (11,33)->(19/4,8)."""
    S = cell88_supp()
    fz = [(a, b) for (a, b) in S if 1 <= 44 - (b - a) <= k] + [(22, 65)]
    drop = None
    if Lstop is not None:
        S = [(a, b) for (a, b) in S if 44 - (b - a) <= Lstop]
        drop = {t for t in range(-21, 34) if 2 * (33 - t) > Lstop}
    return lambda: Cascade(1, 3, 22, 33, S, (-1, 1), p=p,
                           fixed_zero=tuple(fz), drop_t=drop)

"""Controls for the Laurent S-cascade (GF(p) layer table + Singular verdict).

usage: python3 controls.py NAME   (see SHAPES)
Positive: automorphism-type shapes (M = x pure) must admit J != 0 points,
          and a known explicit Keller pair must satisfy every constraint.
Negative: mixed-monomial (2,3)-shapes of max degree <= 100 (Moh 1983; also any
          Keller pair with a mixed-monomial top of P is non-invertible, since a
          coordinate's top form is a power of a linear form) must be J-empty.
J=0 control: P = F^2 (F polynomial) must satisfy all constraints with J = 0.
"""
import sys, time
from lcascade import Cascade
from singular_io import analyse

P_MOD = 1000003

def full_supp(dP, top):
    return [(a, b) for a in range(dP + 1) for b in range(dP + 1 - a)
            if a + b < dP] + [top]

# name: (al, be, r, s, rho, fixed_zero)
SHAPES = {
    "posA_x4_x2": (1, 0, 4, 2, (1, 1), ()),       # P=x+(y+x^2)^2, Q=y+x^2
    "posB_x3_x1": (1, 0, 3, 1, (1, 1), ()),       # P=y+x^3, Q=x
    "negC_x5_x2": (1, 0, 5, 2, (1, 1), ()),       # deg (5,2): no Keller (2 !| 5)
    "neg_6_9_xy2": (1, 2, 2, 3, (1, 1), ()),
    "neg_6_9_x2y": (2, 1, 2, 3, (1, 1), ()),
    "neg_10_15_x2y3": (2, 3, 2, 3, (1, 1), ()),
    "neg_10_15_xy4": (1, 4, 2, 3, (1, 1), ()),
    "neg_8_12_xy3": (1, 3, 2, 3, (1, 1), ()),
    "neg_14_21_x2y5": (2, 5, 2, 3, (1, 1), ()),
    "neg_14_21_xy6": (1, 6, 2, 3, (1, 1), ()),
    "neg_14_21_x3y4": (3, 4, 2, 3, (1, 1), ()),
    "neg_16_24_xy7": (1, 7, 2, 3, (1, 1), ()),
    "neg_16_24_x3y5": (3, 5, 2, 3, (1, 1), ()),
    "neg_18_27_x4y5": (4, 5, 2, 3, (1, 1), ()),
    "neg_9_12_xy2": (1, 2, 3, 4, (1, 1), ()),     # (3,4)-shape
    "posD_x6_x3": (1, 0, 6, 3, (1, 1), ()),       # P=x+(y+x^3)^2, Q=y+x^3
    "posE_x8_x4": (1, 0, 8, 4, (1, 1), ()),       # P=x+(y+x^4)^2, Q=y+x^4
    "posF_x6_x4": (1, 0, 6, 4, (1, 1), ()),       # deg (6,4): no Keller pair
}

def run(name, verbose=True):
    al, be, r, s, rho, fz = SHAPES[name]
    top = (r * al, r * be)
    dP = r * (al + be)
    C = Cascade(al, be, r, s, full_supp(dP, top), rho, p=P_MOD, fixed_zero=fz)
    Lmax = C.last_layer()
    eqs, jc, rows = [], None, []
    t0 = time.time()
    for L in range(0, Lmax + 1):
        e, j = C.constraints(L)
        eqs += e
        if j is not None:
            jc = j
        rows.append((L, len(e)))
    nv = len(C.names)
    res = analyse(eqs, jc, nv, P_MOD)
    if verbose:
        print("%s: vars=%d layers=%d eqs=%d  dim V=%s  J-locus empty=%s "
              "dim(J!=0 locus)=%s  (%.1fs)" % (name, nv, Lmax + 1, len(eqs),
              res.get("DIM"), res.get("JNZ"), res.get("JDIM"), time.time() - t0))
        if res.get("raw"):
            print(res["raw"][:800])
    return C, eqs, jc, res

if __name__ == "__main__":
    for n in sys.argv[1:]:
        run(n)

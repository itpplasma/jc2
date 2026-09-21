"""Newton-polygon certificate: for N and every (a,b) = (deg f, deg g) in the box [0..8]^2, compute the
leading u-coefficient of R_N(f,g) with generic f = fa u^a + ..., g = gb u^b + ... (fa, gb != 0).
Classification of the direction (a,b):
  'UNIQUE-FIXED'  : the top u-degree is attained by a single monomial of R_N with a fixed nonzero
                    rational coefficient (times fa^i gb^j)  -> no polynomial point of this shape;
  'EDGE(2:3)'     : 3a = 2b: the top face R_N^0(fa, gb) must vanish (weighted (2,3) direction);
  'EDGE-PARAM'    : the top u-degree is shared with / attained by a monomial whose coefficient is an
                    integration constant (possible exotic direction; e.g. (k,k) for even N via c_{N-1});
  'CONST-f'/'CONST-g': a = 0 or b = 0 (the vertical/horizontal line families).
Usage: python3 newton_box.py N [maxdeg]"""
import sys
from sympy import symbols, Poly, expand, S
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cascade import cascade, F, G

N = int(sys.argv[1]); M = int(sys.argv[2]) if len(sys.argv) > 2 else 8
b, R, consts, J = cascade(N, verbose=False)
PR = Poly(R, F, G)
fa, gb = symbols('fa gb')
cset = set(consts.values())
summary = {}
for a in range(0, M + 1):
    for bb in range(0, M + 1):
        if a == 0 and bb == 0:
            continue
        # u-degree of each monomial F^i G^j: a i + b j ; collect top ones
        # iterate: a single top monomial whose coefficient is one integration constant forces that
        # constant to vanish; set it to zero and look at the next top
        Rcur = R; forced = []
        while True:
            Pc = Poly(Rcur, F, G)
            top = max(a * i + bb * j for (i, j), c in Pc.terms())
            tops = [((i, j), c) for (i, j), c in Pc.terms() if a * i + bb * j == top]
            if len(tops) == 1 and (tops[0][1].free_symbols & cset) and len(tops[0][1].free_symbols & cset) == 1 \
                    and a > 0 and bb > 0:
                cc = list(tops[0][1].free_symbols & cset)[0]
                forced.append(str(cc) + '=0'); Rcur = Rcur.subs(cc, 0)
                continue
            break
        if a == 0:
            cls = 'CONST-f'
        elif bb == 0:
            cls = 'CONST-g'
        elif 3 * a == 2 * bb:
            cls = 'EDGE(2:3)'
        elif len(tops) == 1 and not (tops[0][1].free_symbols & cset):
            cls = 'UNIQUE-FIXED'
        else:
            cls = 'EDGE-PARAM'
        summary.setdefault(cls, []).append((a, bb, [(ij, str(c)) for ij, c in tops] + ([('forced', ','.join(forced))] if forced else [])))
for cls in ['UNIQUE-FIXED', 'EDGE(2:3)', 'EDGE-PARAM', 'CONST-f', 'CONST-g']:
    items = summary.get(cls, [])
    print(f"N={N} {cls}: {len(items)} directions")
    if cls != 'UNIQUE-FIXED':
        for a, bb, tops in items:
            print(f"   (a,b)=({a},{bb}) top monomials {tops}")

# Reviewer's pi_1 oracle (numpy root tracking + Hurwitz action; engine functions imported from the bb5 Opus
# reviewer's bm_oracle.py, a non-Sage code path). Own curves, own translate, own linear change.
# Usage: python3 zvk_oracle.py CASE OUT.g
import sys, numpy as np, sympy as sp
sys.path.insert(0, '../../bb5-shared-end-product/review-opus')
import bm_oracle as bm
x, y, s = bm.x, bm.y, sp.symbols('s')
def imp(px, py): return sp.Poly(sp.resultant(px - x, py - y, s), x, y).as_expr()
D = x**2 - y**3
W = (sp.Rational(3, 7), sp.Rational(-2, 5))
def tr(f, w): return sp.expand(f.subs({x: x - w[0], y: y - w[1]}, simultaneous=True))
C24 = imp(s - s**4, -s**2)                     # smooth non-graph (2,4) coordinate line y+(x+y^2)^2=0
G2 = imp(s**2 + s/3, s)                        # graph (1,2) x=y^2+y/3
CASES = {
 'nongraph24': [D, tr(C24, W)],                # generic translate: Lemma F predicts B_3 x Z, D'-meridian central
 'ctrl_cusp':  [D, G2],                        # NON-generic: partner through the cusp (0,0); Lemma F silent
}
bm.CASES = CASES
bm.A, bm.B = sp.Rational(-4, 23), sp.Rational(7, 29)
if __name__ == '__main__':
    bm.main(sys.argv[1], sys.argv[2])

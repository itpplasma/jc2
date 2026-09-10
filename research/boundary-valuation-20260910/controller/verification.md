# Controller verification of the arbitrary-jets family, and the pattern it fits

10 September 2026. Verification, not new mathematics.

## Verified independently

The family in research/cx-20260910/two-ended-falsify/jet-controls/
two-ended-arbitrary-jets.md was recomputed here with SymPy 1.14.0 at K=1,2:

    K=1: alpha=2, beta=3, deg P=30, deg Q=45
    K=2: alpha=3, beta=4, deg P=42, deg Q=105

In both cases [P,Q]-1 vanishes identically modulo x^K, [P,Q](x,0)=1, the marked
rows are exactly P(x,0)=x and Q(x,0)=0, and the obstruction coefficient
[x^K y^2]([P,Q]-1) equals 3*binomial(K+1/2,K) exactly: 9/2 at K=1 and 45/8 at
K=2, matching the stated formula.

WHY THIS MATTERS BEYOND ITS LANE. The family satisfies the rectangles, the
signed strip, original polynomial descent, both nontrivial proper-power ends
and the exact marked rows, while agreeing with a Keller pair to x-adic order K,
and it exists for EVERY K. So no verifier that inspects a FIXED finite jet
order can ever separate this sector, at any degree. That is a permanent control
of the same kind as the quadratic-versus-linear gap that killed the resultant
squeeze, and it should be applied to every future proposal here before any
effort is spent on it.

## The pattern, recorded because it is now fourfold

Four independent routes today reached an audited valid core and then failed on
one residual quantity:

- the resultant squeeze: the drop available from degeneration is linear in the
  degrees while the weight to be beaten is quadratic;
- the coefficient-ring route: invariants recover the punctured source line, not
  the finite normalization over the target;
- the CX property screen: every mined property breaks at the next member of a
  family of unbounded degree;
- the conductor decomposition N=(L-1)+2d+e: d and the conductor exponent are
  bounded by the marked row, but e is not, and three exact countermodels show
  it is not determined by marked rows, endpoint contacts, or fixed jets.

In each case the residual term is precisely the part measuring how far a
SELECTED object is from inheriting the FULL presentation. That is evidence that
the difficulty is not a missing trick adjacent to any of these routes, and that
a producer must consume the complete coupled equations rather than a selected
invariant of them. It is not a proof that no such producer exists.

The decomposition N=(L-1)+2d+e is nevertheless the best available handle on the
integer N, and strictly better than the squeeze this controller attempted on the
same integer: decomposing it into intrinsic parts is the right move where
bounding it from both sides was not.

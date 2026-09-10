# Solver-first tail intersection

AUTHOR ARGUMENT; independent mathematical review pending. The unchanged
high-vector alphabet is finite, but this computation removes the alphabet
restriction from ALL SIX lower coefficients: they range over C.

At z=1, write A(t)=A0(t)+sx+sy*t. All Magnus constants stay symbolic.
Constant translation A -> A+sx induces an invertible triangular change of
Magnus parameters, by

    (A+sx)^((9-h)/6)
      =sum(k>=0) binom((9-h)/6,k) sx^k A^((9-h-6k)/6).

Thus sx can be set to zero when testing existence of a tail solution. Terms
h>14 cannot contribute through T_(n-1), and the omitted h=3,9 terms are
polynomial target shears. This handles every complex sx, not only integers.

Use the eight equations with row indices 1,...,8, and separately
1,...,7,beta+1. In both selections the only relevant effective Magnus
parameters are h=1,2,4,5,6,7,8, with h=0 the fixed affine column.
The possible h=10 term first appears in row beta, which is omitted, and
its coefficient in row beta+1 is zero because A has no t^(n-1) term.
All h>=11 terms begin at row 2beta and are absent from both selections.
No active parameter is discarded.

Every selected tail entry is affine in sy. Indeed two insertions of the
coefficient sy at series index n-1 would have index 2n-2, larger than the
largest requested index m+beta+1. Only columns h=0,1,2,4 can depend on sy;
columns h=5,6,7,8 are fixed. Exact elimination of these four fixed columns
leaves a 4-by-4 affine pencil. A rank-deficient fixed block is preserved as
unresolved, never divided through. Its determinant is a polynomial of
sy-degree at most four. In the first selection beta=11 permits the sharper
bound three. The initial 3-by-3 proposal was wrong for beta=9: row8 contains
the sy coefficient of h=4. The final implementation and oracle use 4-by-4.

A valid full-tail branch must give a common complex root of the two
polynomials. Production computes their Sylvester determinant with the FIXED
proved bounds (4,4) for beta9 and (3,4) for beta11. It never replaces those
bounds with lower modular degrees and then infers characteristic-zero
coprimality. A nonzero modular Sylvester determinant is the reduction of a
nonzero rational determinant, and excludes every complex common root.
The coefficient compiler divides only by 6 and integers below 165. Row
elimination divides only by pivots nonzero modulo 65521, so every denominator
is invertible at that prime. This proves the lifting implication. If degrees
or ranks drop, the fixed-size determinant can vanish and the case survives.

Surviving modular systems receive rational exact pencil compilation and a
primitive integer polynomial gcd. Gcd one excludes all complex roots. A
nonconstant gcd is retained as an exact algebraic system requiring full-tail,
original Q-descent, and original-plane Jacobian verification. It is not a
Keller candidate. The high-zero family uses the separately reviewed-status
linear-remainder predicate, not a manufactured nonzero determinant.

For every successfully excluded high vector, the conclusion applies to all
six original complex lower coefficients, since their z=1 specialization
enters only through sx and sy. Both proper-power endpoints and original P
descent continue to hold by the strict interior support argument in DESIGN.md.
The companion sector remains q=9; no exclusion of arbitrary companion degrees
or unrestricted JC2 is asserted.

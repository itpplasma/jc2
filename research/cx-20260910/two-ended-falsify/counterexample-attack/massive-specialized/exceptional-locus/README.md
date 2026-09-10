# Exact complex high-coefficient locus pilot

Author computation and proofs; independent mathematical review pending.
No counterexample or universal exclusion is claimed.

The tested family is exactly the preceding massive-specialized family, but
one HIGH coefficient now ranges over all C, not a bounded integer box. There
are 16 sector/sign configurations and six axes, hence 96 declared complex
lines. Each line retains all six lower coefficients over C and all permitted
Magnus constants. Distinct axes overlap at high zero; do not count their
origins as disjoint cases. No claim covers arbitrary simultaneous nonzero
complex high coefficients.

## The precise new axis result

For (alpha,beta,a,b)=(5,9,1,1), high vector (0,0,0,0,0,T), the two full tail
determinants give a degree293 projection polynomial. All nine selected-tail
maximal minors refine it to degree211, whose squarefree strata are T=0 and
a degree146 polynomial. Exact regular gcd gives a linear equation in sy on
the latter stratum. No rational/integer root approximation is used.

The degree146 stratum is excluded by a unit 13x13 augmented full-high-tail
minor, modulo the good prime65521. Rows are
1,2,3,4,5,6,7,9,18,27,36,45,13. All twelve nonpolynomial Magnus columns are
retained. The parameter polynomial stays the same degree and denominators
are units. This is a characteristic-zero exclusion via polynomial
coprimality, NOT an inference from arbitrary modular linear inconsistency.

T=0 is the existing high-zero/linear-remainder theorem, in its stated
beta>=3, n=6beta,m=9beta scope. Therefore this entire complex axis, including
all six complex lower coefficients, is excluded in the stated family. This
is a narrow extension beyond the prior bounded high-coefficient census.

Evidence: axis5-lift.json; axis5-full-tail.json; full-tail-evidence.json;
local-pilot/line-05.classification.json. Symbolic projection/lift took about
four seconds locally, and the full-tail unit-minor calculation about0.04s.
The independent full-tail oracle passes226 checks. The initial projection
oracle passes499 checks. Cluster jobs2600967 and21749988 were submitted by
the controller; their final classifications belong to the controller's
returned records, not this local pilot statement.

## Why all lower sx values remain included

At z=1 write A=C+sx, where C has the same six high coefficients and sy but
constant coefficient normalized to zero. For the formal Magnus expression,

    sum_h nu_h A^((9-h)/6)
      = sum_h sum_j nu_h binom((9-h)/6,j) sx^j
                     C^((9-h-6j)/6).

Here h abbreviates the permitted index beta*h, and nu_0=1. Up to high-tail
order n-2=6beta-2, terms with h+6j>=15 start too late to contribute. Thus
translation changes the constants by a triangular polynomial transformation
with diagonal one and indices h -> h+6j. It is invertible by sx -> -sx.
The active indices are

    0,1,2,4,5,6,7,8,10,11,12,13,14.

This set is closed under +6 below15, except for the omitted polynomial
indices3 and9, which produce no negative tails. Index3 has exponent1 and
its translation is polynomial; index9 is constant. Leading nu_0 remains1.
Consequently existence of ANY complex constants solving all high tails for
C+sx is equivalent to their existence for C. We only use this at ONE z;
we do not claim that different z values permit different original constants.
No lower sx values are discarded by the fixed-z full-tail exclusion.

## Why the good-prime unit minor excludes over C

Let q(T) be the exact squarefree rational parameter polynomial, normalized
monic, and a(T) sy+b(T)=0 its exact linear gcd relation. Require gcd(q,a)=1
over QQ. Work in R=QQ[T]/(q); then sy=-b/a and the full high-tail matrix is
well-defined in R. Its thirteen columns are twelve unknown Magnus constants
and the fixed leading column. A solution would force every 13x13 minor to
vanish at its complex parameter root.

Choose a prime at which all written rational coefficients reduce and q
retains its degree. Require a invertible modulo q at that prime. Entries of
the matrix come from exact rational recurrences with denominators6 and
positive indices <= m+n-2; these too must be units. The production prime
65521 satisfies these explicit conditions in this pilot.

A computed 13x13 minor that is a UNIT in F_p[T]/(q mod p) proves the
characteristic-zero minor is a unit in R. One way to see this without
assuming integral Magnus constants is to clear the controlled denominators
and powers of a. The monic q and the cleared numerator have nonzero
resultant modulo p, hence nonzero rational resultant. Therefore they have
no common complex root. Equivalently, the norm of the minor is nonzero
modulo p and hence nonzero rationally. Thus ALL complex roots of this q
stratum are excluded, even if q is reducible over QQ.

This reasoning requires a FULL thirteen-column minor. A modular relation
p*nu=1 would be inconsistent modulo p but solvable over QQ; the checker
explicitly tests that a lower-rank modular inconsistency is not promoted.
Nonunit pivots, bad primes, nonlinear sy relations, and timeouts stay
unresolved. They are not exclusions.

## Degree and rank charts

The first stage uses full 8x8 determinants, not generic fixed-column row
reduction. Hence no high-parameter pivot is divided out. Rows are
1,...,beta-1,beta+1: at these rows the h=10 column vanishes (the beta+1 entry
uses depression), and h>=11 starts later. Four columns are independent of
sy and four are affine, giving determinant degree at most4. Each determinant
is recovered from five exact values; independent controls use other values.

Projection uses the Sylvester determinant at the actual generic sy degrees.
Degree drops may add projected roots, which remain until exact fiber gcd.
If both polynomials have sy-degree zero, the correct projection constraint
is gcd of their T-polynomials, not their conventional degree-zero resultant1.
Identically zero input determinants never imply exclusion. Gcds of all
fixed-column maximal minors record rank drops separately. Regular gcds split
squarefree T strata whenever a leading coefficient is a nonunit.

A v1 defect was caught after the pilot: when the second gcd input was zero,
the returned first polynomial lacked a final leading-unit test. A nonunit
constant could hide a sublocus. The frozen v1 source and receipt hashes are
preserved; slice_v2.py adds the missing final check. check_v2.py independently
checks512 fibers, including f=T,g=0,q=T(T-1). Safe postprocess.py RECHECKS
leading coefficient units over QQ before accepting any constant or linear
exclusion, even for v1 records. A failing record is unresolved and must be
refined from its checkpoint. The displayed axis5 closure has no defective
constant stratum and passes this additional guard.

## Running and verification

Dependencies: python-flint0.9.0; SymPy for independent oracles. The controller
prepared venv/bin/python under ~/jc2-runs/20260910-continuation on each host.

    python check.py
    python check_v2.py
    python check_full_tail.py axis5-lift.json axis5-full-tail.json --output replay.json
    python postprocess.py /absolute/locus-runs --budget 60 --index 5

run_array.py declares indices0..95, config=index//6 and axis=index%6. Each
subprocess has a hard timeout; successful projection is checkpointed before
lifting. Raw exact coefficients remain remote, accompanied by hashes;
classification files are compact. A timeout is unresolved, not empty.
postprocess.py hard-bounds each full-tail followup, checks source identity,
and preserves receipts. It can be run on each line independently.

These are necessary-tail exclusions before original Q descent. There is no
surviving candidate to which Q descent/noninvertibility has been certified.
If a factor survives full tails, original Q descent and direct original-plane
Jacobian verification remain mandatory. Its being a complex algebraic
coefficient locus does not itself solve those remaining equations.

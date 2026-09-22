# Independent Luna audit: mu6 nodal descent

Date: 2026-09-22.  This is an independent audit of the frozen one-node
candidate and the separately frozen two-node extension.  It does not alter
either author file, the queue, or authoritative graph state.

## VERDICT

VERDICT: PASS.  This is scoped exactly as below; I find no invalid bridge in the reviewed
one-node descent or in the added two-node D=2 extension.

## REVIEWED SCOPE:

The one-node implication is: an irreducible polynomial parametrized plane
curve with normalization A1 and exactly one affine ordinary node has, after
an ambient polynomial automorphism, coordinate degrees (2,3).  Applied to
the actual mu=6 C1 source, this contradicts the reviewed profile constraint
N1 >= 6 (indeed the terminal degree is 2).

The added scope is the same implication for exactly two affine ordinary
nodes, using the strict gcd>1 clause in the Corollary-6.5 sum.  It gives a
terminal pair among (2,3), (2,5), (4,6), hence minimum coordinate degree at
most 4, again contradicting the same actual-source profile constraint.

This is not a claim for three or more nodes, nor a universal JC2 proof.

## FIRST BAD BRIDGE: none

None in the stated scope.  The only adapter that must be made explicit is
that Lemma T is reapplied to the transformed actual Keller pair, rather than
silently treating a nonlinear target automorphism as a linear direction
change; the adapter is supplied in the evidence below.

## EVIDENCE:

### Frozen inputs and primary source

The reviewed proof is
`proof.md`, SHA256
`4bfa96bbf2282b3a677af3e25b25e7706098e7ca28cca6290aad8610a6b249d1`,
against base
`5fb673206e91347fda3b56266829a8f804c22e86`, with addition-patch SHA256
`a89ac37c254264be6f41c84d942353321cecb3c889cf672a5647d55e452787b2`.
The two-node extension is SHA256
`d5388fd8055f450b7b362b5f0d23cb09f6a54fa09e582eb78d6a2129020ebd65`,
with addition-patch SHA256
`d5c136b38ec6b61782756ee3e1f4bd7673362b475b3ebe159497b1146704a26c`.

I read García Barroso--Płoski, arXiv:1208.0913v1, pp. 22--23 (Theorem
6.4 and Corollary 6.5), with the preceding approximate-root and conductor
statements, from the exact PDF SHA256
`f9af327748bbc4f3d31934510ec0fcbf3c547dc39f79d61278962cab69cc15`.
The source gives one branch at infinity, `n'=n-m`, `d=gcd(m,n)`, and

    c <= (n-1)^2 - (n/d-1)(n-n')

for the conductor `c` at infinity.  The source's Theorem 6.4 makes every
omitted approximate-root summand nonnegative, and Theorem 3.2 supplies
`n_k>1` and final gcd 1.

### One node

For projective degree `n` and one finite ordinary node, the plane arithmetic
genus gives `c_infinity=(n-1)(n-2)-2`.  Substitution in Corollary 6.5 gives

    (n/d-1)m <= n+1.

Writing `m=da`, `n=db` with coprime `a<b` gives
`d(ab-a-b)<=1`.  If `a=1`, the pair is divisible and the elementary target
shear removes the leading power.  If `a>=2`, the only nondivisible pair is
`(a,b,d)=(2,3,1)`.  Thus repeated target shears terminate at (2,3).

The shear argument is valid: swaps order the degrees; equal leading degrees
are reduced by a linear shear; and if `n=km`, subtracting the leading
coefficient multiple of `p^k` strictly lowers the larger degree.  Polynomial
target automorphisms preserve the affine node count and normalization.

### Two nodes

For two finite ordinary nodes,
`c_infinity=(n-1)(n-2)-4`, so the base Corollary-6.5 inequality is

    d(ab-a-b) <= 3.

If `d>1`, the omitted sum is strictly positive: `d=e_1>1` forces at least
one approximate-root stage (`e_h=1`), and each `k>=2` summand is positive by
Theorem 6.4, `n_k>1`, and the increasing `e_{k-1}b_k` sequence.  Hence the
integer bound is strict, giving `d(ab-a-b)<=2` for `d>1`.  Enumerating
coprime `a<b` then leaves exactly

    (m,n) = (2,3), (2,5), (4,6).

The minimum degree is at most 4.  This is the extension's only new source
input; it is not used for the one-node argument.

### Transfer to the actual source

Let `alpha` be the descent automorphism and set `F'=alpha o F`.  Then `F'`
is still a Keller pair with a nonzero constant Jacobian, the same field
degree, source
normalization, finite node data, and profile data (transported by the target
isomorphism).  The first coordinate of `F'` is precisely the descended
coordinate on `alpha(C1)`, so its new projection degree is 2 (or at most 4
in the two-node extension).  Lemma T is a statement about an actual Keller
source pair, so it can be applied to `F'`, not merely to linear combinations
of the original pair.  Its generic-fibre hypothesis is also preserved: in
characteristic zero a Keller coordinate cannot be a nontrivial composite
`h(R)`, since `d(h(R))` would vanish on a fibre; hence the standard primitive
generic-fibre criterion applies to the transformed coordinate as well.  This
makes the nonlinear-automorphism adapter explicit.

The reviewed profile-specific Lemma T then forces `N1>=6` in every relevant
direction (and the weaker reviewed generic constraint already suffices when
the terminal degree is at most 4), contradicting the descended coordinate
degree.  No old pencil genus or pole partition is transported as an
unproved invariant.

### Exact C2 shortcut

For the proposed `(6,12)+(2,4)` C2 case, normalize
`X=s^2`, `Y=s(s^2-r)`, `r != 0`, so
`c2=Y^2-X(X-r)^2`.  The finite intersection number is 2.  The nonzero
constant and node hypotheses in the candidate force the stated nontrivial
terms, and `deg(c2 o phi1)=2`; since `deg X(X-r)^2=18`, the resulting Y
degree is 9.  This produces a one-node `(6,9)` pair, while its conductor
data are `c_infinity=54` and Corollary-6.5 upper bound 52, an exact
contradiction.  The shortcut is therefore sound and is independently
subsumed by the one-node descent.

### Independent behavioral oracle

I wrote a self-contained SymPy oracle, without importing the candidate or
repository characterization.  It checks immersion, divided-equation
resultants, squarefreeness, tangent determinants, exact target-shear descent,
and the conductor mutations.  It certifies the (2,3) one-node control, the
(2,5) two-node control, and the reviewed hostile four-node (6,9) control.
The two-node mutation (6,9) is equality without the strict gcd>1 term and is
rejected once strictness is restored; the four-node control remains allowed.
The receipt records the commands and output `FAILS 0 []`.

## REPLACEMENT ARGUMENT: none required

None required.  The explicit transformed-pair adapter above is the needed
scope condition on the Lemma T application.

## CONDITIONAL SUFFIX THAT SURVIVES:

The profile-specific contradiction, including the C2 `(6,12)+(2,4)` shortcut,
survives exactly for one node and for the separately proved two-node D=2
extension.  The ambient descent itself remains valid whenever the stated
finite-node conductor inequality supplies the corresponding terminal bound.

## UNNECESSARY DEPENDENCIES:

The adjacent Theorem 6.9, old pencil genus/pole partitions, and any
three-plus-node classification are not load-bearing.  The node tangent
extension of Lemma T is also not needed for the terminal degree at most 4;
the reviewed generic profile constraint already gives the contradiction.

## NON-CLAIMS:

This report does not certify the unrestricted JC2 target, does not promote
the result beyond two nodes, and does not independently review the separate
elliptic theorem.  The four-node control is hostile evidence only, not an
exclusion.

## REOPENING CONDITION:

Reopen if the primary-source hypotheses (one branch at infinity, permissible
characteristic-zero approximate-root setup, or the strict omitted-sum
application) fail for the transformed parametrization; if Lemma T is formally
restricted to the original untransformed pair rather than every actual Keller
pair; or if an exact oracle control contradicts the recorded node/conductor
arithmetic.

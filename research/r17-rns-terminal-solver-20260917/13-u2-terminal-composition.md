# Literal U2 / conductor / U5 composition after the all-row RNS reduction

17 September 2026. Status: AUTHOR-PROOF interface audit; imported theorem
statuses are preserved. Terminal verdict: OPEN.

This note records exactly which existing consumer hypotheses are now available.
No theorem is invoked by analogy.

## 1. Literal U2 table

| RNS statement now proved on this branch | Candidate U2 consumer | Exact U2 hypothesis | Satisfied? | Missing statement |
|---|---|---|---|---|
| `p0=a^r`, `q0=beta a^s` on the x-edge | mixed-subring classification | `P=F(x,S)`, `S=y L(xy)`, with nonconstant `L` | NO | membership of every original monomial in that same mixed subring |
| `(r,s)=(2,3)`: `a | p1` | BP one-unsaturated-row theorem | after one fixed original chart, every other negative row is divisible by the displayed power of `L` | NO | divisibility of all remaining native rows; one edge divisor is insufficient |
| `(r,s)=(2,3)`: exchanged theorem `b | p1_y` | source-line lemma | all positive-y coefficients have a common root | NO | divisibility/vanishing for every positive-y coefficient, not just the first row |
| note 11: if `v>u`, `b=x^u`; if `u>v`, `a=y^v` | source-line lemma | same common-root condition on all positive-degree coefficients | NO | lower rows can still reach the corresponding axis |
| note 12: first mixed Newton face at the monomial short edge has no simple nonzero root | BP escaping-graph mechanism | a two-row binomial initial polynomial with a proved simple nonzero root | NO, by design | surviving face is repeated-root rather than binomial-simple |
| constant-row classifier: root multiplicity `m!=u` on x-edge and `m!=v` on y-edge | RB repeated-block theorem | exact polynomial `y*(yL(xy)-1)^r+D(x)` (or exchanged form) | NO | no legal transformation from a general repeated mixed face to RB form |
| both edge roots monomial when the longer/shorter ratio is nonintegral | mixed-subring/source-line | exact global ring form or all-row common-root property | NO | interior rectangle remains unrestricted subject to coupled native equations |

Thus no U2 theorem is currently callable. The closest arrow is the source-line
lemma: on the monomial short edge it is enough to prove that every remaining
positive-degree coefficient is divisible by the short-axis variable. The
second closest arrow is BP: prove that the first repeated mixed face admits at
most one genuinely unsaturated native row after extracting the forced powers.

## 2. The new finite-support alternative

Notes 11--12 give the following exact alternative for a hypothetical RNS
solution. Exchange x,y if needed so `v>u`. Then

    b=x^u.                                                   (1)

The source-line lemma guarantees a positive-y row of P not divisible by x.
Let E be the first lower mixed Newton face of

    t^(rv)(P(x,t^-1)-p)

leaving `(ru,0)`. Note 12 proves:

    every nonzero root of its face polynomial G has multiplicity >=2. (2)

Therefore the remaining polynomial obstruction has become:

    monomial short edge
      + repeated first mixed face
      + full opposite-edge corrected tower
      + finite native support
      + nonzero endpoint row.                                 (3)

This is strictly narrower than the old statement “several interacting
unsaturated rows”.

For `(r,s)=(2,3)`, the first ordinary lower row also has the literal divisor
from note 09. Hence any construction of (3) must satisfy both the repeated
mixed-face condition and the first edge divisor. The old note-08 repeated-root
control fails before reaching (3): its third corrected row has a pole.

## 3. Conductor interface

The current conductor worker proves, in its monic primitive frame,

    Cnd_(B,A)=H A,
    H=R_V(x,P,Q)/P_y,
    Norm(H)=I^2,                                            (4)

and identifies `H` unit <=> normalization already equals the polynomial
subring. It explicitly does NOT prove H is a unit.

The RNS edge data above live at infinity/formal Newton faces. No exact identity
has yet been proved which sends a repeated mixed-face multiplicity to a
height-one zero of H. In particular:

* a pole of a corrected `T_j` is a failure of a rational edge expression to be
  polynomial; it is not automatically a conductor divisor;
* the endpoint polynomial W can have zeros even in algebraically consistent
  single-edge models, so `W=0 => H=0` would be false without another argument;
* the rational bracket-one control of note 12 has finite poles but is not a
  polynomial mate, so it cannot calibrate (4) as a Keller example.

The useful handoff to the conductor lane is therefore precise rather than
terminal: if it can prove that a repeated face in (3) yields a collision of
monogenic inverse sheets, then its divided-difference/conductor identities may
turn (3) into `H` nonunit. Conversely the present conductor theorem does not
exclude (3) by itself.

## 4. Exact U5 upstream/downstream composition

The U5 packet proves the following conditional reduction. A degree-minimal
polynomial Keller nonautomorphism can be brought, by explicitly legal source
maps and target normalizations, to exactly the rectangular RNS class. The RNS
no-solution statement is therefore the missing antecedent in that reduction.

If one proves

    no full polynomial solution of RNS exists,                         (RNS-0)

then the degree-minimal nonautomorphism is impossible. Equivalently the U3/U5
positive-weight cancellation theorem applies at every non-affine stage. The
recorded target/source degree descent strictly decreases the positive integer
`deg P+deg Q`, so it terminates at an affine pair.

If the legal move sequence is

    F_N=T o F o Sigma=L,

where L is affine, U5 note 05 gives the actual inverse

    (A,B)=Sigma o L^(-1) o T.                              (5)

Every map in (5) is polynomial and the four identities are checked by
composition:

    A(P,Q)=x,       B(P,Q)=y,
    P(A,B)=U,       Q(A,B)=V.                              (6)

This is a complete terminal consumer **conditional on (RNS-0)**. The current
branch has not proved (RNS-0), so (5)-(6) must not be promoted to an
unconditional JC2 proof.

## 5. What would now be sufficient

Any ONE of the following exact statements would close the relevant arrow:

1. **Repeated-face exclusion.** Every repeated first mixed face in (3) forces
   an affine critical point of P. Then the monomial short edge is impossible,
   hence RNS-0 follows.
2. **Source-line propagation.** From (3), prove x divides every positive-y
   coefficient of P (or the symmetric statement). U2's source-line lemma then
   contradicts a Keller mate.
3. **BP saturation.** Show all but one mixed row in (3) have the literal
   powers required by U2 BP. BP then excludes the remaining row, with no mate
   degree bound.
4. **Conductor collision.** Prove (3) forces the conductor H in (4) to have an
   irreducible factor, and consume an independently proved Keller theorem
   excluding such a factor. The latter exclusion is NOT currently available.
5. **Explicit finite solution.** Produce P,Q satisfying the full native RNS
   equation. U5's degree theorem then makes it a genuine JC2 counterexample.

At this checkpoint none of 1--5 is proved.

OPEN

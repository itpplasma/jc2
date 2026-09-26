# A special (4,6) two-cusp family has no complete Keller source

24 September 2026. AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED, pending review.
Reader: the R6 coordinator and an independent proof reviewer.

## Claim and carrier

The reviewed scalar counting control admits two missing index-two,
residue-one primes with total missing degree e=4, c=2, I=2, L=0 and
cover degree mu=9. Its explicit special (4,6) curve does not admit the
required global source. More generally, for every nonzero complex v, put

    p(t)=t^4-2t^2,
    q_v(t)=t^6-3t^4+3t^2+v(t^3-3t),
    C_v=image(p,q_v).

No C_v is the complete irreducible nonproper divisor of a noninvertible
plane Keller map, at any actual missing-prime indices or residue degrees.
The theorem concerns this literal one-parameter family. It neither asserts
protected-rigid membership nor covers all special (4,6) curves or R6(c).
Its useful consumer is the simultaneous two-prime filling programme: this
entire family must be removed before supplying a candidate carrier.

For v outside {0,+/-4,+/-sqrt(2),+/-4i}, the full affine complement group
is Z. It is also Z at v=+/-4 and +/-sqrt(2). At v=+/-4i a three-branch
point contradicts the reviewed I=2 original-source count. Thus the source
exclusion does not require a claim about the complement at these last
two parameters.

## Normalization and finite singularities

Let F_v(x,y)=Res_t(p(t)-x,q_v(t)-y). The exact identity checked in
check.sage and independently through the trace pairing in trace.sage is

    disc_y(F_v)=-256 v^4 x (x-3)^2 (x+1)^6 H_v(x)^2,
    H_v(x)=4(x+1)^3+12v^2 x-4v^2+v^4.

F_v is monic of y-degree four. For v nonzero its discriminant is a
nonzero polynomial, so the four q-values over a generic p-fibre are
distinct. Hence the parametrization is birational and is the A1
normalization of its irreducible image. Also

    p'=4t(t^2-1), q_v'=3(t^2-1)(2t(t^2-1)+v),

so their gcd is t^2-1. At t=+/-1, p''=8; both image branches have
multiplicity two and total intrinsic excess I=2. They map to distinct
points (-1,1-2v), (-1,1+2v). The second/third derivative determinants are
-96(v-4) and -96(v+4), respectively. Except at +/-4 both are ordinary
cusps; at +/-4 one remains multiplicity two but has higher contact.
There are no other singular individual branches. Since the leading
term of q_v^2-p^3 is 2v t^9, every nonzero parameter is special infinity
in the literal (4,6) degree convention.

Away from the listed exceptional set, the cubic H has distinct roots
separated from 0,-1,3. The finite discriminant has a simple fold at 0,
two ordinary cusps over -1, and four ordinary nodes (one over 3 and one
over each H-root). At a root away from 0,-1, the p-fibre is separable;
discriminant order two gives exactly one pair of graph branches meeting
transversely. This accounts for every finite singularity. The known
e=4,c=2,mu=9 ledger therefore passes its old scalar checks on this open
family; the full-complement obstruction below adds genuinely new data.

## Constant complement on the open parameter set

The reduced x-discriminant on the open set is

    N_v=x(x-3)(x+1)H_v(x).

Its x-leading coefficient is 4, and direct exact elimination gives

    disc_x(N_v)=-62208 (v-4)^2(v+4)^2 v^8
                        (v^2-2)^4(v^2+16)^6.

Consequently N has six distinct finite roots for every v in the
connected complex set U=C minus {0,+/-4,+/-sqrt(2),+/-4i}. The reviewed
Lemma LC of bb5-r6c-class-statement applies: fixed monic fibre degree,
fixed discriminant degree and root count identify the affine
Zariski--van Kampen presentations along every local parameter path.
It allows the two distinct cusps to have the same x-coordinate. No
projective relation or additional infinity relation is imposed.

At v=1, certified Sirocco braid monodromy in the x-projection yields six
braids on four strands. Sage's affine presentation simplifies to one
generator and no relators, hence Z. The saved braids are in bm.sobj and
printed in check.log. A separate free-word Artin implementation followed
by GAP Tietze simplification gives the same one-generator presentation
(oracle-artin.log). The independent coordinate projection onto y, with
six fibre points, also gives Z (oracle.log). Thus LC proves Z on all U,
not merely on the real parameter interval containing 1.

The finite computation is over QQ, without a degree cutoff or approximate
parameter specialization. Sirocco's certified continuation supplies the
braids; no arbitrary floating-point braid is used as a proof oracle.
The independent symbolic oracle computes the determinant of
Tr(q^(i+j)) in QQ(v,x)[t]/(p(t)-x), rather than another resultant.
It recovers the displayed discriminant and rejects a mutated identity.
The group routine returns Z on y^2=x, the two-generator trefoil
presentation on y^2=x^3, and Z^2 on y^2=x^2. These controls distinguish
cyclicity from merely having cyclic abelianization.

## Exceptional nonzero parameters

Replacing t by -t identifies C_v=C_-v. The implicit equation contains
only even powers of v, so the v=4 and v=sqrt(2) equations both lie over
QQ. Direct certified x-projection computations give Z in each case;
independent Artin/GAP reconstruction of their saved braids also gives
one generator and no relators. These are the exceptional-*.log and
oracle-artin-*.log certificates. They do not use a specialization
continuity assertion across the exceptional set.

At v=4i, the three distinct normalization parameters sqrt(3), -sqrt(3),
i all map to (3,9). Their p-derivatives are nonzero. Their dq/dp slopes
are 3+sqrt(3)i, 3-sqrt(3)i, and 0, respectively. The fourth parameter
-i maps to (3,-23). Thus there is an ordinary triple point. The case
v=-4i is the same image under t -> -t. On the complete original Keller
source the reviewed identities are

    mu=1+3e-2c-L, n_y=mu-b_y e-Delta_y,
    c>=1, L>=0.

At this three-smooth-branch point b_y=3 and Delta_y=0, giving
n_y=1-2c-L<0. This excludes the two remaining parameters for every
actual prime decomposition, by the same argument as the reviewed Q3
filter. No numerical passport is substituted for actual prime data.

The parameter v=0 is deliberately excluded from the theorem: the
parametrization factors through z=t^2-1, with p=z^2-1, q=z^3+1. Its
image is a translated ordinary cusp, with intrinsic excess one and
nonabelian trefoil complement. Treating its resultant as a reduced
degree-four defining equation would be invalid.

## Original-source consumer and remaining boundary

For a hypothetical original Keller source X=A2 with complete nonproper
divisor C_v, its connected finite etale complement cover has degree mu.
When the target complement group is Z, its transitive monodromy image
is abelian. The reviewed transfer/fixed-sheet argument supplies a fixed
sheet for a positive target meridian from an affine retained source
component. A transitive abelian action is free, so that meridian is
trivial. Meridians normally generate the complement, hence mu=1. This
is exactly the reviewed abelian-image consumer of the Q4 packet and
requires the complete original divisor, not an anonymous cover.

The decisive input is two-dimensional: plane-curve braid monodromy,
the original-plane transfer consumer, and at the triple point the
chi(A2)=1 source ledger. The three-dimensional normalization control
has a surface nonproper locus and satisfies none of these carriers.

This uniform exclusion removes the explicit previously reviewed scalar
control at v=1 and all nonzero deformations displayed above. No actual
two-prime carrier or common cap marking is produced. The unchecked
(4,14) simultaneous-cap packet cannot supply one: its Q4 carrier has
already been excluded and its collar contract is conditional. A new
carrier needs a different family and a complete source action before
signed filling. A fold relation alone was not used to delete a generator
from each cusp-adapted frame; that would require missing connector data.

## Dependencies and reproduction

All exact source revisions and hashes are recorded in freeze.json.
Relevant reviewed inputs:

- research/autonomous-20260923/r6-i2-sp-producer-low/proof.md and
  review-luna/review.md: scalar ledger, source identity and v=1 control.
- research/coord-20260922/bb5-r6c-class-statement/proof.md and
  review-opus/review.md: Lemma LC and its precise monic hypotheses.
- research/coord-20260922/bp1-r6-q4-marked-quotient/proof.md and
  review-luna-low/review.md: complete original-source abelian-image consumer.
- research/coord-20260922/bp1-r6-q3-source-filter/proof.md and
  review-luna-max/review.md: independently reviewed triple-point filter.

Run each local Sage file with timeout 120 from the repository root.
exceptional.sage takes 4 or sqrt2. The independent Artin oracle is
research/coord-20260922/bb5-r6c-class-statement/zvk_own.sage, with each
saved bm*.sobj as its argument. All successful runs finished below the
cap. Failed initial control/API calls are preserved with their tracebacks
in *initial-failure.log; the repaired complete runs returned zero.

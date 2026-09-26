# Q4 attack: a marked nodal quotient instead of a new braid computation

24 September 2026. **PROPOSAL / CONDITIONAL composition, not a proof.**
Source base: `ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6`.
This report changes no authoritative status. In particular the global
identification of the external braid relation subgroups is a checkpoint,
not an established conclusion of this report.

## Exact proposed implication

Let `alpha` be any of the eleven roots of the reviewed Q4 polynomial,
and let `C_alpha` be the reviewed `(4,14)` curve below. Prove that every
action of `G_alpha=pi_1(C^2\C_alpha)` whose two actual tacnode branch
meridians commute factors through a marked cyclic quotient. The actual
Keller normalizer supplies this commutation by branch separation, so the
reviewed cyclic-complement consumer would exclude `C_alpha` as its complete
irreducible nonproper divisor, at every degree. This would not require an
actual two-prime cap, a degree-nine census, or a numerical Q4 braid run.

## Source-pinned inputs

All paths refer to the source base above.

1. `research/coord-20260922/bb5-r6c-class-statement/proof.md`, sections 2-4,
   and `review-opus/review.md`: independently reviewed family theorem

       p(t)=t^4+4t,
       q_a(t)=Pol_w(w^7-(3a/10)w^5+a*w^3+(70-6a)w), w^2=p(t),
       pi_1(C^2\C_a)=Z whenever a is outside E.

   Here `E` is the explicit finite zero set of
   `lc_x(f10)*disc_x(f10)*Res_x(f10,x+3)*Res_x(f10,x^2-3x+9)`.
   Its squarefree defining polynomial has degree 32. The theorem covers
   every complex parameter outside E, not only the computed sample `a=1`.
   Its review explicitly excludes a claim that the family covers all R6(c).
2. `research/coord-20260922/bp1-r6-q4-source-filter/proof.md` and
   `review-luna-max/review.md`: all Q4 roots have two A2 cusps, eight nodes,
   and one A3 tacnode. At the tacnode coordinate `x0`, `p(t)-x0` is
   separable; precisely two q-values coincide, the two others are distinct
   from each other and from that value. The colliding graph branches have
   contact exactly two. `x0` misses the fold and both cusp abscissae.
3. `research/autonomous-20260923/r7-trigonal-degree11-low/proof.md`, section
   4, and `review-astra/review.md`: the reviewed full marked replacement of
   an A3 disk by two A1 disks, using one external connector and an embedded
   two-strand disk. Its published application is trigonal and degree eleven;
   extending that local replacement inside the Q4 four-strand presentation
   is new work and requires its own review.
4. `research/connector-20260923/multi-active-saturation/proof.md`, section
   2, and `review-luna/review.md`: actual branch factors on different smooth
   analytic branches have disjoint moving supports, including at arbitrary
   tangencies. This supplies commutation in the source representation.
5. `research/coord-20260922/bp1-r6-q4-marked-cover/{result.md,review-luna-max/review.md}`:
   the local S9 witness passes local relations but supplies no global
   connector-conjugated complement representation.

## The local smoothing to establish

At any fixed Q4 root `alpha`, the exact discriminant is

    disc_y F_a = unit*(x+3)*(x^2-3x+9)^3*f10(a,x)^2,
    F_a=Res_t(p(t)-x,q_a(t)-y), monic of degree four in y.

At `alpha`, `f10=(x-x0)^2*f8`, with f8 squarefree and disjoint from all
other named abscissae. Also `lc_x(f10)=2250000*(a-28/3)^2` is nonzero at
alpha. Choose a small closed x-disk Delta around x0, disjoint from the
fold, cusps and eight other node disks. For a sufficiently small parameter
disk around alpha, no discriminant point escapes to infinity or crosses
these disk boundaries. For a nearby `a'` outside E, the two roots in Delta
are simple: the tacnode splits into two nodes; all other local events persist.

Because p is unramified over Delta, its four roots are analytic branches
there. The exact repeated-y certificate should provide a transported
vertical disk containing only the two colliding q-values, with both other
q-values outside it throughout the small product neighborhood. Its braid
subgroup is B2 embedded in B4. The special braid is sigma^4; the two nearby
node braids are sigma^2, with the same outer connector gamma. Internal
B2 conjugations do not alter sigma^2. A possible third/fourth-strand
entanglement in gamma must be retained, never independently removed.

## Quotient orientation and the first global bridge

Fix one regular fibre and its free group F4, with common external stems to
all the selected disks. Let `r,s` denote the two meridians transported by
the SAME gamma. The desired statement is

    G_near = G_alpha / <<[r,s]>>,                       (Q)

induced by the identity on the four fixed fibre generators. The orientation
is from the special tacnodal group onto the nearby nodal group. The
sigma^2 fixed relations are `[r,s]=1` and imply the sigma^4 fixed relations;
the reverse implication is false.

**First unverified bridge:** after identifying F4 along the parameter path,
prove that every braid relation subgroup outside Delta stays identical.
Give the actual simultaneous choice of base fibre, boundary loops and
external stems, and use the collision-free fibre configurations over them
to identify their Artin automorphisms. Then affine van Kampen for the monic
quartic presents the FULL groups; it has no extra projective infinity
relation. This is the required global argument, even though no explicit
numerical word for gamma is needed.

If (Q) is proved, an actual source representation has `[rho(r),rho(s)]=1`
and therefore factors through G_near. By bb5, `G_near=Z`. The quotient
preserves the generic meridian and the whole image group, hence preserves
transitivity. The reviewed abelian/cyclic source consumer then contradicts
the noninvertible original-plane source. Small punctured neighborhoods
outside E exist around every Q4 root, so this argument would cover all
eleven directly, without assuming topological Galois transport.

## Cheapest falsifier and closest controls

First check the exact discriminant and repeated-y certificates for a failure
of pair-disk isolation, an extra moving discriminant crossing Delta, or loss
of leading coefficient near alpha. Any such failure invalidates the proposed
local replacement. Next, a changed external braid relation after the stated
transport would refute (Q); preserving only local exponent sums is inadequate.

The reviewed local S9 witness cannot falsify (Q): it lacks the external
relations and is nontransitive. The Artin-four control
`r=(12), s=(13)(24)` satisfies the tacnode relation but not commutation;
it blocks dropping the actual-source branch-separation premise. Q3's triple
point obstruction is unrelated. The dimension-two input is the plane-curve
van Kampen presentation plus actual missing-branch separation; the C3
normalization control supplies neither. No R6 class or JC2 claim is made.

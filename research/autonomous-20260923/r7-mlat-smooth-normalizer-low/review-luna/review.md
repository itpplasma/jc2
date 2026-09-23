# Independent Luna review: smooth normalizer on the excess-one carrier

VERDICT: PASS

REVIEWED SCOPE:
The frozen theorem at base `54160ece15327b437a31a1dc068340a863087f0b`, candidate patch SHA256
`bfbe820b0e475b5b031c388deec681bbcf44a16bb948b55f4e977251fdce0c87`, and proof SHA256
`5fd48dafc7cd21fca9f92ef80688f684ca3c1549a9da90c962f72d4f42a4d406`.
Under the reviewed actual-plane excess-one carrier, including Theorem A's
dense irreducible-normalizer scope, Orevkov 5.2, and the stipulated unique
positive-excess point with generic index two and image branch of type
`A_(n-1)` for odd `n`, the full finite normalizer is smooth. The result also
covers the admitted `A_(3k-1)` cases with odd `k`. At the specified `mu=6`
cell it follows that both missing components are smooth in the normalizer
and every local link discriminant group is zero, for every allowed complete
tubular transport.

FIRST BAD BRIDGE: none.

EVIDENCE:

1. **Frozen inputs and transfer scope.** I recomputed the proof and all cited
   input hashes; they agree with `freeze.json`. Theorem A is used only for
   the actual integral-closure normalizer, which is irreducible with the
   original `A^2` dense open. Its earlier general-statement caveat therefore
   does not affect this application. The excess-one review supplies the
   unique point, `d_x=m_i+1=3`, `m_i=2`, the other local equalities, and the
   admitted cusp type. Orevkov's reviewed interface is exactly the
   zero-excess implication used here: `d_x=m_i` forces the image branch to
   be smooth. MLAT is used only after smoothness, to identify the proposed
   finite-link consumer; its reviewed multiple-missing-curve scope applies.

2. **Zero-excess points.** For each other missing point, Orevkov makes its
   sole image branch smooth. Other target branches through the same target
   point have trivial meridian action on this local orbit: a meridian can be
   taken near a smooth point of that other branch away from the distinguished
   branch, where it bounds a disk in the complement of the distinguished
   branch. Thus the connected local orbit cover factors through the
   complement of one smooth disk, whose fundamental group is `Z`. Its
   transitive degree-`m_i` action is the unique cyclic `m_i`-cycle action.
   The finite normal extension is the normalization in that cover's
   function field, hence is the smooth model `(s,t) -> (s^m_i,t)` (including
   `m_i=1`). This rules out singularities at every zero-excess point without
   assuming that distinct target branches have distinct image points.

3. **Positive-excess cusp.** Write `n=2h+1`. The torus-knot meridians have
   relation `(ab)^h a=(ba)^h b`; on the degree-three orbit each is a
   transposition by the generic index two. They must be distinct, or their
   generated action would not be transitive. In `S_3`, distinct
   transpositions have product of order three, and the relation is
   equivalent to `(ab)^n=1`. Hence `3|n`; since `n` is odd, `n=3k` with odd
   `k`. Simultaneous conjugacy leaves one transitive representation. The
   finite map `(u,z) -> (u,z^3-3u^k z)` has discriminant proportional to
   `v^2-4u^(3k)`, so its branch is exactly `A_(3k-1)`; it is finite and its
   degree-three complement cover is connected. Its simple meridians give
   the same unique representation. Uniqueness of the unbranched cover and
   of its normal finite extension identifies the actual germ with this
   smooth source. Other target branches act trivially on this orbit as in
   item 2. A singular ramification curve for `k>1` does not imply a
   singular ambient normalizer.

4. **Completeness and `mu=6` transport.** The original plane is smooth; the
   two local arguments cover every point of its full normalizer. Therefore
   every surface link is the link of a smooth point and has `H_1=0`. At the
   specified `mu=6` marking, the two generic transpositions belong to
   distinct missing components; their indices are two. The reviewed budget
   `mu-1 = sum_i m_i + E`, with `E=1`, is already exhausted by
   `2+2+1=5`, so there is no additional missing component, including one
   with index one. Along a tube for either marked component, transport must
   preserve its unique nontrivial transposition. In a fixed frame this only
   places transport in `C_S6((12)) = C2 x S4`; the action on the four fixed
   sheets remains unrestricted. Arbitrary such action cannot create a
   singular point or a nonzero local link group.

CONDITIONAL SUFFIX THAT SURVIVES:
The carrier may still exist as an actual Keller normalizer; this theorem
does not exclude or construct it. Its global complement monodromy and
smooth-normalizer topology remain available for other arguments.

UNNECESSARY DEPENDENCIES:
No global tubular-transport classification, passport realization, or
calculation of the `S4` fixed-sheet action is needed for smoothness. These
details matter only to confirm that the conclusion holds without
restricting transport. The proof does not use any three-dimensional
inversion claim.

NON-CLAIMS:
This retires the MLAT finite-link placement mechanism only on this exact
excess-one, index-two, odd `A_(n-1)` carrier (including the stated `mu=6`
cell). It does not exclude R7, prove row-8c admission, or retire MLAT for
other carriers, larger excess, or other branch types. It asserts no
existence of a global Keller map with these data.

REOPENING CONDITION:
Use MLAT here only if an input changes so that the carrier is no longer the
reviewed excess-one carrier, the positive-excess local orbit is not the
degree-three transposition representation over the stipulated cusp, or a
new argument produces a nonzero finite link group despite the local
normal-form classification. For other R7 cells, first supply their own
actual-source local normalizer germs and same-component placements.

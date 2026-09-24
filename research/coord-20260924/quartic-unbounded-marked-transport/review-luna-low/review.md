# Independent Luna Low review: odd-degree quartic marked transport

## Frozen input

- Base commit: `0b862621ee7170f9d0aeea7563ea7fd64f404f31`.
- Candidate patch SHA-256: `cbba0376f38aa491b47af53c1e8445f39b16b8c873bc7422ae39cd66a175661d`.
- Proof SHA-256: `4ed545d5e4d8f211d1215f11dda039e78a69575196511f69feb28e8cfb07a707`.
- Both commits/hashes were checked against the repository and `freeze.json`.

## Verdict

**PASS WITH SCOPE.** For every fixed odd `s >= 17`, the proof gives the
claimed full marked-complement frame and all-transitive-action support
inequality for the stated degree-`(4,s)` carrier. The consequence for an
actual Keller source is conditional on the imported saturated-source
contract and on admission of that source's complete irreducible active
support to this carrier. No such admission is proved; row 8c and JC2 remain
open.

## Reconstructed argument

1. **Exact coefficient carrier.** At a simple critical parameter of `p`, a
   cusp forces `q'` to vanish there, so `q'=p'H`. The local subtraction
   computation gives `A2` iff `H'(c) != 0` and gives `A4` at the distinguished
   parameter iff `H'(c)=0` and
   `p''(c)H'''(c)-p'''(c)H''(c) != 0`. These are precisely the conditions
   encoded by the irreducible labelled coefficient space `V_s`; no affine
   normalization of the three critical parameters is assumed. Coprime
   degrees make each map finite birational.

2. **Nonempty real nodal locus.** The proposed anchor has
   `p0=t^4-2t^2`, `q_h=q0+R h`, with `R=t^6(t-1)^4(t+1)^4` and
   `deg h <= s-14`. Since `s-14 >= 3`, Hermite interpolation at any two
   regular points independently sets values and first derivatives of `h`;
   multiplication by `R` is invertible on those first jets. Thus
   nontransverse-pair incidences have codimension two over a one-dimensional
   collision locus. Three-point fibres are excluded by two independent
   value conditions; the two possible extra points over the middle cusp
   value are excluded by proper hyperplanes. The top coefficient can be
   kept nonzero. These conditions are real-defined, and the real points of
   this affine coefficient space are Zariski dense, so a real `h` exists.
   The equal outer critical `x`-value causes no collision of the cusp
   images: their `y`-values are fixed and distinct. A regular pair in either
   critical fibre is covered by the same incidence conditions and has a
   disk disjoint from the cusp disk.

3. **One common frame at the anchor.** On `-1<x<0` all four roots of `p0(t)=x`
   are real and continuously labelled. Each collision is a node, hence
   involves just two punctures; a pair disk supports its half-twist and
   fixes the other punctures. The actual full-complement node relation
   makes the Hurwitz conjugation trivial in the group. Simultaneous node
   disks are disjoint. The two outer cusp disks at `x=-1` are disjoint even
   though their critical `x`-values agree; the middle cusp at `x=0` is
   separated from the spectator pair. Therefore the three based cusp groups
   are the consecutive pair subgroups in one frame. The generic fibre
   surjects onto the full affine complement group by the finite projection
   and Zariski--van Kampen; this is the needed distinction from the N1/F_s
   neighbourhood controls.

4. **Marked transport.** For fixed `s`, the infinity branch has the one
   coprime Puiseux pair `(s-4,s)` and intersection multiplicity `s` with the
   marked infinity line. Along the path in the exact-profile open set, all
   finite germs retain their types, and the infinity pair and line contact
   stay fixed. The point-blowup/Puiseux algorithm therefore gives locally
   constant simultaneous embedded resolutions of the curve together with
   the line at infinity. Trivializing the proper resolved pair and
   descending the exceptional fibres transports the ambient marked pair,
   not just its abstract complement group. This is the same geometric
   transport mechanism audited in C/258--260, applied at each fixed
   `(s-4,s)`.

5. **Support inequality and source interface.** Each adjacent cusp pair
   shares a positive meridian with support `w`, and the four meridians
   generate the transitive action. Inclusion-exclusion gives
   `mu <= sum_i |supp(K_i)| - 2w`, i.e. the displayed inequality. Combining
   it with the separately reviewed positive saturated-source defect
   excludes only an actual source admitted to this exact complete-active-
   support carrier.

## Openness clarification

The proof's properness discussion explicitly treats infinity and the
critical diagonals. For full detail in the claimed Zariski openness, also
exclude accumulation at a **regular** diagonal: if `t,z -> t0` with
`p'(t0) != 0`, the inverse function theorem, uniformly in a small
coefficient neighborhood, makes `p` injective on a disk about `t0`; hence
distinct equal-`p` parameters cannot converge to that diagonal. The same
argument handles a partial diagonal in the triple-image incidence. This is
a short local addition and does not change the carrier or require a new
hypothesis. At a critical diagonal, the fixed first nonzero odd cusp
coefficient supplies the stated exclusion. With these local arguments and
the stated infinity asymptotics, the residual incidence projections have
no omitted boundary and the openness/path-connectedness step is justified.

## Review fields

- **First invalid bridge:** None found in the reviewed scope.
- **Repair/detail:** Add the regular-diagonal inverse-function argument
  above when presenting the incidence-closure proof.
- **Controls:** N1/F_s lack full-fibre generation and the actual corridor
  node relations. The dirty-basis control mixes connector frames; this
  proof acquires all four meridians in one real corridor and transports them
  by one ambient isotopy.
- **Non-claims:** No arbitrary quartic-source admission, no multicomponent
  support coverage, no row-8c closure, and no proof of JC2.

# Bounded audit — torsion/32 section 8 peripheral transport

VERDICT: REPAIR (the stated transport bridge is unsupported; H* may be
unnecessary for a separately proved actual tuple-root product isomorphism)

## FROZEN INPUT

Reviewed only section 8 of
research/unblock-round-20260920/torsion/32-unions-universal-product-and-generic-marked-product.md
at commit 783d36cd3b7cb1f2e4272cdec5853f6043210aab.

Blob: 2c50fa8841e9ddbaaa9915c2b4ef5fab202d3b0e.
SHA-256:
c0a4f4ee498f31ba608892d0c422a71c65799e44187267d8bbf7f2b110b8dea7.

Section 1's universal product and section 2's member/group identification are
outside this bounded audit.  No H*, Euler, source, or JC2 promotion is made.

## FIRST BAD BRIDGE

Section 8, source line 78, asserts that the mutual-intersection punctures are
roots of a polynomial in xi with constant leading coefficient over the whole
affine parameter base, hence no puncture escapes to infinity.  This is false.

For the normalized degree-four graph-dual convention, take

    P1(t) = t^4/4 - 3 t^2/2,
    P2(t) = P1(t) + e t^3 + c,       c != 0.

Eliminating eta from

    P1'(xi) = P2'(eta),
    xi P1'(xi)-P1(xi) = eta P2'(eta)-P2(eta)

gives a mutual-puncture polynomial in xi whose generic degree is 11 and whose
leading coefficient is 27 e/16, up to a nonzero resultant convention.  At
e=0 its degree is 8.  Thus the vertical-translate locus has eight finite
mutual intersections instead of the generic eleven; three roots have escaped
to xi=infinity.  This is also the count recorded in section 3:

    n(n-2) + deg(P1-P2) = 11 for degree 3, and 8 for degree 0.

The e=0,c!=0 pair is a genuine distinct vertical translate, not an equal-
component artifact.  The intrinsic singular-parameter polynomial may have
constant leading coefficient, but the mutual factor does not.

## EFFECT ON THE CLAIMED SURJECTION

The monic fibre-surjectivity lemma cannot be invoked with the hypotheses
written in section 8: the puncture polynomial changes degree on the
codimension-one leading-coefficient locus.  Therefore the implication

    pi_1(h1^sm minus h2) ->> pi_1(D1^sm minus D2)

does not follow from the text.  Generic-member equality and generic root
counts alone do not supply this global van Kampen surjection.  This is a
failure of the proof bridge, not a demonstrated counterexample to the
surjection itself.

## MINIMAL REPAIR CONDITION

For the ordinary graph-dual scope, replace the monic assertion by a
primitive nonmonic fibre argument: define the mutual-intersection polynomial
and the intrinsic singular polynomial explicitly, take their product f, and
include both the xi-discriminant and its generic leading-coefficient divisor
in the base bifurcation support.  Prove that f has no nonconstant base factor
and is not identically zero on any codimension-one bifurcation component.
Then each vertical complement

    (Delta_i x C_xi) minus V(f)

is a nonempty connected principal open.  Base meridians are normally
generated and their generic vertical lifts are killed when these divisors
are restored, so a generic punctured-normalization fibre surjects onto the
total family group.  The equal-component diagonal is codimension n (n>=4)
and must be treated separately as a codimension-at-least-two locus.

With that repair, the degree-one normal-circle fibre map and the usual
circle-bundle lifting give the desired member-to-universal peripheral
surjection; section 2's group identification would then turn it into H*.
The frozen section 8 does not contain these primitivity/no-vertical-factor
checks.

## CONDITIONAL SUFFIX AND NON-CLAIMS

The universal product statement and any independently proved section 2
member/group identification survive this first gap.  C/70--77's intrinsic
centralizer result is not refuted.  The literal member-level H* statement
remains conditional on the repair above for this route, and extension to
mixed or non-graph strata needs separate parameter checks.

If the newly reviewed tuple-root product-isomorphism result is independently
valid under its C4 hypotheses, then H* is not needed for the downstream
actual marked-product exclusion; this report neither audits nor promotes
that replacement route.

No claim is made for nonordinary members, exact-gcd opens, arbitrary mixed
strata, the Euler consumer, or JC2.

## REOPENING CONDITION

Reopen after the mutual polynomial, leading-coefficient divisor, and
no-vertical-factor checks are written and the nonmonic fibre lemma is applied.
Until then, do not cite section 8 as a proved member-level peripheral
transport.

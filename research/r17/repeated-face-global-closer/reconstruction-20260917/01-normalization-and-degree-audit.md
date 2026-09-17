# Normalization and approximate-root obligations: exact scope audit

17 September 2026. AUTHOR-PROOF for the elementary arguments below;
NEGATIVE-CONTROL for the displayed non-Keller polynomials. Independent review
pending. Terminal verdict: OPEN. Predictions were committed in 00 and 00a.
Checker: `verify_reconstruction.py --section approximate` and `--section fibres`.

## 1. The two normalizations have not been made compatible

The refreshed main at b0a2a84b425aea1a269a9e94a2414a60df9cf380 retains the
Kaliman reduction to a Keller pair whose first component has every fibre
irreducible. Its source is `research/r18-literature-constraints/02-heitmann-corner-and-kaliman.md`,
section 4, with status QUOTED-CHECKED by that author. This worker did not obtain
a readable Kaliman primary PDF and does not claim a new source review.

A target change preserves the Keller property but not a prescribed RNS degree
pair. For example, if N deg Q > deg P, the legal target shear

    (P,Q) -> (P+Q^N,Q)

has new ordinary degrees (N deg Q, deg Q). A subsequent ordinary-degree
cancellation can simply undo it. Consequently minimizing degrees after the
Kaliman normalization requires a proof that the irreducible-fibre property is
retained; it is not a formal consequence of minimizing a positive integer.

Here is an exact control for the UNQUALIFIED preservation claim. Put

    P0=x+x^2 y, Q=y, PN=P0+y^N, N even and N>=4.

For every c in C, the polynomial PN-c, regarded as a primitive quadratic in x
over C[y], has discriminant

    1+4cy-4y^(N+1).

Its degree in y is the odd integer N+1, with nonzero leading coefficient
independent of c. It cannot be a square in C(y): the order at infinity of a
rational square is even. Thus PN-c is irreducible for every c. Nevertheless the
legal inverse target shear returns P0, whose zero fibre is

    x(1+xy)=0.

The ordinary first-component degree decreases from N to 3. Both maps have
Jacobian 1+2xy, NOT a constant, and have finite fibres because Q fixes y and
the equation in x has degree at most two (degree one when y=0). This is a
non-Keller control. It refutes preservation under arbitrary legal target
descent, not a correctly stated Keller-specific compatibility theorem. Such a
compatibility theorem remains OPEN. Source automorphisms, in contrast, do
preserve irreducibility of each P-c because they are automorphisms of C[x,y].

## 2. Classical approximate roots use the degree in their monic variable

Primary source checked: Patrick Popescu-Pampu, *Approximate roots*, Fields
Institute Communications 33 (2003), 285-321, Proposition 3.1 and Definition 3.2,
printed page 6, proof on printed page 24; author-posted arXiv:2502.14408v1.
The 2025 arXiv posting is not the date of the result. The paper explicitly
fixes degree in Y. Its parsed statement and proof were read; web screenshot
attempts of pages 6 and 24 returned a cache error, so no successful visual
review is claimed. The source is a classical exposition, not a new Keller
result or a novelty basis for this note.

For a monic polynomial P in A[Y] of degree n, and an invertible positive
integer r dividing n, the unique monic r-th approximate root D satisfies

    deg_Y(P-D^r) < n-n/r.

For native RNS, the highest-y coefficient is x^(ru), not a unit of C[x]. Thus
this monic coefficient-ring theorem cannot be applied directly in that frame.
The legal linear source change x=X+Y, y=Y makes the unique leading RNS
monomial monic in Y (after scalar normalization), but changes the Y-degree
from rv to r(u+v). It changes the coefficient rectangle as well. The root in
this direction has Y-degree u+v, not v. No monicization is a free preservation
of the original rectangle.

Even in a genuinely monic direction the displayed theorem does not give the
ordinary-total-degree bound used in the proposed squeeze. For every r,g>=2,

    P=Y^(rg)+X^(rg-1), D=Y^g, R=P-D^r=X^(rg-1).

This is the actual approximate root: deg_Y R=0<(r-1)g, and uniqueness applies.
But

    deg R=rg-1>(r-1)g.

This polynomial is not asserted to have a Keller mate. It refutes attribution
of a total-degree inequality to the monic approximate-root theorem. A
Keller-specific extra bound could still be true, but needs its own proof.

## 3. The proposed two-sided degree interval is nonempty even if both upper bounds hold

Grant, only conditionally, d=rg, e=sg and an actual polynomial D of degree g
with

    deg R <= (r-1)g, deg S <= (s-1)g,
    P=D^r+R, Q=beta D^s+S.

The exact native identity and normal-cofactor rigidity indeed imply that
J(R,S)-kappa is nonzero and divisible by D^(r-1). Therefore

    (r-1)g <= deg R+deg S-2 <= (r+s-2)g-2.

However the upper bound exceeds the lower by

    (s-1)g-2 >= 0

for the relevant r,s>1 and g>=2. It is much larger in the current g>=16
survivor. Hence these inequalities alone supply no contradiction. Calling
deg R+deg S a monotone quantity also requires an actual operation with strict
decrease; no such operation follows from this interval. The existing rigidity
theorem specifically prevents interpreting literal simultaneous stripping as
a Keller-preserving source/target move.

This stops the proposed *bare degree squeeze*, not approximate-root theory.
The native coupled numerator isolated in note 02 is a separate, concrete
coefficient obligation that survives this audit.

## 4. Referee boundaries

- No counterexample to JC2, to Kaliman's reduction, or to an all-hypotheses
  Keller degree theorem is claimed.
- No incompatibility theorem says that all-fibre irreducibility and RNS can
  never coexist. Their simultaneous availability is simply unproved.
- The new R19 per-pair compositeness and degree constraints on main are
  retained. Small control parameters here test identities or false
  general algebra claims, not the current counterexample territory.
- Repeated-face self-similarity does not prove that every monotone invariant
  is impossible; only a proposed move and measure can be checked.

OPEN

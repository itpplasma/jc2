# Dicritical terminality countercontrol

**Status:** `AUTHOR-CONTROL`; not a Keller counterexample and not a proof
step. The unrestricted JC2 remains open.

## Claim tested

The proposed bridge was that, on a smooth SNC compactification of an actual
polynomial Keller source, a dicritical boundary component mapping to a finite
missing divisor must be terminal (have at most one essential boundary
attachment). This is not invariant under compactification.

## Counterconstruction

Let (F=(P,Q):X=\mathbb A^2\to\mathbb A^2) be any hypothetical source with
an existing dicritical (E) on a smooth SNC compactification
(\widetilde X). Choose two smooth points

\[
p_1,p_2\in E\setminus(\widetilde X\setminus X-E)
\]

whose target values are finite, and blow them up. The resulting morphism is
the identity on (X), preserves (P,Q) and (J(P,Q)=1) on (X), and keeps
the strict transform (E') dicritical with the same function field and target
map. Each exceptional curve is a new boundary leaf, while

\[
\operatorname{valence}(E')=\operatorname{valence}(E)+2.
\]

Repeating the operation gives arbitrary valence. In local coordinates
(E=(s=0)), (dx\wedge dy=s^a u(s,t)\,ds\wedge dt); the blow-up chart
(s=ab, t-t_i=b) pulls this back to

\[
a^a b^{a+1}u(ab,t_i+b)\,da\wedge db,
\]

which is the ordinary canonical order of a blow-up and does not alter the
Keller identity on the original affine source.

## Scope and failure boundary

This kills the implication

\[
\text{SNC tree + polynomial source + }J=1
\Longrightarrow
\text{every finite dicritical is terminal}.
\]

It does not show that a specified meromorphic differential acquires a new
intrinsic pole: blowing up a regular point need not create a pole on the
strict transform. A salvageable statement would require a fixed relatively
minimal compactification, with contractible boundary curves outside the
polar/base-point support removed, plus a theorem separating essential polar
support from removable exceptional attachments. Neither follows from the
current endpoint data.

## Finite replay

For the non-Keller calibration (F=(x,xy^2+y)), resolve (y=\infty) with
the two displayed blow-up charts and then blow up two smooth points of the
dicritical. The dicritical still maps onto (P=0), while its valence rises;
this is only a calibration of the compactification operation.

**First unsupported implication:**

\[
\text{a source-faithful relatively minimal model with no removable
attachments exists and forces terminality of every finite dicritical.}
\]


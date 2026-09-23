# Theorem T, d=8 and G=16: the reduced mate has s>=9

23 September 2026. AUTHOR-PROOF; independent review pending.
Owner: d8_g16_gg_hv_bound_astra_low. No authority or route retirement changes.

## Claim and carrier

In the exact global original-plane chart of reviewed Theorem T, suppose a
noninvertible Keller pair has d=8, g=4 and G=16. Write its reduced mate as
Qtilde=Q-E(P), n=deg_u Qtilde, s=n/4. Then s is odd and s>=9.
Equivalently n>=36 and deg_(f,u) Qtilde>=144. This excludes s=1,3,5,7;
s=1 was already excluded by the reviewed fixed-output degree bound.
Only s=3,5,7 are additional pruning relative to that bound.
The consumer is the d=8,G=16 branch of the chart-scoped row-8c residual.
No chart universality, exclusion of all d=8, or unrestricted JC2 follows.

## Primary statement and provenance

Guccione, Guccione, Horruitiner, Valqui, *Increasing the degree of a possible
counterexample to the Jacobian Conjecture from 100 to 108*,
[arXiv:2204.14178v1](https://arxiv.org/pdf/2204.14178v1), 29 April 2022,
Theorem 2.1, printed p.2 (PDF page 2), states the following alternative for
a plane Jacobian counterexample: its maximum output degree is at least 125,
or its degree pair is (72,108) or (108,72).
The introduction, printed p.1, defines the plane assertion for polynomials
in K[x,y] with nonzero constant Jacobian and polynomial inverse conclusion.
The degrees here are ordinary polynomial total degrees, not the weighted
valuations subsequently used for Newton polygons. The statement is universal
for counterexamples, not restricted to a minimal counterexample. Section 2
lists the small cases; later sections eliminate all but the stated exception.
Read depth: primary PDF pp.1–3, theorem and surrounding setup; not an
independent reconstruction of every elimination or its cited dependencies.
Thus this is an application of the already QUOTED-CHECKED GGHV22-125 import,
now pinned to its numbered theorem, not a new proof of that literature result.
The field used in this application is C, characteristic zero.

The exact PDF is retained in sources/2204.14178v1.pdf; its SHA-256 is
ac18e80cc2391f204f73b908a6a6557eb1141d9fbb5ebdb9f6e0a22121db80bd.

## Proof of the adapter

All degrees in this paragraph are taken in the same global polynomial
coordinates (f,u) of C[f,u]. By reviewed Theorem T section 4(ii),
r=d/g=2, gcd(r,s)=1 and

    deg P=rG=32,  deg Qtilde=sG=16s.

The reduced u-degree is positive, so s is a positive odd integer. No degree
computed in a Laurent chart or local expansion is substituted for these
ordinary total degrees.

The map T(X,Y)=(X,Y-E(X)) is a polynomial target automorphism, with inverse
T^(-1)(X,Y)=(X,Y+E(X)). Thus (P,Qtilde)=T composed with (P,Q) remains Keller
and is invertible if and only if (P,Q) is invertible. Equivalently their
polynomial output subrings agree. The chosen global source chart is also a
polynomial coordinate isomorphism of the original plane, so invertibility
in this chart and in the original source coordinates is equivalent.
If H is the inverse of (P,Qtilde), the inverse of (P,Q) in this chart is
H composed with T. Both compositions are identities; conjugating by the
source coordinate isomorphism gives all four original coordinate identities.

For s=1,3,5,7 the degree pairs are respectively (32,16), (32,48), (32,80),
(32,112). Each maximum is strictly below 125, and none equals either
exceptional ordered pair, because its first degree is 32. Theorem 2.1
therefore forces invertibility, contradicting the premise. For s=1 the
fixed-output theorem in row8c-pole-degree-transfer/proof.md section 2 also
applies after swapping the outputs: the fixed output Qtilde has degree 16<32.
This proves s>=9. At s=9 the maximum is 144; hence this theorem supplies no
contradiction there or at larger odd s. These values remain open relative
to this pruning, rather than being asserted realizable.

## Controls, dependencies, and scope

The closest numerical hostile control is (72,108): it must remain an
exception and is not discarded. The cutoff control (32,144) does not meet
max<125 and is retained. Neither is claimed to be a Keller realization.
The three-dimensional genuine Keller control in docs/control-normalization.md
is outside the imported plane theorem; no dimension-free implication is used.
No computation is decisive: the four substitutions and inequality are exact
integer arithmetic. The first meaningful checkpoint was the primary theorem's
universal quantifier and ordinary degree convention; both match the carrier.
No bad bridge was found in this adapter. The primary theorem remains an
external quoted dependency; its complete proof has not been independently
reaudited here.

Dependencies read: reviewed Theorem T in
research/coord-20260922/bb7-c3-faber-prime-degree/proof.md and its
review-luna/review.md; reviewed fixed-output result in
research/connector-20260923/row8c-pole-degree-transfer/proof.md; registry
GGHV22-125; mathematical-contract literature/source-transfer clauses.
